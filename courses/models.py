
from django.db import models
from django.utils import timezone
from accounts.models import StudentProfile, TeacherProfile

class Course(models.Model):
    name = models.CharField(max_length=200)
    subject = models.CharField(max_length=200)
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE, related_name="courses")
    students = models.ManyToManyField(StudentProfile, related_name="courses", blank=True)
    def __str__(self): return f"{self.subject} - {self.name}"

class CourseContent(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="contents")
    title = models.CharField(max_length=255)
    body = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    @property
    def subject(self): return self.course.subject
    def __str__(self): return self.title
