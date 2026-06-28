from django import forms
from .models import Doubt, Answer

class DoubtForm(forms.ModelForm):
    class Meta:
        model  = Doubt
        fields = ['student', 'subject', 'description', 'priority', 'status']
        widgets = {
            'student':     forms.Select(attrs={'class': 'form-input'}),
            'subject':     forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Data Structures, DBMS, Networks'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 5, 'placeholder': 'Describe the doubt clearly…'}),
            'priority':    forms.Select(attrs={'class': 'form-input'}),
            'status':      forms.Select(attrs={'class': 'form-input'}),
        }

class DoubtCreateForm(forms.ModelForm):
    class Meta:
        model  = Doubt
        fields = ['student', 'subject', 'description', 'priority']
        widgets = {
            'student':     forms.Select(attrs={'class': 'form-input'}),
            'subject':     forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Data Structures, DBMS, Networks'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 5, 'placeholder': 'Describe the doubt clearly…'}),
            'priority':    forms.Select(attrs={'class': 'form-input'}),
        }

class AnswerForm(forms.ModelForm):
    class Meta:
        model  = Answer
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 4,
                'placeholder': 'Write your answer here… be clear and helpful 💡',
            }),
        }
        labels = {'content': 'Your Answer'}
