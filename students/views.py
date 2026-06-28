from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Student
from .forms import StudentForm

@login_required
def student_list(request):
    students = Student.objects.all()
    q = request.GET.get('q', '').strip()
    if q:
        from django.db.models import Q
        students = students.filter(Q(name__icontains=q) | Q(roll_number__icontains=q) | Q(branch__icontains=q))
    return render(request, 'students/student_list.html', {'students': students, 'q': q})

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})

@login_required
def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        student = form.save()
        messages.success(request, f'✅ Student "{student.name}" added successfully.')
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form, 'action': 'Add'})

@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, f'✅ Student "{student.name}" updated successfully.')
        return redirect('student_detail', pk=pk)
    return render(request, 'students/student_form.html', {'form': form, 'action': 'Edit', 'student': student})

@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        name = student.name
        student.delete()
        messages.success(request, f'🗑️ Student "{name}" deleted.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})
