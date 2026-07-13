from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('hackers/', views.hacker_list, name='hacker_list'),
    path('hackers/<int:pk>/', views.hacker_detail, name='hacker_detail'),
    path('vulnerabilities/', views.vulnerability_list, name='vulnerability_list'),
    path('vulnerabilities/<int:pk>/', views.vulnerability_detail, name='vulnerability_detail'),
    path('submissions/', views.submission_list, name='submission_list'),
    path('submit/', views.submit_vulnerability, name='submit_vulnerability'),
    path('submissions/<int:pk>/', views.submission_detail, name='submission_detail'),
    path('statistics/', views.statistics, name='statistics'),
    path('submissions/<int:pk>/pdf/', views.generate_pdf, name='generate_pdf'),
]