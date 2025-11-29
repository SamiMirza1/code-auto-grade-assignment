# Sample Data Setup Script
# Run this to populate database with sample assignments and test cases
# Usage: python manage.py shell
#        >>> from sample_data import create_sample_data
#        >>> create_sample_data()

from django.contrib.auth.models import User
from autograder_app.models import Assignment, TestCase, Student
from datetime import datetime, timedelta

def create_sample_data():
    """Create sample assignments and test cases for testing"""
    
    # Create sample instructor
    instructor, _ = User.objects.get_or_create(
        username='instructor',
        defaults={
            'email': 'instructor@example.com',
            'is_staff': True,
        }
    )
    
    # Create sample students
    students = []
    for i in range(3):
        user, _ = User.objects.get_or_create(
            username=f'student{i+1}',
            defaults={
                'email': f'student{i+1}@example.com',
                'first_name': f'Student',
                'last_name': f'{i+1}'
            }
        )
        student, _ = Student.objects.get_or_create(
            user=user,
            defaults={
                'student_id': f'S{1000+i+1}',
                'major': 'Computer Science',
                'gpa': 3.5 - (i * 0.2)
            }
        )
        students.append(student)
    
    # ===== ASSIGNMENT 1: ADD FUNCTION =====
    assignment1, _ = Assignment.objects.get_or_create(
        title='Add Function',
        defaults={
            'description': 'Write a simple function that adds two numbers.',
            'instructor': instructor,
            'language': 'python',
            'max_score': 100,
            'due_date': datetime.now() + timedelta(days=7),
            'instructions': '''Write a function add(a, b) that:
- Takes two numbers as input
- Returns their sum
- Works with positive and negative numbers

Example:
add(2, 3) should return 5
add(-1, 1) should return 0
'''
        }
    )
    
    # Test cases for Assignment 1
    TestCase.objects.get_or_create(
        assignment=assignment1,
        test_name='Test Basic Addition',
        defaults={
            'test_code': 'assert add(2, 3) == 5',
            'expected_output': '',
            'weight': 3,
            'is_hidden': False
        }
    )
    
    TestCase.objects.get_or_create(
        assignment=assignment1,
        test_name='Test Negative Numbers',
        defaults={
            'test_code': 'assert add(-1, 1) == 0',
            'expected_output': '',
            'weight': 3,
            'is_hidden': False
        }
    )
    
    TestCase.objects.get_or_create(
        assignment=assignment1,
        test_name='Test Large Numbers',
        defaults={
            'test_code': 'assert add(1000, 2000) == 3000',
            'expected_output': '',
            'weight': 2,
            'is_hidden': False
        }
    )
    
    # ===== ASSIGNMENT 2: FIBONACCI FUNCTION =====
    assignment2, _ = Assignment.objects.get_or_create(
        title='Fibonacci Sequence',
        defaults={
            'description': 'Write a function that generates Fibonacci numbers.',
            'instructor': instructor,
            'language': 'python',
            'max_score': 100,
            'due_date': datetime.now() + timedelta(days=14),
            'instructions': '''Write a function fibonacci(n) that:
- Takes an integer n as input
- Returns a list of the first n Fibonacci numbers
- Each number should be the sum of the two preceding ones
- Starting sequence: 0, 1

Example:
fibonacci(5) should return [0, 1, 1, 2, 3]
fibonacci(0) should return []
'''
        }
    )
    
    # Test cases for Assignment 2
    TestCase.objects.get_or_create(
        assignment=assignment2,
        test_name='Test Basic Sequence',
        defaults={
            'test_code': 'assert fibonacci(5) == [0, 1, 1, 2, 3]',
            'expected_output': '',
            'weight': 4,
            'is_hidden': False
        }
    )
    
    TestCase.objects.get_or_create(
        assignment=assignment2,
        test_name='Test Edge Case - Zero',
        defaults={
            'test_code': 'assert fibonacci(0) == []',
            'expected_output': '',
            'weight': 2,
            'is_hidden': False
        }
    )
    
    TestCase.objects.get_or_create(
        assignment=assignment2,
        test_name='Test Single Element',
        defaults={
            'test_code': 'assert fibonacci(1) == [0]',
            'expected_output': '',
            'weight': 2,
            'is_hidden': False
        }
    )
    
    TestCase.objects.get_or_create(
        assignment=assignment2,
        test_name='Test Larger Sequence',
        defaults={
            'test_code': 'result = fibonacci(10)\nassert len(result) == 10\nassert result[-1] == 34',
            'expected_output': '',
            'weight': 3,
            'is_hidden': False
        }
    )
    
    # ===== ASSIGNMENT 3: PALINDROME CHECKER =====
    assignment3, _ = Assignment.objects.get_or_create(
        title='Palindrome Checker',
        defaults={
            'description': 'Write a function to check if a string is a palindrome.',
            'instructor': instructor,
            'language': 'python',
            'max_score': 100,
            'due_date': datetime.now() + timedelta(days=21),
            'instructions': '''Write a function is_palindrome(s) that:
- Takes a string s as input
- Returns True if the string is a palindrome, False otherwise
- Should be case-insensitive
- Should ignore spaces

Example:
is_palindrome("racecar") should return True
is_palindrome("hello") should return False
is_palindrome("A man a plan a canal Panama") should return True
'''
        }
    )
    
    # Test cases for Assignment 3
    TestCase.objects.get_or_create(
        assignment=assignment3,
        test_name='Test Simple Palindrome',
        defaults={
            'test_code': 'assert is_palindrome("racecar") == True',
            'expected_output': '',
            'weight': 3,
            'is_hidden': False
        }
    )
    
    TestCase.objects.get_or_create(
        assignment=assignment3,
        test_name='Test Non-Palindrome',
        defaults={
            'test_code': 'assert is_palindrome("hello") == False',
            'expected_output': '',
            'weight': 3,
            'is_hidden': False
        }
    )
    
    TestCase.objects.get_or_create(
        assignment=assignment3,
        test_name='Test Case Insensitive',
        defaults={
            'test_code': 'assert is_palindrome("RaCeCaR") == True',
            'expected_output': '',
            'weight': 2,
            'is_hidden': False
        }
    )
    
    TestCase.objects.get_or_create(
        assignment=assignment3,
        test_name='Test With Spaces',
        defaults={
            'test_code': 'assert is_palindrome("A man a plan a canal Panama") == True',
            'expected_output': '',
            'weight': 2,
            'is_hidden': False
        }
    )
    
    print("=" * 60)
    print("SAMPLE DATA CREATED SUCCESSFULLY!")
    print("=" * 60)
    print("\nCreated Users:")
    print("  Instructor:")
    print("    - Username: instructor")
    print("    - Email: instructor@example.com")
    print("\n  Students:")
    print("    - Username: student1, Email: student1@example.com")
    print("    - Username: student2, Email: student2@example.com")
    print("    - Username: student3, Email: student3@example.com")
    print("\nCreated Assignments:")
    print("  1. Add Function (100 points)")
    print("     - 3 test cases (weight: 3, 3, 2 = total 8)")
    print("\n  2. Fibonacci Sequence (100 points)")
    print("     - 4 test cases (weight: 4, 2, 2, 3 = total 11)")
    print("\n  3. Palindrome Checker (100 points)")
    print("     - 4 test cases (weight: 3, 3, 2, 2 = total 10)")
    print("\n" + "=" * 60)
    print("NEXT STEPS:")
    print("  1. Go to http://localhost:8000/assignments/")
    print("  2. Try submitting code (check examples below)")
    print("=" * 60)
    print("\nEXAMPLE SUBMISSIONS:")
    print("\nAssignment 1 - Add Function (should score 100%):")
    print("  def add(a, b):")
    print("      return a + b")
    print("\nAssignment 2 - Fibonacci (should score 100%):")
    print("  def fibonacci(n):")
    print("      if n == 0: return []")
    print("      if n == 1: return [0]")
    print("      fib = [0, 1]")
    print("      for i in range(2, n):")
    print("          fib.append(fib[-1] + fib[-2])")
    print("      return fib")
    print("\nAssignment 3 - Palindrome (should score 100%):")
    print("  def is_palindrome(s):")
    print("      clean = s.replace(' ', '').lower()")
    print("      return clean == clean[::-1]")
    print("=" * 60)
