from django.db import models

# Create your models here.

class StudyTask(models.Model):
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    due_date = models.DateField()
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Flashcard(models.Model):
    subject = models.CharField(max_length=255)
    question = models.TextField()
    answer = models.TextField()
    correct_attempts = models.IntegerField(default=0)
    wrong_attempts = models.IntegerField(default=0)


    def __str__(self):
        return self.question

class StudyTask(models.Model):
    PRIORITY_CHOICES = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]

    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    due_date = models.DateField()
    description = models.TextField(default="No description")  # ✅ This line must exist
    is_completed = models.BooleanField(default=False)
    
    # 👇 Add this line
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='Medium')

    def __str__(self):
        return self.title