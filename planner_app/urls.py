from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('study_tasks/', views.study_tasks, name='study_tasks'),
    path('add_task/', views.add_task, name='add_task'),
    path('complete_task/<int:task_id>/', views.complete_task, name='complete_task'),
    path('delete_task/<int:task_id>/', views.delete_task, name='delete_task'),

    path('flashcards/', views.flashcards, name='flashcards'),
    path('add_flashcard/', views.add_flashcard, name='add_flashcard'),
    path('edit_flashcard/<int:pk>/', views.edit_flashcard, name='edit_flashcard'),
    path('delete_flashcard/<int:pk>/', views.delete_flashcard, name='delete_flashcard'),
    path('quiz/', views.quiz_flashcards, name='quiz_flashcards'),
    path('study_tasks/edit/<int:task_id>/', views.edit_study_task, name='edit_study_task'),

]