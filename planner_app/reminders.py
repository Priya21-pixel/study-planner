from datetime import timedelta, date
from django.core.mail import send_mail
from .models import StudyTask
from django.contrib.auth.models import User

def send_task_reminders():
    upcoming = date.today() + timedelta(days=1)
    tasks = StudyTask.objects.filter(due_date=upcoming, is_completed=False)

    for task in tasks:
        # Add user email logic if tasks are user-specific
        send_mail(
            'Reminder: Upcoming Task Due',
            f'Task "{task.title}" is due on {task.due_date}.',
            'your_email@gmail.com',
            ['receiver@example.com'],  # or task.user.email if applicable
            fail_silently=False,
        )
