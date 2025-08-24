from django.urls import path
from .views import list_classes, request_one_on_one, schedule_class
urlpatterns=[path('',list_classes,name='list_classes'),path('request/',request_one_on_one,name='request_one_on_one'),path('schedule/',schedule_class,name='schedule_class')]
