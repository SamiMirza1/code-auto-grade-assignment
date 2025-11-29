"""
Analytics and statistics for grading data
"""
from django.db.models import Avg, Max, Min, Count
from typing import Dict, List


class AnalyticsEngine:
    """Handles analytics calculations for assignments"""
    
    @staticmethod
    def calculate_assignment_analytics(assignment) -> Dict:
        """
        Calculate analytics for an assignment
        
        Args:
            assignment: Assignment object
            
        Returns:
            Dictionary with analytics data
        """
        submissions = assignment.submissions.all()
        graded_submissions = submissions.filter(status='graded')
        
        analytics_data = {
            'total_submissions': submissions.count(),
            'graded_submissions': graded_submissions.count(),
            'pending_submissions': submissions.filter(status='pending').count(),
            'failed_submissions': submissions.filter(status='failed').count(),
        }
        
        if graded_submissions.exists():
            scores = list(graded_submissions.values_list('score', flat=True))
            analytics_data['average_score'] = round(sum(scores) / len(scores), 2)
            analytics_data['highest_score'] = max(scores)
            analytics_data['lowest_score'] = min(scores)
            
            # Calculate pass rate (assuming 60% is passing)
            passing_count = sum(1 for score in scores if score >= 60)
            analytics_data['pass_rate'] = round((passing_count / len(scores)) * 100, 2)
        else:
            analytics_data['average_score'] = 0.0
            analytics_data['highest_score'] = 0.0
            analytics_data['lowest_score'] = 0.0
            analytics_data['pass_rate'] = 0.0
        
        return analytics_data
    
    @staticmethod
    def get_student_statistics(student) -> Dict:
        """
        Get statistics for a student's submissions
        
        Args:
            student: Student object
            
        Returns:
            Dictionary with student statistics
        """
        submissions = student.submissions.all()
        graded = submissions.filter(status='graded')
        
        stats = {
            'total_assignments': submissions.count(),
            'submitted_count': submissions.count(),
            'graded_count': graded.count(),
            'average_score': 0.0,
            'highest_score': 0.0,
            'lowest_score': 0.0,
            'on_time_count': submissions.filter(is_late=False).count(),
            'late_submissions': submissions.filter(is_late=True).count(),
        }
        
        if graded.exists():
            scores = list(graded.values_list('score', flat=True))
            stats['average_score'] = round(sum(scores) / len(scores), 2)
            stats['highest_score'] = max(scores)
            stats['lowest_score'] = min(scores)
        
        return stats
    
    @staticmethod
    def get_score_distribution(assignment) -> Dict:
        """
        Get score distribution for an assignment
        
        Args:
            assignment: Assignment object
            
        Returns:
            Dictionary with score distribution
        """
        submissions = assignment.submissions.filter(status='graded')
        
        distribution = {
            'A (90-100)': 0,
            'B (80-89)': 0,
            'C (70-79)': 0,
            'D (60-69)': 0,
            'F (<60)': 0,
        }
        
        for submission in submissions:
            score = submission.score
            if score >= 90:
                distribution['A (90-100)'] += 1
            elif score >= 80:
                distribution['B (80-89)'] += 1
            elif score >= 70:
                distribution['C (70-79)'] += 1
            elif score >= 60:
                distribution['D (60-69)'] += 1
            else:
                distribution['F (<60)'] += 1
        
        return distribution
    
    @staticmethod
    def get_test_case_performance(assignment) -> List[Dict]:
        """
        Get performance metrics for each test case
        
        Args:
            assignment: Assignment object
            
        Returns:
            List of test case performance data
        """
        test_cases = assignment.test_cases.all()
        performance_data = []
        
        for test_case in test_cases:
            submissions = assignment.submissions.filter(status='graded')
            
            passed_count = 0
            for submission in submissions:
                try:
                    test_results = submission.test_results
                    for result in test_results:
                        if result.get('test_name') == test_case.test_name and result.get('passed'):
                            passed_count += 1
                except:
                    pass
            
            total = submissions.count()
            pass_rate = (passed_count / total * 100) if total > 0 else 0
            
            performance_data.append({
                'test_name': test_case.test_name,
                'passed_count': passed_count,
                'total_count': total,
                'pass_rate': round(pass_rate, 2),
                'weight': test_case.weight,
            })
        
        return performance_data
    
    @staticmethod
    def get_submission_trends(assignment) -> Dict:
        """
        Get submission trends over time
        
        Args:
            assignment: Assignment object
            
        Returns:
            Dictionary with submission trend data
        """
        from datetime import datetime
        
        submissions = assignment.submissions.all().order_by('submission_time')
        
        trends = {
            'total_submissions': submissions.count(),
            'on_time': submissions.filter(is_late=False).count(),
            'late': submissions.filter(is_late=True).count(),
            'first_submission': submissions.first().submission_time if submissions.exists() else None,
            'last_submission': submissions.last().submission_time if submissions.exists() else None,
        }
        
        return trends
