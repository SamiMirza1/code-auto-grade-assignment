from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from django.db.models import Avg, Count
import json

from .models import (
    Assignment, TestCase, Student, Submission,
    GradingAnalytics, PlagiarismResult
)
from .utils.grading_engine import GradingEngine
from .utils.plagiarism_detector import PlagiarismDetector
from .utils.analytics_engine import AnalyticsEngine


# Home view
def home(request):
    """Home page view"""
    context = {
        'assignments_count': Assignment.objects.count(),
        'submissions_count': Submission.objects.count(),
        'students_count': Student.objects.count(),
    }
    return render(request, 'home.html', context)


# Assignment views
@login_required
def assignment_list(request):
    """List all assignments"""
    if request.user.is_staff:
        assignments = Assignment.objects.filter(instructor=request.user)
    else:
        assignments = Assignment.objects.all()
    
    context = {'assignments': assignments}
    return render(request, 'assignments/list.html', context)


@login_required
def assignment_detail(request, assignment_id):
    """View assignment details"""
    assignment = get_object_or_404(Assignment, id=assignment_id)
    test_cases = assignment.test_cases.all()
    
    context = {
        'assignment': assignment,
        'test_cases': test_cases,
    }
    return render(request, 'assignments/detail.html', context)


@login_required
def assignment_create(request):
    """Create new assignment (instructor only)"""
    if not request.user.is_staff:
        return redirect('home')
    
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        instructions = request.POST.get('instructions')
        due_date = request.POST.get('due_date')
        max_score = request.POST.get('max_score', 100)
        language = request.POST.get('language', 'python')
        
        assignment = Assignment.objects.create(
            title=title,
            description=description,
            instructions=instructions,
            due_date=due_date,
            max_score=int(max_score),
            language=language,
            instructor=request.user
        )
        
        return redirect('assignment_detail', assignment_id=assignment.id)
    
    context = {'languages': [('python', 'Python'), ('javascript', 'JavaScript')]}
    return render(request, 'assignments/create.html', context)


# Submission views
@login_required
def submission_create(request, assignment_id):
    """Submit code for an assignment"""
    assignment = get_object_or_404(Assignment, id=assignment_id)
    
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return redirect('student_profile')
    
    if request.method == 'POST':
        code = request.POST.get('code')
        
        # Check if submission already exists
        submission, created = Submission.objects.get_or_create(
            assignment=assignment,
            student=student,
            defaults={
                'code': code,
                'is_late': timezone.now() > assignment.due_date
            }
        )
        
        if not created:
            submission.code = code
            submission.is_late = timezone.now() > assignment.due_date
            submission.save()
        
        # Grade the submission
        grading_result = GradingEngine.grade_submission(submission)
        submission.status = grading_result['status']
        submission.score = grading_result['score']
        submission.feedback = grading_result['feedback']
        submission.test_results = grading_result['test_results']
        submission.save()
        
        return redirect('submission_detail', submission_id=submission.id)
    
    context = {
        'assignment': assignment,
        'language': assignment.language
    }
    return render(request, 'submissions/create.html', context)


@login_required
def submission_detail(request, submission_id):
    """View submission details and results"""
    submission = get_object_or_404(Submission, id=submission_id)
    
    context = {
        'submission': submission,
        'test_results': submission.test_results,
    }
    return render(request, 'submissions/detail.html', context)


@login_required
def submission_list(request, assignment_id):
    """List all submissions for an assignment"""
    assignment = get_object_or_404(Assignment, id=assignment_id)
    
    if not request.user.is_staff:
        return redirect('home')
    
    submissions = assignment.submissions.all()
    
    context = {
        'assignment': assignment,
        'submissions': submissions,
    }
    return render(request, 'submissions/list.html', context)


# Analytics views
@login_required
def analytics_dashboard(request, assignment_id):
    """View analytics dashboard for an assignment"""
    assignment = get_object_or_404(Assignment, id=assignment_id)
    
    if not request.user.is_staff:
        return redirect('home')
    
    # Calculate analytics
    analytics_data = AnalyticsEngine.calculate_assignment_analytics(assignment)
    score_distribution = AnalyticsEngine.get_score_distribution(assignment)
    test_performance = AnalyticsEngine.get_test_case_performance(assignment)
    submission_trends = AnalyticsEngine.get_submission_trends(assignment)
    
    context = {
        'assignment': assignment,
        'analytics': analytics_data,
        'score_distribution': score_distribution,
        'test_performance': test_performance,
        'submission_trends': submission_trends,
    }
    return render(request, 'analytics/dashboard.html', context)


