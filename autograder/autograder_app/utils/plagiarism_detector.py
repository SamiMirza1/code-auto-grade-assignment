"""
Plagiarism detection using code similarity analysis
"""
import difflib
import ast
from typing import Dict, Tuple


class PlagiarismDetector:
    """Detects plagiarism in student submissions using code similarity"""
    
    SIMILARITY_THRESHOLD = 0.75  # 75% similarity flags as potential plagiarism
    
    @staticmethod
    def calculate_similarity(code1: str, code2: str) -> Dict:
        """
        Calculate similarity between two code submissions using SequenceMatcher
        
        Args:
            code1: First code submission
            code2: Second code submission
            
        Returns:
            Dictionary with similarity metrics
        """
        matcher = difflib.SequenceMatcher(None, code1, code2)
        similarity_ratio = matcher.ratio()
        
        # Get matching blocks
        matching_blocks = matcher.get_matching_blocks()
        matched_lines = sum(block.size for block in matching_blocks)
        
        return {
            'similarity_score': round(similarity_ratio * 100, 2),
            'matched_chars': matched_lines,
            'method': 'difflib'
        }
    
    @staticmethod
    def get_code_metrics(code: str) -> Dict:
        """
        Extract code metrics for comparison
        
        Args:
            code: Code to analyze
            
        Returns:
            Dictionary with code metrics
        """
        metrics = {
            'lines': len(code.split('\n')),
            'tokens': len(code.split()),
            'functions': 0,
            'classes': 0,
            'imports': 0
        }
        
        try:
            tree = ast.parse(code)
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    metrics['functions'] += 1
                elif isinstance(node, ast.ClassDef):
                    metrics['classes'] += 1
                elif isinstance(node, (ast.Import, ast.ImportFrom)):
                    metrics['imports'] += 1
        except SyntaxError:
            pass
        
        return metrics
    
    @staticmethod
    def compare_submissions(submission1, submission2) -> Dict:
        """
        Compare two submissions for plagiarism
        
        Args:
            submission1: First Submission object
            submission2: Second Submission object
            
        Returns:
            Dictionary with plagiarism detection results
        """
        result = PlagiarismDetector.calculate_similarity(
            submission1.code,
            submission2.code
        )
        
        result['submission1'] = f"{submission1.student.user.username}"
        result['submission2'] = f"{submission2.student.user.username}"
        result['is_flagged'] = result['similarity_score'] >= (
            PlagiarismDetector.SIMILARITY_THRESHOLD * 100
        )
        
        # Add code metrics
        result['metrics1'] = PlagiarismDetector.get_code_metrics(submission1.code)
        result['metrics2'] = PlagiarismDetector.get_code_metrics(submission2.code)
        
        return result
    
    @staticmethod
    def normalize_code(code: str) -> str:
        """
        Normalize code for comparison (remove comments, extra spaces)
        
        Args:
            code: Code to normalize
            
        Returns:
            Normalized code
        """
        lines = []
        for line in code.split('\n'):
            # Remove comments
            if '#' in line:
                line = line[:line.index('#')]
            line = line.strip()
            if line:
                lines.append(line)
        
        return '\n'.join(lines)
    
    @staticmethod
    def detect_structural_similarity(code1: str, code2: str) -> float:
        """
        Detect similarity based on code structure (function/class names, etc)
        
        Args:
            code1: First code
            code2: Second code
            
        Returns:
            Similarity score (0-1)
        """
        try:
            tree1 = ast.parse(code1)
            tree2 = ast.parse(code2)
            
            names1 = set()
            names2 = set()
            
            for node in ast.walk(tree1):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                    names1.add(node.name)
            
            for node in ast.walk(tree2):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                    names2.add(node.name)
            
            if not names1 and not names2:
                return 0.0
            
            intersection = len(names1.intersection(names2))
            union = len(names1.union(names2))
            
            return intersection / union if union > 0 else 0.0
        except SyntaxError:
            return 0.0
