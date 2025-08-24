from django.urls import path
from .views import content_list, content_create
urlpatterns=[path('',content_list,name='content_list'),path('new/',content_create,name='content_create')]
