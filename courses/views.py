
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Course, CourseContent

@login_required
def content_list(request):
    contents = CourseContent.objects.order_by("-created_at")[:50]
    return render(request, "courses/content_list.html", {"contents": contents})

@login_required
def content_create(request):
    if request.method == "POST":
        title = request.POST.get("title"); body = request.POST.get("body"); course_id = request.POST.get("course_id")
        course = Course.objects.get(id=course_id)
        CourseContent.objects.create(course=course, title=title, body=body, created_at=timezone.now())
        return redirect("content_list")
    courses = Course.objects.all()
    return render(request, "courses/content_create.html", {"courses": courses})
