from django.urls import path
from . import views

urlpatterns = [
    path('', views.recommended_jobs, name='recommended'),
    path('save/<int:job_id>/', views.save_job, name='save_job'),
    path('remove/<int:job_id>/', views.remove_job, name='remove_job'),
    path('saved/', views.saved_jobs, name='saved_jobs'),
    path('personalized/', views.personalized_jobs, name='personalized_jobs'),
    path('job-alert/', views.job_alert_form, name='job_alert_form'),
    path('job-alert/results/', views.job_alert_results, name='job_alert_results'),
]