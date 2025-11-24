"""
CI Quality Gate for AB/X Testing
Checks AB/X results against quality thresholds and fails if metrics are below standards.
"""

from __future__ import annotations

import argparse
import csv
import sys
from typing import Dict, List


def load_abx_results(csv_path: str) -> List[Dict[str, float]]:
    """Load AB/X results from CSV"""
    results = []
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            results.append({k: float(v) if v.replace(".", "").replace("-", "").isdigit() else v for k, v in row.items()})
    return results


def check_quality_gates(results: List[Dict[str, float]]) -> tuple[bool, List[str]]:
    """
    Check AB/X results against quality gates.
    
    Returns:
        (passed, error_messages)
    """
    errors = []
    
    if not results:
        return False, ["No AB/X results found"]
    
    # Check LUFS consistency (A and B should be similar, X should match chosen)
    for i, row in enumerate(results):
        lufs_a = row.get("lufs_a", 0.0)
        lufs_b = row.get("lufs_b", 0.0)
        lufs_x = row.get("lufs_x", 0.0)
        is_x_a = row.get("is_x_a", 0) == 1
        
        # LUFS should be within target range (-14.0 ± 1.0)
        target_lufs = -14.0
        tolerance = 1.0
        
        for name, lufs in [("A", lufs_a), ("B", lufs_b), ("X", lufs_x)]:
            if abs(lufs - target_lufs) > tolerance:
                errors.append(f"Row {i}: {name} LUFS {lufs:.2f} outside target range [{target_lufs - tolerance}, {target_lufs + tolerance}]")
        
        # X should match the chosen source (A or B)
        expected_lufs = lufs_a if is_x_a else lufs_b
        if abs(lufs_x - expected_lufs) > 0.5:  # Allow small tolerance
            errors.append(f"Row {i}: X LUFS {lufs_x:.2f} doesn't match chosen source (expected {expected_lufs:.2f})")
        
        # Check RMS consistency
        rms_a = row.get("rms_a", 0.0)
        rms_b = row.get("rms_b", 0.0)
        rms_x = row.get("rms_x", 0.0)
        
        # RMS should be reasonable (not too quiet or too loud)
        for name, rms in [("A", rms_a), ("B", rms_b), ("X", rms_x)]:
            if rms < 0.01 or rms > 1.0:
                errors.append(f"Row {i}: {name} RMS {rms:.4f} outside reasonable range [0.01, 1.0]")
    
    # Check overall statistics
    avg_lufs_a = sum(r.get("lufs_a", 0.0) for r in results) / len(results)
    avg_lufs_b = sum(r.get("lufs_b", 0.0) for r in results) / len(results)
    
    if abs(avg_lufs_a - avg_lufs_b) > 2.0:
        errors.append(f"Average LUFS difference between A and B too large: {abs(avg_lufs_a - avg_lufs_b):.2f} dB")
    
    return len(errors) == 0, errors


def main():
    ap = argparse.ArgumentParser(description="CI Quality Gate for AB/X results")
    ap.add_argument("csv_path", help="Path to AB/X results CSV")
    ap.add_argument("--fail-on-warnings", action="store_true", help="Fail on warnings, not just errors")
    args = ap.parse_args()
    
    results = load_abx_results(args.csv_path)
    passed, errors = check_quality_gates(results)
    
    if errors:
        print("Quality gate FAILED:")
        for error in errors:
            print(f"  ❌ {error}")
        sys.exit(1)
    else:
        print(f"✅ Quality gate PASSED ({len(results)} test cases)")
        sys.exit(0)


if __name__ == "__main__":
    main()

