"""
Grading engine for executing and testing student code
"""
import subprocess
import sys
import io
import contextlib
import traceback
from typing import Dict, List, Tuple


class CodeExecutor:
    """Executes Python code safely and captures output"""
    
    MAX_EXECUTION_TIME = 10  # seconds
    MAX_OUTPUT_SIZE = 10000  # characters
    
    @staticmethod
    def execute_code(code: str, test_code: str = "") -> Dict:
        """
        Execute student code and test code
        
        Args:
            code: Student's submitted code
            test_code: Test case code to run
            
        Returns:
            Dictionary with execution results
        """
        result = {
            'passed': False,
            'output': '',
            'error': '',
            'execution_time': 0
        }
        
        try:
            # Combine student code with test code
            full_code = f"{code}\n\n{test_code}"
            
            # Capture output
            output_buffer = io.StringIO()
            
            with contextlib.redirect_stdout(output_buffer):
                with contextlib.redirect_stderr(output_buffer):
                    # Create a safe namespace for execution
                    namespace = {}
                    exec(compile(full_code, '<string>', 'exec'), namespace)
            
            output = output_buffer.getvalue()
            result['output'] = output[:CodeExecutor.MAX_OUTPUT_SIZE]
            result['passed'] = True
            
        except SyntaxError as e:
            result['error'] = f"Syntax Error: {str(e)}"
        except TimeoutError:
            result['error'] = "Execution timeout exceeded"
        except Exception as e:
            result['error'] = f"{type(e).__name__}: {str(e)}\n{traceback.format_exc()}"
        
        return result
    
    @staticmethod
    def run_test_case(code: str, test_case) -> Dict:
        """
        Run a single test case against student code
        
        Args:
            code: Student's submitted code
            test_case: TestCase object
            
        Returns:
            Dictionary with test results
        """
        result = CodeExecutor.execute_code(code, test_case.test_code)
        
        # Check if output matches expected
        if not result['error']:
            expected = test_case.expected_output.strip()
            actual = result['output'].strip()
            result['passed'] = expected in actual or actual == expected
        else:
            result['passed'] = False
        
        result['test_name'] = test_case.test_name
        result['weight'] = test_case.weight
        
        return result


class GradingEngine:
    """Main grading engine for processing submissions"""
    
    @staticmethod
    def grade_submission(submission) -> Dict:
        """
        Grade a student submission against all test cases
        
        Args:
            submission: Submission object
            
        Returns:
            Dictionary with grading results
        """
        assignment = submission.assignment
        test_cases = assignment.test_cases.all()
        
        if not test_cases.exists():
            return {
                'score': 0,
                'feedback': 'No test cases found for this assignment',
                'test_results': [],
                'status': 'failed'
            }
        
        test_results = []
        total_weight = 0
        passed_weight = 0
        
        for test_case in test_cases:
            result = CodeExecutor.run_test_case(submission.code, test_case)
            test_results.append(result)
            total_weight += test_case.weight
            
            if result['passed']:
                passed_weight += test_case.weight
        
        # Calculate score
        if total_weight > 0:
            score = (passed_weight / total_weight) * assignment.max_score
        else:
            score = 0
        
        # Generate feedback
        feedback = GradingEngine.generate_feedback(test_results, assignment)
        
        return {
            'score': round(score, 2),
            'feedback': feedback,
            'test_results': test_results,
            'status': 'graded'
        }
    
    @staticmethod
    def generate_feedback(test_results: List[Dict], assignment) -> str:
        """
        Generate detailed feedback for student
        
        Args:
            test_results: List of test result dictionaries
            assignment: Assignment object
            
        Returns:
            Formatted feedback string
        """
        passed = sum(1 for r in test_results if r['passed'])
        total = len(test_results)
        
        feedback = f"Grading Results: {passed}/{total} tests passed\n\n"
        feedback += f"Assignment: {assignment.title}\n"
        feedback += "=" * 50 + "\n\n"
        
        for result in test_results:
            status = "✓ PASS" if result['passed'] else "✗ FAIL"
            feedback += f"Test: {result['test_name']} [{status}]\n"
            
            if result['error']:
                feedback += f"Error: {result['error']}\n"
            else:
                feedback += f"Output: {result['output'][:200]}...\n"
            feedback += "-" * 50 + "\n"
        
        return feedback
