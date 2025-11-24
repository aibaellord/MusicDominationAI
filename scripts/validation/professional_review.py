"""
Professional Audio Engineer Review System
Framework for collecting professional audio engineer feedback.
"""

import json
import numpy as np
from typing import Dict, List, Optional
from pathlib import Path


class ProfessionalReviewSystem:
    """
    System for collecting and analyzing professional audio engineer reviews.
    """
    
    def __init__(self, review_file: Optional[str] = None):
        self.review_file = review_file or "professional_reviews.json"
        self.reviews = self._load_reviews()
    
    def _load_reviews(self) -> List[Dict]:
        """Load existing reviews."""
        if Path(self.review_file).exists():
            with open(self.review_file, 'r') as f:
                return json.load(f)
        return []
    
    def _save_reviews(self):
        """Save reviews to file."""
        with open(self.review_file, 'w') as f:
            json.dump(self.reviews, f, indent=2)
    
    def submit_review(
        self,
        engineer_name: str,
        audio_file: str,
        quality_score: int,  # 1-10
        comparison_to_reference: str,  # "worse", "equal", "better"
        comments: str,
        approved: bool
    ):
        """
        Submit a professional review.
        
        Args:
            engineer_name: Name of audio engineer
            audio_file: Path to reviewed audio file
            quality_score: Quality score (1-10)
            comparison_to_reference: Comparison to reference master
            comments: Review comments
            approved: Whether output is approved
        """
        review = {
            "engineer_name": engineer_name,
            "audio_file": audio_file,
            "quality_score": quality_score,
            "comparison_to_reference": comparison_to_reference,
            "comments": comments,
            "approved": approved,
            "timestamp": str(np.datetime64('now'))
        }
        
        self.reviews.append(review)
        self._save_reviews()
    
    def get_approval_rate(self) -> float:
        """Get approval rate from all reviews."""
        if not self.reviews:
            return 0.0
        
        approved = sum(1 for r in self.reviews if r["approved"])
        return approved / len(self.reviews)
    
    def get_average_quality_score(self) -> float:
        """Get average quality score from all reviews."""
        if not self.reviews:
            return 0.0
        
        scores = [r["quality_score"] for r in self.reviews]
        return sum(scores) / len(scores)
    
    def get_comparison_stats(self) -> Dict[str, int]:
        """Get statistics on comparison to reference."""
        if not self.reviews:
            return {}
        
        stats = {"worse": 0, "equal": 0, "better": 0}
        for r in self.reviews:
            comparison = r["comparison_to_reference"]
            if comparison in stats:
                stats[comparison] += 1
        
        return stats
    
    def generate_report(self) -> str:
        """Generate review report."""
        if not self.reviews:
            return "No reviews available."
        
        report = []
        report.append("=" * 80)
        report.append("PROFESSIONAL AUDIO ENGINEER REVIEW REPORT")
        report.append("=" * 80)
        report.append("")
        report.append(f"Total Reviews: {len(self.reviews)}")
        report.append(f"Approval Rate: {self.get_approval_rate():.1%}")
        report.append(f"Average Quality Score: {self.get_average_quality_score():.1f}/10")
        report.append("")
        
        comparison_stats = self.get_comparison_stats()
        report.append("Comparison to Reference:")
        for comparison, count in comparison_stats.items():
            report.append(f"  {comparison.capitalize()}: {count}")
        report.append("")
        
        report.append("Individual Reviews:")
        for i, review in enumerate(self.reviews, 1):
            report.append(f"\nReview {i}:")
            report.append(f"  Engineer: {review['engineer_name']}")
            report.append(f"  Quality Score: {review['quality_score']}/10")
            report.append(f"  Comparison: {review['comparison_to_reference']}")
            report.append(f"  Approved: {review['approved']}")
            report.append(f"  Comments: {review['comments']}")
        
        return "\n".join(report)


def main():
    """Main function for professional review system."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python professional_review.py <command> [args]")
        print("Commands:")
        print("  submit <engineer> <audio_file> <score> <comparison> <comments> <approved>")
        print("  report")
        return
    
    system = ProfessionalReviewSystem()
    command = sys.argv[1]
    
    if command == "submit":
        if len(sys.argv) < 8:
            print("Usage: submit <engineer> <audio_file> <score> <comparison> <comments> <approved>")
            return
        
        engineer = sys.argv[2]
        audio_file = sys.argv[3]
        score = int(sys.argv[4])
        comparison = sys.argv[5]
        comments = sys.argv[6]
        approved = sys.argv[7].lower() == "true"
        
        system.submit_review(engineer, audio_file, score, comparison, comments, approved)
        print("Review submitted successfully.")
    
    elif command == "report":
        print(system.generate_report())
    
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()

