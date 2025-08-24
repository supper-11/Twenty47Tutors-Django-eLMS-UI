from django.urls import path
from .views import dashboard, progress_detail
urlpatterns=[path('dashboard/',dashboard,name='parent_dashboard'),path('progress/<int:student_id>/',progress_detail,name='student_progress')]
