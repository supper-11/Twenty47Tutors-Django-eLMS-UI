
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import StudentProfile
from .models import SpeedTestResult

@login_required
def list_results(request):
    results = SpeedTestResult.objects.order_by("-taken_at")[:50]
    return render(request, "speedtests/list.html", {"results": results})

@login_required
def create_result(request):
    if request.method == "POST":
        student = StudentProfile.objects.first()
        test_name = request.POST["test_name"]; score = float(request.POST["score"])
        SpeedTestResult.objects.create(student=student, test_name=test_name, score=score)
        return redirect("speedtest_list")
    return render(request, "speedtests/create.html")
