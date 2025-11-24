# Getting Started Tutorial

## Quick Start Guide

### Step 1: Installation

```bash
# Clone repository
git clone https://github.com/yourusername/auroramaximus.git
cd auroramaximus

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Basic Usage

```python
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator
import soundfile as sf

# Initialize
orchestrator = MaximumQualityOrchestrator(sr=44100)

# Load audio
audio, sr = sf.read("input.wav")

# Process with maximum quality
processed, report = orchestrator.process_complete_pipeline(
    audio,
    mode="maximum",
)

# Save result
sf.write("output.wav", processed, sr)

# Check quality
print(f"Quality Score: {report['final_metrics']['overall_quality_score']:.3f}")
```

### Step 3: Different Modes

```python
# Fast mode - Quick processing
processed, _ = orchestrator.process_complete_pipeline(audio, mode="fast")

# Balanced mode - Good quality and speed
processed, _ = orchestrator.process_complete_pipeline(audio, mode="balanced")

# Maximum mode - Best quality
processed, _ = orchestrator.process_complete_pipeline(audio, mode="maximum")
```

### Step 4: Batch Processing

```python
from modules.processing.batch_processor import AdvancedBatchProcessor

processor = AdvancedBatchProcessor(sr=44100)

results = processor.process_batch(
    input_files=["file1.wav", "file2.wav", "file3.wav"],
    output_dir="./output",
    mode="maximum",
)

print(f"Processed: {results['processed']}/{results['total_files']}")
```

---

## Next Steps

- See [Advanced Usage](advanced_usage.md) for more features
- See [Integration Guides](integration_guides.md) for DAW integration
- See [API Documentation](../API_COMPLETE.md) for API usage








