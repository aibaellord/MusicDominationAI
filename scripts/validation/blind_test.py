"""
Blind A/B Testing System
Framework for automated blind A/B testing.
"""

import json
import numpy as np
import random
from typing import Dict, List, Tuple, Optional
from pathlib import Path


class BlindABTest:
    """
    System for conducting blind A/B tests.
    """
    
    def __init__(self, test_file: Optional[str] = None):
        self.test_file = test_file or "blind_ab_tests.json"
        self.tests = self._load_tests()
    
    def _load_tests(self) -> List[Dict]:
        """Load existing tests."""
        if Path(self.test_file).exists():
            with open(self.test_file, 'r') as f:
                return json.load(f)
        return []
    
    def _save_tests(self):
        """Save tests to file."""
        with open(self.test_file, 'w') as f:
            json.dump(self.tests, f, indent=2)
    
    def create_test(
        self,
        test_name: str,
        reference_file: str,
        test_file: str,
        description: str = ""
    ) -> str:
        """
        Create a new blind A/B test.
        
        Args:
            test_name: Name of test
            reference_file: Path to reference audio
            test_file: Path to test audio (AuroraMaximus output)
            description: Test description
            
        Returns:
            Test ID
        """
        test_id = f"test_{len(self.tests) + 1}"
        
        test = {
            "test_id": test_id,
            "test_name": test_name,
            "reference_file": reference_file,
            "test_file": test_file,
            "description": description,
            "responses": [],
            "created": str(np.datetime64('now'))
        }
        
        self.tests.append(test)
        self._save_tests()
        
        return test_id
    
    def submit_response(
        self,
        test_id: str,
        listener_id: str,
        preferred_file: str,  # "reference" or "test"
        confidence: int,  # 1-5
        comments: str = ""
    ):
        """
        Submit a listener response.
        
        Args:
            test_id: Test ID
            listener_id: Listener identifier
            preferred_file: Which file was preferred
            confidence: Confidence level (1-5)
            comments: Optional comments
        """
        test = self._get_test(test_id)
        if not test:
            raise ValueError(f"Test {test_id} not found")
        
        response = {
            "listener_id": listener_id,
            "preferred_file": preferred_file,
            "confidence": confidence,
            "comments": comments,
            "timestamp": str(np.datetime64('now'))
        }
        
        test["responses"].append(response)
        self._save_tests()
    
    def _get_test(self, test_id: str) -> Optional[Dict]:
        """Get test by ID."""
        for test in self.tests:
            if test["test_id"] == test_id:
                return test
        return None
    
    def get_preference_score(self, test_id: str) -> float:
        """
        Get preference score for test.
        
        Returns:
            Preference score (0.0-1.0), where >0.5 means test is preferred
        """
        test = self._get_test(test_id)
        if not test or not test["responses"]:
            return 0.0
        
        test_preferences = sum(1 for r in test["responses"] if r["preferred_file"] == "test")
        total_responses = len(test["responses"])
        
        return test_preferences / total_responses if total_responses > 0 else 0.0
    
    def get_test_results(self, test_id: str) -> Dict:
        """Get detailed results for a test."""
        test = self._get_test(test_id)
        if not test:
            return {}
        
        preference_score = self.get_preference_score(test_id)
        total_responses = len(test["responses"])
        
        return {
            "test_id": test_id,
            "test_name": test["test_name"],
            "preference_score": preference_score,
            "preference_percentage": preference_score * 100,
            "total_responses": total_responses,
            "meets_threshold": preference_score > 0.85,
            "responses": test["responses"]
        }
    
    def generate_report(self) -> str:
        """Generate comprehensive test report."""
        if not self.tests:
            return "No tests available."
        
        report = []
        report.append("=" * 80)
        report.append("BLIND A/B TEST REPORT")
        report.append("=" * 80)
        report.append("")
        
        for test in self.tests:
            test_id = test["test_id"]
            results = self.get_test_results(test_id)
            
            report.append(f"Test: {test['test_name']} ({test_id})")
            report.append(f"  Preference Score: {results['preference_percentage']:.1f}%")
            report.append(f"  Total Responses: {results['total_responses']}")
            report.append(f"  Meets Threshold (>85%): {'✓' if results['meets_threshold'] else '✗'}")
            report.append("")
        
        # Overall statistics
        all_scores = [self.get_preference_score(t["test_id"]) for t in self.tests if t["responses"]]
        if all_scores:
            avg_score = sum(all_scores) / len(all_scores)
            report.append(f"Average Preference Score: {avg_score * 100:.1f}%")
            report.append(f"Overall Meets Threshold: {'✓' if avg_score > 0.85 else '✗'}")
        
        return "\n".join(report)


def main():
    """Main function for blind A/B testing."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python blind_test.py <command> [args]")
        print("Commands:")
        print("  create <name> <reference> <test> [description]")
        print("  respond <test_id> <listener> <preferred> <confidence> [comments]")
        print("  results <test_id>")
        print("  report")
        return
    
    system = BlindABTest()
    command = sys.argv[1]
    
    if command == "create":
        if len(sys.argv) < 5:
            print("Usage: create <name> <reference> <test> [description]")
            return
        
        name = sys.argv[2]
        reference = sys.argv[3]
        test = sys.argv[4]
        description = sys.argv[5] if len(sys.argv) > 5 else ""
        
        test_id = system.create_test(name, reference, test, description)
        print(f"Test created: {test_id}")
    
    elif command == "respond":
        if len(sys.argv) < 6:
            print("Usage: respond <test_id> <listener> <preferred> <confidence> [comments]")
            return
        
        test_id = sys.argv[2]
        listener = sys.argv[3]
        preferred = sys.argv[4]
        confidence = int(sys.argv[5])
        comments = sys.argv[6] if len(sys.argv) > 6 else ""
        
        system.submit_response(test_id, listener, preferred, confidence, comments)
        print("Response submitted successfully.")
    
    elif command == "results":
        if len(sys.argv) < 3:
            print("Usage: results <test_id>")
            return
        
        test_id = sys.argv[2]
        results = system.get_test_results(test_id)
        print(json.dumps(results, indent=2))
    
    elif command == "report":
        print(system.generate_report())
    
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()

