#!/usr/bin/env python
"""Re-grade submission #5 after fixing whitespace"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'autograder_project.settings')
django.setup()

from autograder_app.models import Submission
from autograder_app.utils.grading_engine import GradingEngine

s = Submission.objects.get(id=5)
print(f"Original code (first 50 chars): {repr(s.code[:50])}")

# Trim leading/trailing whitespace
s.code = s.code.strip()
s.save()

print(f"Trimmed code (first 50 chars): {repr(s.code[:50])}")

# Re-grade
result = GradingEngine.grade_submission(s)
s.status = result['status']
s.score = result['score']
s.feedback = result['feedback']
s.test_results = result['test_results']
s.save()

print("\n" + "=" * 60)
print("GRADING RESULTS FOR SUBMISSION #5")
print("=" * 60)
print(f"Score: {s.score} / {s.assignment.max_score}")
print(f"Status: {s.status}")
print("\nTest Results:")
for i, tr in enumerate(s.test_results, 1):
    status = "✓ PASS" if tr['passed'] else "✗ FAIL"
    print(f"{i}. {tr['test_name']} [{status}]")
    if tr['error']:
        print(f"   Error: {tr['error']}")
print("=" * 60)
