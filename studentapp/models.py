from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    college_name = models.CharField(max_length=150, default="Unknown")
    tenth_marks = models.FloatField(verbose_name="10th % marks", default=0)
    twelfth_marks = models.FloatField(verbose_name="12th % marks", default=0)
    current_cpi = models.FloatField(verbose_name="Current College CPI", default=0)

    def __str__(self):
        return self.name

class ExamAttempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.ForeignKey('Subject', on_delete=models.CASCADE)
    score = models.FloatField()
    total = models.FloatField()
    taken_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.subject.name} ({self.score}/{self.total})"

class Subject(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name

class Question(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    text = models.TextField()
    marks = models.IntegerField(default=1)
    def __str__(self):
        return f"{self.subject.name}: {self.text[:40]}..."

class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)
    def __str__(self):
        return f"{self.text} ({'Correct' if self.is_correct else 'Wrong'})"
