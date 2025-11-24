"""
Mobile API Client
Shared API client for mobile apps.
"""

from __future__ import annotations

from typing import Dict, Optional, Callable
import requests
from pathlib import Path
import json


class MobileAPIClient:
    """
    API client for mobile applications.
    """
    
    def __init__(
        self,
        base_url: str = "https://api.auroramaximus.com",
        api_key: Optional[str] = None,
    ):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        
        if api_key:
            self.session.headers.update({"Authorization": f"Bearer {api_key}"})
    
    def process_audio(
        self,
        audio_file: str,
        mode: str = "maximum",
        progress_callback: Optional[Callable] = None,
    ) -> Dict:
        """
        Process audio via API.
        
        Args:
            audio_file: Path to audio file
            mode: Processing mode
            progress_callback: Optional progress callback
            
        Returns:
            Processing result
        """
        url = f"{self.base_url}/maximum-quality/process-complete"
        
        with open(audio_file, 'rb') as f:
            files = {'audio_file': f}
            data = {'mode': mode}
            
            response = self.session.post(url, files=files, data=data)
            response.raise_for_status()
            
            return response.json()
    
    def get_capabilities(self) -> Dict:
        """Get API capabilities."""
        url = f"{self.base_url}/maximum-quality/capabilities"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()
    
    def analyze_quality(
        self,
        audio_file: str,
    ) -> Dict:
        """Analyze audio quality."""
        url = f"{self.base_url}/maximum-quality/analyze"
        
        with open(audio_file, 'rb') as f:
            files = {'audio_file': f}
            response = self.session.post(url, files=files)
            response.raise_for_status()
            return response.json()








