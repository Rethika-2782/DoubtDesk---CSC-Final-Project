from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Doubt, Answer
from .forms import DoubtForm, DoubtCreateForm, AnswerForm

@login_required
def doubt_list(request):
    doubts   = Doubt.objects.select_related('student').all()
    q        = request.GET.get('q', '').strip()
    status   = request.GET.get('status', '')
    priority = request.GET.get('priority', '')
    if q:
        doubts = doubts.filter(Q(subject__icontains=q) | Q(student__name__icontains=q) | Q(description__icontains=q))
    if status:
        doubts = doubts.filter(status=status)
    if priority:
        doubts = doubts.filter(priority=priority)
    return render(request, 'doubts/doubt_list.html', {
        'doubts': doubts, 'q': q, 'status': status, 'priority': priority
    })

@login_required
def doubt_detail(request, pk):
    doubt   = get_object_or_404(Doubt.objects.select_related('student'), pk=pk)
    answers = doubt.answers.select_related('answered_by').all()
    form    = AnswerForm()

    if request.method == 'POST':
        form = AnswerForm(request.POST)
        if form.is_valid():
            answer = form.save(commit=False)
            answer.doubt       = doubt
            answer.answered_by = request.user
            answer.save()
            # auto set doubt to pending when first answer arrives
            if doubt.status == 'open':
                doubt.status = 'pending'
                doubt.save()
            messages.success(request, '✅ Your answer was posted!')
            return redirect('doubt_detail', pk=pk)

    return render(request, 'doubts/doubt_detail.html', {
        'doubt': doubt, 'answers': answers, 'form': form
    })

@login_required
def accept_answer(request, pk, answer_pk):
    doubt  = get_object_or_404(Doubt, pk=pk)
    answer = get_object_or_404(Answer, pk=answer_pk, doubt=doubt)
    # unaccept all others
    doubt.answers.update(is_accepted=False)
    answer.is_accepted = True
    answer.save()
    doubt.status = 'closed'
    doubt.save()
    messages.success(request, '✅ Answer accepted! Doubt marked as resolved.')
    return redirect('doubt_detail', pk=pk)

@login_required
def delete_answer(request, pk, answer_pk):
    answer = get_object_or_404(Answer, pk=answer_pk)
    if request.method == 'POST':
        answer.delete()
        messages.success(request, 'Answer deleted.')
    return redirect('doubt_detail', pk=pk)

@login_required
def doubt_create(request):
    initial = {}
    if request.GET.get('student'):
        initial['student'] = request.GET['student']
    form = DoubtCreateForm(request.POST or None, initial=initial)
    if form.is_valid():
        doubt = form.save()
        messages.success(request, '✅ Doubt raised successfully.')
        return redirect('doubt_detail', pk=doubt.pk)
    return render(request, 'doubts/doubt_form.html', {'form': form, 'action': 'Raise'})

@login_required
def doubt_edit(request, pk):
    doubt = get_object_or_404(Doubt, pk=pk)
    form  = DoubtForm(request.POST or None, instance=doubt)
    if form.is_valid():
        form.save()
        messages.success(request, '✅ Doubt updated successfully.')
        return redirect('doubt_detail', pk=pk)
    return render(request, 'doubts/doubt_form.html', {'form': form, 'action': 'Edit', 'doubt': doubt})

@login_required
def doubt_delete(request, pk):
    doubt = get_object_or_404(Doubt, pk=pk)
    if request.method == 'POST':
        doubt.delete()
        messages.success(request, '🗑️ Doubt deleted.')
        return redirect('doubt_list')
    return render(request, 'doubts/doubt_confirm_delete.html', {'doubt': doubt})
