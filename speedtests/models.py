
from django.db import models
from django.utils import timezone
from accounts.models import StudentProfile

class SpeedTestResult(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    test_name = models.CharField(max_length=255)
    score = models.FloatField()
    taken_at = models.DateTimeField(default=timezone.now)
    def __str__(self): return f"{self.student.user.username} - {self.test_name} ({self.score})"
