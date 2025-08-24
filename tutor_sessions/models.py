
from django.db import models
from django.utils import timezone
from accounts.models import TeacherProfile, StudentProfile

class LiveClass(models.Model):
    subject = models.CharField(max_length=200)
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE)
    start_at = models.DateTimeField(default=timezone.now)
    join_url = models.URLField()
    is_public = models.BooleanField(default=True)
    def __str__(self): return f"{self.subject} by {self.teacher.user.username}"

class OneOnOneRequest(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)
    requested_at = models.DateTimeField(default=timezone.now)
    preferred_slots = models.TextField()
    status = models.CharField(max_length=20, default="pending")
