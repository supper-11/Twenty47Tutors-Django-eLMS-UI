
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from accounts.models import ParentProfile, StudentProfile
from speedtests.models import SpeedTestResult

@login_required
def dashboard(request):
    parent = get_object_or_404(ParentProfile, user=request.user)
    data = []
    for s in parent.students.all():
        speedtests = SpeedTestResult.objects.filter(student=s).order_by("-taken_at")[:5]
        data.append({"student": s, "speedtests": speedtests})
    return render(request, "parents/dashboard.html", {"items": data})

@login_required
def progress_detail(request, student_id):
    student = get_object_or_404(StudentProfile, id=student_id)
    speedtests = SpeedTestResult.objects.filter(student=student).order_by("-taken_at")[:20]
    return render(request, "parents/progress_detail.html", {"student": student, "speedtests": speedtests})
