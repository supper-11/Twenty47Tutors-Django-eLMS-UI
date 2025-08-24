
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import StudentProfile, ParentProfile, TeacherProfile
from courses.models import Course, CourseContent
from tutor_sessions.models import LiveClass
from speedtests.models import SpeedTestResult
from django.utils import timezone

class Command(BaseCommand):
    help = "Create demo users, profiles, course, content, tutor_sessions and speed tests."

    def handle(self, *args, **kwargs):
        student_u, _ = User.objects.get_or_create(username="student_lee", defaults={"email":"student@example.com"})
        parent_u, _ = User.objects.get_or_create(username="parent_m", defaults={"email":"parent@example.com"})
        teacher_u, _ = User.objects.get_or_create(username="teacher_d", defaults={"email":"teacher@example.com"})
        for u in [student_u, parent_u, teacher_u]:
            u.set_password("Pass@123"); u.save()

        student_p, _ = StudentProfile.objects.get_or_create(user=student_u, defaults={"grade":"Grade 11","attendance_rate":86.0,"phone_number":"+27111111111"})
        parent_p, _ = ParentProfile.objects.get_or_create(user=parent_u, defaults={"phone_number":"+27222222222"})
        teacher_p, _ = TeacherProfile.objects.get_or_create(user=teacher_u, defaults={"subject":"Mathematics","phone_number":"+27333333333"})
        parent_p.students.add(student_p)

        course, _ = Course.objects.get_or_create(name="Algebra Mastery", subject="Mathematics", teacher=teacher_p)
        course.students.add(student_p)
        CourseContent.objects.get_or_create(course=course, title="Factorisation Practice", body="Practice problems set A")
        LiveClass.objects.get_or_create(subject="Algebra Remedial", teacher=teacher_p, join_url="https://meet.example/algebra", start_at=timezone.now())
        SpeedTestResult.objects.get_or_create(student=student_p, test_name="Algebra Speed Test 1", score=73.4)
        self.stdout.write(self.style.SUCCESS("Demo data created. Users: student_lee, parent_m, teacher_d (Pass@123)."))
