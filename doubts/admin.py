from django.contrib import admin
from .models import Doubt, Answer

@admin.register(Doubt)
class DoubtAdmin(admin.ModelAdmin):
    list_display  = ['id', 'student', 'subject', 'priority', 'status', 'raised_on']
    list_filter   = ['priority', 'status', 'raised_on']
    search_fields = ['subject', 'student__name', 'description']
    list_editable = ['status', 'priority']

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display  = ['id', 'doubt', 'answered_by', 'is_accepted', 'created_at']
    list_filter   = ['is_accepted', 'created_at']
    search_fields = ['content', 'answered_by__username']
