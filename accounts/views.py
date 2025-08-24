
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from speedtests.models import SpeedTestResult
from tutor_sessions.models import LiveClass
from courses.models import CourseContent

@login_required
def dashboard(request):
    latest_content = CourseContent.objects.order_by("-created_at")[:10]
    classes = LiveClass.objects.order_by("-start_at")[:10]
    latest_speed = SpeedTestResult.objects.order_by("-taken_at")[:10]
    return render(request, "accounts/dashboard.html", {"latest_content": latest_content,"classes": classes,"speedtests": latest_speed})
