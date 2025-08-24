# twenty47tutors/urls.py
from django.contrib import admin
from django.urls import path, include
from dashboard import views  # import the view directly

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),         # Root URL
    path('dashboard/', include('dashboard.urls')),  # /dashboard/ URLs
    path('courses/', include('courses.urls')),
    path('parents/', include('parents.urls')),
    path('tutor_sessions/', include('tutor_sessions.urls')),
    path('speedtests/', include('speedtests.urls')),
    path('accounts/', include('accounts.urls')),
]
