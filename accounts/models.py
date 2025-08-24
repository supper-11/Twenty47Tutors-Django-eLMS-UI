
from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    grade = models.CharField(max_length=20, default="Grade 10")
    attendance_rate = models.FloatField(default=0.0)
    phone_number = models.CharField(max_length=32, blank=True, null=True)
    def __str__(self): return f"StudentProfile({self.user.username})"

class ParentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    students = models.ManyToManyField('StudentProfile', related_name='parents')
    phone_number = models.CharField(max_length=32, blank=True, null=True)
    def __str__(self): return f"ParentProfile({self.user.username})"

class TeacherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100, default="General")
    phone_number = models.CharField(max_length=32, blank=True, null=True)
    def __str__(self): return f"TeacherProfile({self.user.username})"
