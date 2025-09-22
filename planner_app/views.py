from django.shortcuts import render, redirect, get_object_or_404
from .models import StudyTask, Flashcard
from .forms import StudyTaskForm, FlashcardForm
import random
from datetime import date
from django.core.mail import send_mail
from django.http import HttpResponse
# Create your views here.

def home(request):
    return render(request, 'planner_app/home.html')

def study_tasks(request):
    tasks = StudyTask.objects.all()
    return render(request, 'planner_app/study_tasks.html', {'tasks': tasks})

def add_task(request):
    if request.method == 'POST':
        form = StudyTaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('study_tasks')
    else:
        form = StudyTaskForm()
    return render(request, 'planner_app/add_task.html', {'form': form})

def complete_task(request, task_id):
    task = StudyTask.objects.get(id=task_id)
    task.is_completed = True
    task.save()
    return redirect('study_tasks')

def delete_task(request, task_id):
    task = StudyTask.objects.get(id=task_id)
    task.delete()
    return redirect('study_tasks')

def flashcards(request):
    cards = Flashcard.objects.all()
    return render(request, 'planner_app/flashcards.html', {'cards': cards})

def add_flashcard(request):
    if request.method == 'POST':
        form = FlashcardForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('flashcards')
    else:
        form = FlashcardForm()
    return render(request, 'planner_app/add_flashcard.html', {'form': form})

def delete_flashcard(request, pk):
    flashcard = get_object_or_404(Flashcard, pk=pk)
    flashcard.delete()
    return redirect('flashcards')  

def flashcard_list(request):
    flashcards = Flashcard.objects.all()
    return render(request, 'flashcard_list.html', {'flashcards': flashcards})

def edit_flashcard(request, pk):
    flashcard = get_object_or_404(Flashcard, pk=pk)
    if request.method == 'POST':
        form = FlashcardForm(request.POST, instance=flashcard)
        if form.is_valid():
            form.save()
            return redirect('flashcards')
    else:
        form = FlashcardForm(instance=flashcard)
    return render(request, 'planner_app/edit_flashcard.html', {'form': form})

def quiz_flashcards(request):
    cards = list(Flashcard.objects.all())
    random.shuffle(cards)
    return render(request, 'planner_app/quiz_mode.html', {'cards': cards})

def study_tasks(request):
    sort_by = request.GET.get('sort', 'due_date')

    # 🔀 Safely handle sorting
    valid_sort_fields = ['due_date', 'priority']
    if sort_by not in valid_sort_fields:
        sort_by = 'due_date'

    tasks = StudyTask.objects.order_by(sort_by)

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(is_completed=True).count()
    progress_percent = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0

    return render(request, 'planner_app/study_tasks.html', {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'progress_percent': progress_percent,
        'sort_by': sort_by,
        'today': date.today(), 
    })

def edit_study_task(request, task_id):
    task = get_object_or_404(StudyTask, id=task_id)
    if request.method == 'POST':
        form = StudyTaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('study_tasks')
    else:
        form = StudyTaskForm(instance=task)
    return render(request, 'planner_app/edit_task.html', {'form': form, 'task': task})