@login_required
def student_statistics(request):
    """View student's personal statistics"""
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return redirect('student_profile')
    
    stats = AnalyticsEngine.get_student_statistics(student)
    submissions = student.submissions.all().order_by('-submission_time')
    
    context = {
        'student': student,
        'stats': stats,
        'submissions': submissions,
    }
    return render(request, 'analytics/student_statistics.html', context)


# Plagiarism views
@login_required
def plagiarism_check(request, assignment_id):
    """Check for plagiarism in assignment submissions"""
    assignment = get_object_or_404(Assignment, id=assignment_id)
    
    if not request.user.is_staff:
        return redirect('home')
    
    submissions = assignment.submissions.filter(status='graded')
    plagiarism_results = []
    
    # Compare all submissions pairwise
    submissions_list = list(submissions)
    for i in range(len(submissions_list)):
        for j in range(i + 1, len(submissions_list)):
            sub1 = submissions_list[i]
            sub2 = submissions_list[j]
            
            result = PlagiarismDetector.compare_submissions(sub1, sub2)
            
            if result['is_flagged']:
                plagiarism_results.append(result)
                
                # Save to database
                PlagiarismResult.objects.create(
                    submission1=sub1,
                    submission2=sub2,
                    similarity_score=result['similarity_score'],
                    detection_method='difflib',
                    details=result
                )
    
    context = {
        'assignment': assignment,
        'plagiarism_results': plagiarism_results,
    }
    return render(request, 'plagiarism/check.html', context)


@login_required
def plagiarism_results(request, assignment_id):
    """View plagiarism detection results"""
    assignment = get_object_or_404(Assignment, id=assignment_id)
    
    if not request.user.is_staff:
        return redirect('home')
    
    results = PlagiarismResult.objects.filter(
        submission1__assignment=assignment
    ).order_by('-similarity_score')
    
    context = {
        'assignment': assignment,
        'results': results,
    }
    return render(request, 'plagiarism/results.html', context)


# API endpoints for AJAX
@csrf_exempt
@require_http_methods(["POST"])
def api_submit_code(request):
    """API endpoint for code submission"""
    try:
        data = json.loads(request.body)
        assignment_id = data.get('assignment_id')
        code = data.get('code')
        
        assignment = get_object_or_404(Assignment, id=assignment_id)
        
        try:
            student = Student.objects.get(user=request.user)
        except Student.DoesNotExist:
            return JsonResponse({'error': 'Student profile not found'}, status=400)
        
        submission, created = Submission.objects.get_or_create(
            assignment=assignment,
            student=student,
            defaults={'code': code, 'is_late': timezone.now() > assignment.due_date}
        )
        
        if not created:
            submission.code = code
            submission.save()
        
        # Grade submission
        grading_result = GradingEngine.grade_submission(submission)
        submission.status = grading_result['status']
        submission.score = grading_result['score']
        submission.feedback = grading_result['feedback']
        submission.test_results = grading_result['test_results']
        submission.save()
        
        return JsonResponse({
            'success': True,
            'score': submission.score,
            'feedback': submission.feedback,
            'test_results': submission.test_results,
        })
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@login_required
def student_profile(request):
    """Student profile view"""
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        if request.method == 'POST':
            student_id = request.POST.get('student_id')
            major = request.POST.get('major')
            
            student = Student.objects.create(
                user=request.user,
                student_id=student_id,
                major=major
            )
            return redirect('student_profile')
        
        return render(request, 'profile/create_student.html')
    
    stats = AnalyticsEngine.get_student_statistics(student)
    submissions = student.submissions.all().order_by('-submission_time')
    
    context = {
        'student': student,
        'stats': stats,
        'submissions': submissions,
    }
    return render(request, 'profile/student_profile.html', context)
