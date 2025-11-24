"""
Device Profile Loader
Loads device-specific mastering profiles
"""

import json
import os
from typing import Dict, Any, Optional

BASE_DIR = os.path.dirname(__file__)
PROFILES_FILE = os.path.join(BASE_DIR, "device_profiles.json")

_profiles_cache = None

def load_profiles() -> Dict[str, Any]:
    """Load device profiles from JSON file"""
    global _profiles_cache
    if _profiles_cache is None:
        with open(PROFILES_FILE, 'r') as f:
            _profiles_cache = json.load(f)
    return _profiles_cache

def get_device_profile(name: str) -> Dict[str, Any]:
    """Get device profile by name"""
    profiles = load_profiles()
    profile = profiles["profiles"].get(name)
    if profile is None:
        # Return default
        default_name = profiles.get("default", "spotify")
        profile = profiles["profiles"].get(default_name, {})
    return profile

def list_profiles() -> list:
    """List all available device profiles"""
    profiles = load_profiles()
    return list(profiles["profiles"].keys())

