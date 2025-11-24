"""
Load Testing Framework
Comprehensive load testing for maximum quality processing.
"""

import pytest
import numpy as np
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict

from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator


class LoadTester:
    """
    Load testing framework.
    """
    
    def __init__(self):
        self.orchestrator = MaximumQualityOrchestrator(sr=44100)
    
    def generate_test_audio(self, duration: float = 10.0) -> np.ndarray:
        """Generate test audio."""
        sr = 44100
        t = np.linspace(0, duration, int(sr * duration))
        audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)
        return audio
    
    def test_concurrent_requests(
        self,
        num_requests: int = 100,
        concurrent: int = 10,
    ) -> Dict:
        """
        Test concurrent request handling.
        
        Args:
            num_requests: Total number of requests
            concurrent: Number of concurrent requests
            
        Returns:
            Load test results
        """
        audio = self.generate_test_audio(duration=5.0)
        
        results = {
            "total_requests": num_requests,
            "concurrent": concurrent,
            "successful": 0,
            "failed": 0,
            "response_times": [],
            "errors": [],
        }
        
        def process_request(request_id: int):
            """Process single request."""
            start_time = time.time()
            try:
                processed, report = self.orchestrator.process_complete_pipeline(
                    audio,
                    mode="fast",  # Use fast mode for load testing
                )
                response_time = time.time() - start_time
                return {
                    "request_id": request_id,
                    "success": True,
                    "response_time": response_time,
                    "error": None,
                }
            except Exception as e:
                response_time = time.time() - start_time
                return {
                    "request_id": request_id,
                    "success": False,
                    "response_time": response_time,
                    "error": str(e),
                }
        
        # Execute concurrent requests
        with ThreadPoolExecutor(max_workers=concurrent) as executor:
            futures = {
                executor.submit(process_request, i): i
                for i in range(num_requests)
            }
            
            for future in as_completed(futures):
                result = future.result()
                
                if result["success"]:
                    results["successful"] += 1
                    results["response_times"].append(result["response_time"])
                else:
                    results["failed"] += 1
                    results["errors"].append(result["error"])
        
        # Calculate statistics
        if results["response_times"]:
            results["avg_response_time"] = np.mean(results["response_times"])
            results["min_response_time"] = np.min(results["response_times"])
            results["max_response_time"] = np.max(results["response_times"])
            results["p95_response_time"] = np.percentile(results["response_times"], 95)
            results["p99_response_time"] = np.percentile(results["response_times"], 99)
        
        results["success_rate"] = results["successful"] / num_requests
        
        return results


def test_load_handling():
    """Test system load handling."""
    tester = LoadTester()
    results = tester.test_concurrent_requests(num_requests=50, concurrent=10)
    
    assert results["success_rate"] >= 0.95, "Success rate too low"
    assert results["avg_response_time"] < 30.0, "Response time too high"
    print(f"Load test passed: {results['successful']}/{results['total_requests']} successful")

