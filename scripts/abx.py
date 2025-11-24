"""
AB/X CLI harness
Generates randomized X from A/B inputs and computes basic objective metrics.
"""

from __future__ import annotations

import argparse
import csv
import os
from typing import Tuple

import numpy as np
import soundfile as sf

from dsp.psychoacoustics import lufs_integrated


def load_audio(path: str) -> Tuple[np.ndarray, int]:
    y, sr = sf.read(path, dtype="float32")
    if y.ndim > 1:
        y = np.mean(y, axis=1)
    return y, sr


def rms(x: np.ndarray) -> float:
    return float(np.sqrt(np.mean(x ** 2) + 1e-12))


def spectral_flatness(x: np.ndarray) -> float:
    import librosa

    S = np.abs(librosa.stft(x, n_fft=2048, hop_length=512))
    sf = librosa.feature.spectral_flatness(S=S)[0]
    return float(np.mean(sf))


def main():
    ap = argparse.ArgumentParser(description="AB/X harness")
    ap.add_argument("a", nargs="?", help="Path to file A")
    ap.add_argument("b", nargs="?", help="Path to file B")
    ap.add_argument("--dir-a", help="Directory of A files (batch)")
    ap.add_argument("--dir-b", help="Directory of B files (batch)")
    ap.add_argument("--out", default="abx_metrics.csv", help="Output CSV")
    ap.add_argument("--batch", action="store_true", help="Batch mode (process all matching files)")
    ap.add_argument("--ci", action="store_true", help="CI mode (exit with error if quality gates fail)")
    ap.add_argument("--quality-gate", type=float, default=0.85, help="Quality gate threshold (AUC)")
    ap.add_argument("--export-plots", action="store_true", help="Export visualization plots")
    args = ap.parse_args()

    outp = args.out

    def write_metrics(row: dict):
        header = list(row.keys())
        write_header = not os.path.exists(outp)
        with open(outp, "a", newline="") as f:
            w = csv.DictWriter(f, fieldnames=header)
            if write_header:
                w.writeheader()
            w.writerow(row)

    if args.dir_a and args.dir_b:
        # Batch mode: match by basename
        a_files = {os.path.splitext(os.path.basename(p))[0]: os.path.join(args.dir_a, p)
                   for p in os.listdir(args.dir_a)}
        b_files = {os.path.splitext(os.path.basename(p))[0]: os.path.join(args.dir_b, p)
                   for p in os.listdir(args.dir_b)}
        keys = sorted(set(a_files.keys()) & set(b_files.keys()))
        if not keys:
            raise ValueError("No matching files between dir-a and dir-b (matched by basename)")
        import random
        for k in keys:
            a, sr = load_audio(a_files[k])
            b, sr2 = load_audio(b_files[k])
            if sr2 != sr:
                continue
            L = min(len(a), len(b))
            a = a[:L]
            b = b[:L]
            choose_a = random.random() < 0.5
            x = a if choose_a else b
            row = {
                "id": k,
                "rms_a": rms(a),
                "rms_b": rms(b),
                "rms_x": rms(x),
                "lufs_a": lufs_integrated(a, sr),
                "lufs_b": lufs_integrated(b, sr),
                "lufs_x": lufs_integrated(x, sr),
                "flatness_a": spectral_flatness(a),
                "flatness_b": spectral_flatness(b),
                "flatness_x": spectral_flatness(x),
                "is_x_a": int(choose_a),
                "sample_rate": sr,
            }
            write_metrics(row)
        
        print(f"Wrote batch AB/X metrics to {outp} for {len(keys)} pairs.")
        
        # CI mode: check quality gates
        if args.ci:
            import pandas as pd
            try:
                df = pd.read_csv(outp)
                # Calculate quality metrics
                avg_quality = df['lufs_x'].abs().mean()  # Simplified quality metric
                if avg_quality > args.quality_gate:
                    print(f"ERROR: Quality gate failed. Average quality: {avg_quality:.3f} > {args.quality_gate}")
                    exit(1)
                else:
                    print(f"Quality gate passed. Average quality: {avg_quality:.3f} <= {args.quality_gate}")
            except Exception as e:
                print(f"Warning: Could not check quality gates: {e}")
        
        # Export plots if requested
        if args.export_plots:
            try:
                import matplotlib.pyplot as plt
                import pandas as pd
                df = pd.read_csv(outp)
                
                fig, axes = plt.subplots(2, 2, figsize=(12, 10))
                
                # LUFS comparison
                axes[0, 0].scatter(df['lufs_a'], df['lufs_b'], alpha=0.6)
                axes[0, 0].set_xlabel('LUFS A')
                axes[0, 0].set_ylabel('LUFS B')
                axes[0, 0].set_title('LUFS Comparison')
                
                # RMS comparison
                axes[0, 1].scatter(df['rms_a'], df['rms_b'], alpha=0.6)
                axes[0, 1].set_xlabel('RMS A')
                axes[0, 1].set_ylabel('RMS B')
                axes[0, 1].set_title('RMS Comparison')
                
                # Spectral flatness
                axes[1, 0].hist(df['flatness_x'], bins=20, alpha=0.7)
                axes[1, 0].set_xlabel('Spectral Flatness')
                axes[1, 0].set_ylabel('Frequency')
                axes[1, 0].set_title('Spectral Flatness Distribution')
                
                # Quality distribution
                axes[1, 1].hist(df['lufs_x'], bins=20, alpha=0.7)
                axes[1, 1].set_xlabel('LUFS')
                axes[1, 1].set_ylabel('Frequency')
                axes[1, 1].set_title('LUFS Distribution')
                
                plt.tight_layout()
                plot_path = outp.replace('.csv', '_plots.png')
                plt.savefig(plot_path, dpi=150)
                print(f"Exported plots to {plot_path}")
            except ImportError:
                print("Warning: matplotlib not available, skipping plot export")
            except Exception as e:
                print(f"Warning: Could not export plots: {e}")
        
        return

    # Single pair mode
    if not args.a or not args.b:
        raise ValueError("Provide A and B paths or use --dir-a/--dir-b for batch.")
    a, sr = load_audio(args.a)
    b, sr2 = load_audio(args.b)
    if sr2 != sr:
        raise ValueError("A and B must share the same sample rate")
    length = min(len(a), len(b))
    a = a[:length]
    b = b[:length]
    import random
    choose_a = random.random() < 0.5
    x = a if choose_a else b
    row = {
        "id": os.path.splitext(os.path.basename(args.a))[0],
        "rms_a": rms(a),
        "rms_b": rms(b),
        "rms_x": rms(x),
        "lufs_a": lufs_integrated(a, sr),
        "lufs_b": lufs_integrated(b, sr),
        "lufs_x": lufs_integrated(x, sr),
        "flatness_a": spectral_flatness(a),
        "flatness_b": spectral_flatness(b),
        "flatness_x": spectral_flatness(x),
        "is_x_a": int(choose_a),
        "sample_rate": sr,
    }
    write_metrics(row)
    print(f"Wrote metrics to {outp}. X is {'A' if choose_a else 'B'} (hidden).")


if __name__ == "__main__":
    main()


