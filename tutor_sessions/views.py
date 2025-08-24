
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from accounts.models import StudentProfile, TeacherProfile
from .models import LiveClass, OneOnOneRequest

@login_required
def list_classes(request):
    classes = LiveClass.objects.order_by("-start_at")[:50]
    return render(request, "tutor_sessions/list.html", {"classes": classes})

@login_required
def schedule_class(request):
    if request.method == "POST":
        subject = request.POST["subject"]; join_url = request.POST["join_url"]
        teacher = TeacherProfile.objects.first()
        LiveClass.objects.create(subject=subject, teacher=teacher, join_url=join_url, start_at=timezone.now())
        return redirect("list_classes")
    return render(request, "tutor_sessions/schedule.html")

@login_required
def request_one_on_one(request):
    if request.method == "POST":
        subject = request.POST["subject"]; preferred = request.POST["preferred_slots"]
        student = StudentProfile.objects.first(); teacher = TeacherProfile.objects.first()
        OneOnOneRequest.objects.create(student=student, teacher=teacher, subject=subject, preferred_slots=preferred)
        return redirect("list_classes")
    return render(request, "tutor_sessions/request.html")
