"""
CI Objective Metrics Checker
Validates processed audio against technical standards (LUFS, true-peak, etc.)
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

from dsp.psychoacoustics import lufs_integrated
from dsp.limiter import compute_true_peak


def check_audio_file(
    path: str,
    min_lufs: float = -14.5,
    max_lufs: float = -13.5,
    max_true_peak: float = -0.1,
) -> tuple[bool, list[str]]:
    """Check a single audio file against metrics"""
    errors = []
    
    try:
        y, sr = sf.read(path, dtype="float32")
        if y.ndim > 1:
            y_mono = np.mean(y, axis=1)
        else:
            y_mono = y
        
        # Check LUFS
        lufs = lufs_integrated(y_mono, sr)
        if lufs < min_lufs:
            errors.append(f"LUFS {lufs:.2f} below minimum {min_lufs:.2f}")
        if lufs > max_lufs:
            errors.append(f"LUFS {lufs:.2f} above maximum {max_lufs:.2f}")
        
        # Check true peak
        tp = compute_true_peak(y, sr)
        if tp > max_true_peak:
            errors.append(f"True peak {tp:.2f} dBFS exceeds maximum {max_true_peak:.2f} dBFS")
        
        return len(errors) == 0, errors
    
    except Exception as e:
        return False, [f"Error processing file: {str(e)}"]


def main():
    ap = argparse.ArgumentParser(description="CI Objective Metrics Checker")
    ap.add_argument("--dir", default="tests/fixtures/processed", help="Directory of processed audio files")
    ap.add_argument("--min-lufs", type=float, default=-14.5, help="Minimum LUFS")
    ap.add_argument("--max-lufs", type=float, default=-13.5, help="Maximum LUFS")
    ap.add_argument("--max-true-peak", type=float, default=-0.1, help="Maximum true peak (dBFS)")
    args = ap.parse_args()
    
    dir_path = Path(args.dir)
    if not dir_path.exists():
        print(f"Directory not found: {args.dir}")
        sys.exit(1)
    
    audio_files = list(dir_path.glob("*.wav")) + list(dir_path.glob("*.flac"))
    
    if not audio_files:
        print(f"No audio files found in {args.dir}")
        sys.exit(1)
    
    all_passed = True
    for audio_file in audio_files:
        passed, errors = check_audio_file(
            str(audio_file),
            min_lufs=args.min_lufs,
            max_lufs=args.max_lufs,
            max_true_peak=args.max_true_peak,
        )
        if not passed:
            all_passed = False
            print(f"❌ {audio_file.name}:")
            for error in errors:
                print(f"   {error}")
        else:
            print(f"✅ {audio_file.name}: PASSED")
    
    if not all_passed:
        sys.exit(1)
    else:
        print(f"\n✅ All {len(audio_files)} files passed quality checks")
        sys.exit(0)


if __name__ == "__main__":
    main()

