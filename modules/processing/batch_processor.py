"""
Advanced Batch Processing
Process multiple audio files efficiently with maximum quality.
Parallel processing, progress tracking, and comprehensive reporting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Callable, Tuple
import numpy as np
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
import soundfile as sf
from tqdm import tqdm

from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator
from modules.monitoring.advanced_metrics import AdvancedMetricsCollector


class AdvancedBatchProcessor:
    """
    Advanced batch processing with parallel execution and progress tracking.
    """
    
    def __init__(
        self,
        sr: int = 44100,
        max_workers: Optional[int] = None,
        use_multiprocessing: bool = True,
    ):
        self.sr = sr
        self.max_workers = max_workers
        self.use_multiprocessing = use_multiprocessing
        
        # Initialize orchestrator
        self.orchestrator = MaximumQualityOrchestrator(sr=sr)
        
        # Metrics collector
        self.metrics = AdvancedMetricsCollector()
    
    def process_batch(
        self,
        input_files: List[str],
        output_dir: str,
        mode: str = "maximum",
        progress_callback: Optional[Callable] = None,
    ) -> Dict:
        """
        Process batch of audio files.
        
        Args:
            input_files: List of input file paths
            output_dir: Output directory
            mode: Processing mode
            progress_callback: Optional callback for progress updates
            
        Returns:
            Batch processing report
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        results = []
        errors = []
        
        # Process files
        if self.use_multiprocessing and len(input_files) > 1:
            results, errors = self._process_parallel(input_files, output_path, mode, progress_callback)
        else:
            results, errors = self._process_sequential(input_files, output_path, mode, progress_callback)
        
        # Generate report
        report = {
            "total_files": len(input_files),
            "processed": len(results),
            "failed": len(errors),
            "success_rate": len(results) / len(input_files) if input_files else 0.0,
            "results": results,
            "errors": errors,
            "metrics": self.metrics.get_comprehensive_report(),
        }
        
        return report
    
    def _process_parallel(
        self,
        input_files: List[str],
        output_path: Path,
        mode: str,
        progress_callback: Optional[Callable],
    ) -> Tuple[List[Dict], List[Dict]]:
        """Process files in parallel."""
        results = []
        errors = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all tasks
            futures = {
                executor.submit(self._process_single, file_path, output_path, mode): file_path
                for file_path in input_files
            }
            
            # Process with progress bar
            with tqdm(total=len(input_files), desc="Processing batch") as pbar:
                for future in as_completed(futures):
                    file_path = futures[future]
                    try:
                        result = future.result()
                        results.append(result)
                        
                        # Record metrics
                        if "processing_time" in result:
                            self.metrics.record_processing(
                                result.get("audio_length", 0),
                                result["processing_time"],
                                mode,
                                result.get("quality_metrics", {}),
                                result.get("enhancement_report", {}),
                            )
                    except Exception as e:
                        error = {
                            "file": str(file_path),
                            "error": str(e),
                        }
                        errors.append(error)
                        self.metrics.record_error("processing_error", str(e), {"file": str(file_path)})
                    
                    pbar.update(1)
                    if progress_callback:
                        progress_callback(len(results), len(input_files))
        
        return results, errors
    
    def _process_sequential(
        self,
        input_files: List[str],
        output_path: Path,
        mode: str,
        progress_callback: Optional[Callable],
    ) -> Tuple[List[Dict], List[Dict]]:
        """Process files sequentially."""
        results = []
        errors = []
        
        for file_path in tqdm(input_files, desc="Processing batch"):
            try:
                result = self._process_single(file_path, output_path, mode)
                results.append(result)
                
                # Record metrics
                if "processing_time" in result:
                    self.metrics.record_processing(
                        result.get("audio_length", 0),
                        result["processing_time"],
                        mode,
                        result.get("quality_metrics", {}),
                        result.get("enhancement_report", {}),
                    )
            except Exception as e:
                error = {
                    "file": str(file_path),
                    "error": str(e),
                }
                errors.append(error)
                self.metrics.record_error("processing_error", str(e), {"file": str(file_path)})
            
            if progress_callback:
                progress_callback(len(results), len(input_files))
        
        return results, errors
    
    def _process_single(
        self,
        input_file: str,
        output_path: Path,
        mode: str,
    ) -> Dict:
        """Process single audio file."""
        import time
        
        start_time = time.time()
        
        # Load audio
        audio, sr = sf.read(input_file, dtype='float32')
        audio_length = len(audio) / sr
        
        # Process
        processed, report = self.orchestrator.process_complete_pipeline(
            audio,
            mode=mode,
        )
        
        # Save output
        output_file = output_path / Path(input_file).name
        sf.write(output_file, processed, sr)
        
        processing_time = time.time() - start_time
        
        return {
            "input_file": input_file,
            "output_file": str(output_file),
            "audio_length": audio_length,
            "processing_time": processing_time,
            "processing_speed": audio_length / processing_time if processing_time > 0 else 0,
            "quality_metrics": report.get("final_metrics", {}),
            "enhancement_report": report.get("maximum_enhancements", {}),
        }
    
    def get_batch_statistics(self) -> Dict:
        """Get batch processing statistics."""
        return self.metrics.get_comprehensive_report()








