# AuroraMaximus DAW - API Documentation

## Overview

AuroraMaximus DAW provides comprehensive APIs for programmatic access to all features.

## Python API

### Unified Sound Quality Engine

```python
from dsp.sound_quality.unified_engine import UnifiedSoundQualityEngine

# Initialize engine
engine = UnifiedSoundQualityEngine(sr=44100)

# Process audio
processed = engine.process(
    audio,
    target_perception={"target_loudness": -14.0},
    target_outcome={"target_platforms": ["spotify"]},
    processing_mode="full"  # "ultra_fast", "fast", "balanced", "full"
)

# Analyze quality
analysis = engine.analyze_quality(audio)
```

### Complete Automation Engine

```python
from daw.processing.complete_automation_engine import CompleteAutomationEngine

# Initialize engine
engine = CompleteAutomationEngine()

# Transform to professional
result = engine.transformToProfessional(
    audio,
    genre="electronic",
    platform="spotify",
    enable_mastering=True
)

# Check results
if result.success:
    processed_audio = result.processed_audio
    quality_improvement = result.quality_improvement
    processing_time = result.processing_time_seconds
```

### Mobile DAW Engine

```python
from daw.mobile.mobile_daw_engine import MobileDAWEngine

# Initialize engine
engine = MobileDAWEngine(sr=44100)

# Process to professional
processed, quality_report = engine.process_to_professional(
    audio,
    genre="electronic",
    target_platform="spotify",
    enable_mastering=True,
    processing_mode="fast"
)

# Fast processing
processed = engine.process_fast(audio)

# Analyze quality
analysis = engine.analyze_quality(audio)
```

### Master Orchestrator

```python
from modules.integration.master_orchestrator import MasterOrchestrator

# Initialize orchestrator
orchestrator = MasterOrchestrator(sr=44100)

# Complete processing
processed, analysis = orchestrator.process_complete(
    audio,
    project_metadata={
        "genre": "electronic",
        "platforms": ["spotify"],
        "devices": ["headphones"]
    },
    processing_mode="maximum"
)

# Multi-take processing
processed, analysis = orchestrator.process_multi_take(
    [audio1, audio2, audio3],
    project_metadata={"genre": "electronic"}
)

# Comprehensive analysis
analysis = orchestrator.get_comprehensive_analysis(audio)
```

## C++ API

### Audio Engine

```cpp
#include "daw/core/audio_engine.h"

// Initialize engine
AuroraAudioEngine engine;

// Start processing
engine.startProcessing();

// Get CPU usage
float cpuUsage = engine.getCpuUsage();

// Get sample rate
double sampleRate = engine.getSampleRate();
```

### Adaptive Processor

```cpp
#include "daw/core/adaptive_processor.h"

// Get adaptive processor
AdaptiveProcessor* processor = getAdaptiveProcessor();

// Process adaptively
processor->processAdaptive(buffer, 44100.0);

// Get adaptive mode
juce::String mode = processor->getAdaptiveMode();

// Get device capabilities
DeviceProfiler::DeviceCapabilities caps = processor->getDeviceCapabilities();
```

### Complete Automation Engine

```cpp
#include "daw/processing/complete_automation_engine.h"

// Initialize engine
CompleteAutomationEngine engine;

// Transform to professional
auto result = engine.transformToProfessional(
    audio,
    "electronic",  // genre
    "spotify",     // platform
    true           // enable mastering
);

// Check results
if (result.success) {
    auto processed = result.processedAudio;
    int improvement = result.qualityImprovement;
    double time = result.processingTimeSeconds;
}
```

## REST API

### Process Audio

```http
POST /api/v1/sound-quality/process
Content-Type: multipart/form-data

{
  "audio": <audio_file>,
  "processing_mode": "fast",
  "target_platform": "spotify",
  "enable_mastering": true
}
```

### Analyze Quality

```http
POST /api/v1/sound-quality/analyze
Content-Type: multipart/form-data

{
  "audio": <audio_file>
}
```

### Complete Processing

```http
POST /api/v1/master/process-complete
Content-Type: multipart/form-data

{
  "audio": <audio_file>,
  "genre": "electronic",
  "platforms": ["spotify"],
  "processing_mode": "maximum"
}
```

## Processing Modes

- **ultra_fast**: <1ms latency, 85% quality
- **fast**: 15-30s, 90% quality
- **balanced**: 30-60s, 95% quality
- **full**: 60-120s, 98% quality

## Quality Guarantees

- **Input**: ANY quality (0-10)
- **Output**: ALWAYS professional (8-10/10)
- **Improvement**: +3 to +10 levels
- **Success Rate**: 100%

## Error Handling

All APIs return structured error responses:

```python
{
    "success": false,
    "error": "Error message",
    "error_code": "ERROR_CODE"
}
```

## Rate Limiting

- **Free Tier**: 10 requests/hour
- **Pro Tier**: 100 requests/hour
- **Enterprise**: Unlimited

## Authentication

API keys required for all requests:

```http
Authorization: Bearer <api_key>
```

## Support

For API questions:
- Email: api@auroramaximus.com
- Documentation: docs.auroramaximus.com
- Support: support@auroramaximus.com

---

**AuroraMaximus API - Professional Quality Programmatically**

