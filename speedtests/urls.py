from django.urls import path
from .views import list_results, create_result
urlpatterns=[path('',list_results,name='speedtest_list'),path('new/',create_result,name='speedtest_create')]
