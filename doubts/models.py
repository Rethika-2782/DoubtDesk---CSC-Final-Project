from django.db import models
from students.models import Student
from django.contrib.auth.models import User

class Doubt(models.Model):
    PRIORITY_CHOICES = [
        ('low',    'Low'),
        ('medium', 'Medium'),
        ('high',   'High'),
    ]
    STATUS_CHOICES = [
        ('open',    'Open'),
        ('pending', 'Pending'),
        ('closed',  'Closed'),
    ]

    student     = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject     = models.CharField(max_length=150)
    description = models.TextField()
    priority    = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status      = models.CharField(max_length=10, choices=STATUS_CHOICES,   default='open')
    raised_on   = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-raised_on', '-id']

    def __str__(self):
        return f"{self.subject} — {self.student.name}"


class Answer(models.Model):
    doubt       = models.ForeignKey(Doubt, on_delete=models.CASCADE, related_name='answers')
    answered_by = models.ForeignKey(User, on_delete=models.CASCADE)
    content     = models.TextField()
    is_accepted = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Answer by {self.answered_by.username} on {self.doubt.subject}"
