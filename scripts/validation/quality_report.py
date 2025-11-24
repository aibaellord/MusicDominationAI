"""
Quality Report Generator
Generates comprehensive quality reports for processed audio.
"""

import json
import numpy as np
from typing import Dict, Optional
from pathlib import Path


class QualityReportGenerator:
    """
    Generator for comprehensive quality reports.
    """
    
    def __init__(self):
        pass
    
    def generate_report(
        self,
        audio_file: str,
        input_quality: int,
        output_quality: int,
        quality_improvement: int,
        lufs: float,
        true_peak: float,
        phase_correlation: float,
        processing_time: float,
        processing_mode: str
    ) -> Dict:
        """
        Generate quality report.
        
        Args:
            audio_file: Path to audio file
            input_quality: Input quality level (0-10)
            output_quality: Output quality level (0-10)
            quality_improvement: Quality improvement (+levels)
            lufs: LUFS level
            true_peak: True-peak level (dBFS)
            phase_correlation: Phase correlation (0-1)
            processing_time: Processing time (seconds)
            processing_mode: Processing mode used
            
        Returns:
            Quality report dictionary
        """
        report = {
            "audio_file": audio_file,
            "input_quality": input_quality,
            "output_quality": output_quality,
            "quality_improvement": quality_improvement,
            "quality_metrics": {
                "lufs": lufs,
                "true_peak": true_peak,
                "phase_correlation": phase_correlation
            },
            "processing": {
                "time_seconds": processing_time,
                "mode": processing_mode
            },
            "professional_standards": {
                "lufs_compliant": -14.1 <= lufs <= -13.9,  # -14.0 ±0.1
                "true_peak_compliant": true_peak < -0.1,
                "phase_correlation_compliant": phase_correlation > 0.95,
                "quality_compliant": output_quality >= 8
            },
            "overall_compliant": (
                -14.1 <= lufs <= -13.9 and
                true_peak < -0.1 and
                phase_correlation > 0.95 and
                output_quality >= 8
            ),
            "timestamp": str(np.datetime64('now'))
        }
        
        return report
    
    def format_report(self, report: Dict) -> str:
        """Format report as human-readable string."""
        lines = []
        lines.append("=" * 80)
        lines.append("QUALITY REPORT")
        lines.append("=" * 80)
        lines.append("")
        lines.append(f"Audio File: {report['audio_file']}")
        lines.append("")
        lines.append("Quality Metrics:")
        lines.append(f"  Input Quality: {report['input_quality']}/10")
        lines.append(f"  Output Quality: {report['output_quality']}/10")
        lines.append(f"  Quality Improvement: +{report['quality_improvement']} levels")
        lines.append("")
        lines.append("Technical Metrics:")
        lines.append(f"  LUFS: {report['quality_metrics']['lufs']:.2f} dB")
        lines.append(f"  True-Peak: {report['quality_metrics']['true_peak']:.2f} dBFS")
        lines.append(f"  Phase Correlation: {report['quality_metrics']['phase_correlation']:.3f}")
        lines.append("")
        lines.append("Processing:")
        lines.append(f"  Time: {report['processing']['time_seconds']:.2f} seconds")
        lines.append(f"  Mode: {report['processing']['mode']}")
        lines.append("")
        lines.append("Professional Standards Compliance:")
        lines.append(f"  LUFS Compliant: {'✓' if report['professional_standards']['lufs_compliant'] else '✗'}")
        lines.append(f"  True-Peak Compliant: {'✓' if report['professional_standards']['true_peak_compliant'] else '✗'}")
        lines.append(f"  Phase Correlation Compliant: {'✓' if report['professional_standards']['phase_correlation_compliant'] else '✗'}")
        lines.append(f"  Quality Compliant: {'✓' if report['professional_standards']['quality_compliant'] else '✗'}")
        lines.append("")
        lines.append(f"Overall Compliant: {'✓ YES' if report['overall_compliant'] else '✗ NO'}")
        lines.append("")
        
        return "\n".join(lines)
    
    def save_report(self, report: Dict, output_file: str):
        """Save report to file."""
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2)
    
    def save_formatted_report(self, report: Dict, output_file: str):
        """Save formatted report to file."""
        formatted = self.format_report(report)
        with open(output_file, 'w') as f:
            f.write(formatted)


def main():
    """Main function for quality report generation."""
    import sys
    
    if len(sys.argv) < 10:
        print("Usage: python quality_report.py <audio_file> <input_quality> <output_quality> <improvement> <lufs> <true_peak> <phase_corr> <time> <mode> [output_file]")
        return
    
    generator = QualityReportGenerator()
    
    audio_file = sys.argv[1]
    input_quality = int(sys.argv[2])
    output_quality = int(sys.argv[3])
    improvement = int(sys.argv[4])
    lufs = float(sys.argv[5])
    true_peak = float(sys.argv[6])
    phase_corr = float(sys.argv[7])
    processing_time = float(sys.argv[8])
    processing_mode = sys.argv[9]
    output_file = sys.argv[10] if len(sys.argv) > 10 else "quality_report.json"
    
    report = generator.generate_report(
        audio_file, input_quality, output_quality, improvement,
        lufs, true_peak, phase_corr, processing_time, processing_mode
    )
    
    # Print formatted report
    print(generator.format_report(report))
    
    # Save report
    generator.save_report(report, output_file)
    generator.save_formatted_report(report, output_file.replace('.json', '_formatted.txt'))


if __name__ == "__main__":
    main()

