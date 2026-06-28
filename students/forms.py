from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model  = Student
        fields = ['name', 'roll_number', 'branch', 'email']
        widgets = {
            'name':        forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Arjun Sharma'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. CS21B001'}),
            'branch':      forms.Select(attrs={'class': 'form-input'}),
            'email':       forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'student@college.edu'}),
        }
