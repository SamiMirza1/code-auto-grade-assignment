from django.contrib import admin
from .models import (
    Assignment, TestCase, Student, Submission,
    GradingAnalytics, PlagiarismResult
)


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'due_date', 'created_at')
    list_filter = ('created_at', 'due_date', 'language')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at',)


@admin.register(TestCase)
class TestCaseAdmin(admin.ModelAdmin):
    list_display = ('test_name', 'assignment', 'weight', 'is_hidden')
    list_filter = ('assignment', 'is_hidden')
    search_fields = ('test_name', 'assignment__title')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_id', 'major', 'gpa')
    list_filter = ('major',)
    search_fields = ('user__username', 'student_id')


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('student', 'assignment', 'status', 'score', 'submission_time')
    list_filter = ('status', 'assignment', 'submission_time')
    search_fields = ('student__user__username', 'assignment__title')
    readonly_fields = ('submission_time', 'test_results')


@admin.register(GradingAnalytics)
class GradingAnalyticsAdmin(admin.ModelAdmin):
    list_display = ('assignment', 'total_submissions', 'average_score', 'pass_rate')
    readonly_fields = ('updated_at',)


@admin.register(PlagiarismResult)
class PlagiarismResultAdmin(admin.ModelAdmin):
    list_display = ('submission1', 'submission2', 'similarity_score', 'detected_at')
    list_filter = ('similarity_score', 'detection_method')
    search_fields = ('submission1__student__user__username', 'submission2__student__user__username')
