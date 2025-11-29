from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Assignments
    path('assignments/', views.assignment_list, name='assignment_list'),
    path('assignments/create/', views.assignment_create, name='assignment_create'),
    path('assignments/<int:assignment_id>/', views.assignment_detail, name='assignment_detail'),
    
    # Submissions
    path('assignments/<int:assignment_id>/submit/', views.submission_create, name='submission_create'),
    path('submissions/<int:submission_id>/', views.submission_detail, name='submission_detail'),
    path('assignments/<int:assignment_id>/submissions/', views.submission_list, name='submission_list'),
    
    # Analytics
    path('assignments/<int:assignment_id>/analytics/', views.analytics_dashboard, name='analytics_dashboard'),
    path('student/statistics/', views.student_statistics, name='student_statistics'),
    
    # Plagiarism
    path('assignments/<int:assignment_id>/plagiarism/', views.plagiarism_check, name='plagiarism_check'),
    path('assignments/<int:assignment_id>/plagiarism-results/', views.plagiarism_results, name='plagiarism_results'),
    
    # Profile
    path('profile/', views.student_profile, name='student_profile'),
    
    # API
    path('api/submit-code/', views.api_submit_code, name='api_submit_code'),
]
