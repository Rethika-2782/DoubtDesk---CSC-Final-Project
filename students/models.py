from django.db import models

class Student(models.Model):
    BRANCH_CHOICES = [
        ('CSE',  'Computer Science & Engineering'),
        ('ECE',  'Electronics & Communication'),
        ('MECH', 'Mechanical Engineering'),
        ('CIVIL','Civil Engineering'),
        ('EEE',  'Electrical & Electronics'),
        ('IT',   'Information Technology'),
        ('AIDS', 'AI & Data Science'),
        ('OTHER','Other'),
    ]

    name        = models.CharField(max_length=150)
    roll_number = models.CharField(max_length=30, unique=True)
    branch      = models.CharField(max_length=10, choices=BRANCH_CHOICES, default='CSE')
    email       = models.EmailField(unique=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.roll_number})"
