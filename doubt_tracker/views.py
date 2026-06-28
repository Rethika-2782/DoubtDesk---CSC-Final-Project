from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from students.models import Student
from doubts.models import Doubt

def welcome(request):
    if request.user.is_authenticated:
        from django.shortcuts import redirect
        return redirect('home')
    return render(request, 'welcome.html')

@login_required
def home(request):
    total_students  = Student.objects.count()
    total_doubts    = Doubt.objects.count()
    open_doubts     = Doubt.objects.filter(status='open').count()
    resolved_doubts = Doubt.objects.filter(status='closed').count()
    high_priority   = Doubt.objects.filter(priority='high', status='open').count()
    recent_doubts   = Doubt.objects.select_related('student').order_by('-raised_on')[:10]

    return render(request, 'home.html', {
        'total_students':  total_students,
        'total_doubts':    total_doubts,
        'open_doubts':     open_doubts,
        'resolved_doubts': resolved_doubts,
        'high_priority':   high_priority,
        'recent_doubts':   recent_doubts,
    })
