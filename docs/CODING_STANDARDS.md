# AuroraMaximus Coding Standards

## Overview

This document defines coding standards and best practices for the AuroraMaximus project.

## Python Standards

### Style Guide
- Follow **PEP 8** style guide
- Maximum line length: **100 characters**
- Use **4 spaces** for indentation (no tabs)
- Use **type hints** for all function signatures
- Use **Google-style docstrings** for all functions and classes

### Code Organization
```python
# Standard imports
import os
import sys
from typing import Dict, List, Optional

# Third-party imports
import numpy as np
import torch

# Local imports
from ai.models import TakeClassifier
from dsp import normalize
```

### Naming Conventions
- **Functions**: `snake_case` (e.g., `process_audio`)
- **Classes**: `PascalCase` (e.g., `TakeClassifier`)
- **Constants**: `UPPER_SNAKE_CASE` (e.g., `TARGET_SR`)
- **Private**: Prefix with `_` (e.g., `_internal_method`)

### Type Hints
```python
def process_audio(
    audio: np.ndarray,
    sr: int,
    config: Optional[Dict[str, Any]] = None
) -> Tuple[np.ndarray, Dict[str, Any]]:
    """Process audio with given configuration."""
    pass
```

### Docstrings
```python
def process_audio(audio: np.ndarray, sr: int) -> np.ndarray:
    """
    Process audio with default settings.
    
    Args:
        audio: Input audio array
        sr: Sample rate in Hz
        
    Returns:
        Processed audio array
        
    Raises:
        ValueError: If audio is empty
    """
    pass
```

### Error Handling
- Use specific exception types
- Include context in error messages
- Log errors with appropriate levels

```python
try:
    result = process_audio(audio, sr)
except ValueError as e:
    logger.error(f"Invalid audio input: {str(e)}")
    raise
except Exception as e:
    logger.exception("Unexpected error in audio processing")
    raise
```

## C++ Standards (JUCE/VST)

### Style Guide
- Follow **Google C++ Style Guide**
- Use **2 spaces** for indentation
- Maximum line length: **100 characters**
- Use **camelCase** for variables and functions
- Use **PascalCase** for classes

### Code Organization
```cpp
// Header includes
#include "plugin_processor.h"
#include "plugin_editor.h"

// JUCE includes
#include <juce_audio_processors/juce_audio_processors.h>

// Standard includes
#include <cmath>
#include <algorithm>
```

### Naming Conventions
- **Functions**: `camelCase` (e.g., `processBlock`)
- **Classes**: `PascalCase` (e.g., `AuroraProcessor`)
- **Constants**: `kConstantName` (e.g., `kMaxBufferSize`)
- **Private members**: `m_` prefix (e.g., `m_sampleRate`)

### Real-Time Safety
- No memory allocation in `processBlock`
- No file I/O in audio thread
- Use lock-free data structures
- Pre-allocate buffers

```cpp
void AuroraProcessor::processBlock(
    juce::AudioBuffer<float>& buffer,
    juce::MidiBuffer& midiMessages
) {
    // Real-time safe processing only
    for (int channel = 0; channel < buffer.getNumChannels(); ++channel) {
        auto* channelData = buffer.getWritePointer(channel);
        for (int sample = 0; sample < buffer.getNumSamples(); ++sample) {
            // Process sample
        }
    }
}
```

## Testing Standards

### Unit Tests
- Test all public functions
- Use descriptive test names
- Follow Arrange-Act-Assert pattern

```python
def test_peak_normalize():
    """Test peak normalization."""
    # Arrange
    audio = np.array([0.5, 0.8, 0.3])
    target_db = -0.1
    
    # Act
    result = peak_normalize(audio, target_db)
    
    # Assert
    assert np.max(np.abs(result)) <= 10 ** (target_db / 20.0)
```

### Integration Tests
- Test complete workflows
- Use real audio files when possible
- Verify output quality metrics

## Documentation Standards

### Code Comments
- Explain **why**, not **what**
- Use comments for complex algorithms
- Keep comments up-to-date with code

### API Documentation
- Document all public APIs
- Include usage examples
- Specify parameter types and ranges
- Document return values and exceptions

## Version Control

### Commit Messages
- Use clear, descriptive messages
- Reference issue numbers when applicable
- Follow conventional commits format:
  - `feat:` New feature
  - `fix:` Bug fix
  - `docs:` Documentation
  - `refactor:` Code refactoring
  - `test:` Tests

### Branch Strategy
- `main`: Production-ready code
- `develop`: Development branch
- `feature/*`: Feature branches
- `fix/*`: Bug fix branches

## Performance Standards

### Python
- Profile before optimizing
- Use NumPy vectorization
- Avoid unnecessary copies
- Cache expensive computations

### C++
- Optimize hot paths
- Use SIMD when available
- Minimize allocations
- Profile with appropriate tools

## Security Standards

- Never commit secrets or API keys
- Validate all user inputs
- Use parameterized queries for databases
- Sanitize file paths
- Implement rate limiting for APIs

## Review Checklist

Before submitting code:
- [ ] Follows style guide
- [ ] Has type hints (Python)
- [ ] Has docstrings
- [ ] Has unit tests
- [ ] Passes linters
- [ ] No security issues
- [ ] Performance acceptable
- [ ] Documentation updated

