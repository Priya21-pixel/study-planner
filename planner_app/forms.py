from django import forms
from .models import StudyTask, Flashcard

class StudyTaskForm(forms.ModelForm):
    class Meta:
        model = StudyTask
        fields = ['title', 'subject','description', 'due_date', 'priority', 'is_completed']  # 👈 Make sure 'priority' is included
class FlashcardForm(forms.ModelForm):
    class Meta:
        model = Flashcard
        fields = '__all__'
