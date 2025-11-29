from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Assignment(models.Model):
    """Model for programming assignments"""
    title = models.CharField(max_length=255)
    description = models.TextField()
    instructor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assignments')
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField()
    max_score = models.IntegerField(default=100)
    language = models.CharField(
        max_length=20,
        choices=[('python', 'Python'), ('javascript', 'JavaScript')],
        default='python'
    )
    instructions = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class TestCase(models.Model):
    """Model for test cases associated with assignments"""
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='test_cases')
    test_name = models.CharField(max_length=255)
    test_code = models.TextField()
    expected_output = models.TextField()
    weight = models.IntegerField(default=1)
    is_hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.assignment.title} - {self.test_name}"

    class Meta:
        ordering = ['created_at']


class Student(models.Model):
    """Model for student information"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=50, unique=True)
    major = models.CharField(max_length=100, blank=True, null=True)
    gpa = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"


class Submission(models.Model):
    """Model for student submissions"""
    SUBMISSION_STATUS = [
        ('pending', 'Pending'),
        ('graded', 'Graded'),
        ('failed', 'Failed'),
    ]

    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='submissions')
    code = models.TextField()
    submission_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=SUBMISSION_STATUS, default='pending')
    score = models.FloatField(null=True, blank=True)
    feedback = models.TextField(blank=True, null=True)
    test_results = models.JSONField(default=dict, blank=True)
    is_late = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student.user.username} - {self.assignment.title}"

    class Meta:
        ordering = ['-submission_time']
        unique_together = ('assignment', 'student')


class GradingAnalytics(models.Model):
    """Model for storing grading analytics"""
    assignment = models.OneToOneField(Assignment, on_delete=models.CASCADE, related_name='analytics')
    total_submissions = models.IntegerField(default=0)
    graded_submissions = models.IntegerField(default=0)
    average_score = models.FloatField(default=0.0)
    highest_score = models.FloatField(default=0.0)
    lowest_score = models.FloatField(default=0.0)
    pass_rate = models.FloatField(default=0.0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Analytics for {self.assignment.title}"


class PlagiarismResult(models.Model):
    """Model for plagiarism detection results"""
    submission1 = models.ForeignKey(Submission, on_delete=models.CASCADE, related_name='plagiarism_as_sub1')
    submission2 = models.ForeignKey(Submission, on_delete=models.CASCADE, related_name='plagiarism_as_sub2')
    similarity_score = models.FloatField()
    matched_lines = models.IntegerField(default=0)
    detection_method = models.CharField(
        max_length=50,
        choices=[('difflib', 'DiffLib'), ('ast', 'AST Analysis')],
        default='difflib'
    )
    detected_at = models.DateTimeField(auto_now_add=True)
    details = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"Plagiarism Check: {self.submission1.student} vs {self.submission2.student}"

    class Meta:
        ordering = ['-similarity_score']
