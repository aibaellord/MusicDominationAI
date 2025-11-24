# Advanced Usage Tutorial

## Advanced Features

### Emotion-Guided Processing

```python
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator

orchestrator = MaximumQualityOrchestrator(sr=44100)

# Process with emotion target
processed, report = orchestrator.process_complete_pipeline(
    audio,
    mode="maximum",
    emotion_target={
        "valence": 0.8,  # Positive emotion
        "arousal": 0.7,  # High energy
    },
)
```

### Stem-Based Processing

```python
from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine

engine = MaximumEnhancementEngine(sr=44100)

# Process with stems
stems = {
    "vocals": vocals_audio,
    "drums": drums_audio,
    "bass": bass_audio,
}

processed, report = engine.process_maximum_quality(
    audio,
    mode="maximum",
    stems=stems,
)
```

### Custom Configuration

```python
from modules.configuration.advanced_config import MaximumQualityConfig, ConfigurationManager

# Create custom configuration
config = MaximumQualityConfig()
config.phase3_golden_ratio.enabled = False  # Disable Golden Ratio
config.default_mode = "balanced"

# Use configuration
engine = MaximumEnhancementEngine(
    sr=44100,
    enable_all_enhancements=False,
    enhancement_config=config.to_dict(),
)
```

### Performance Optimization

```python
from modules.performance.maximum_optimizer import MaximumPerformanceOptimizer

optimizer = MaximumPerformanceOptimizer(
    sr=44100,
    enable_gpu=True,
    enable_caching=True,
)

processed, report = optimizer.process_optimized(audio, mode="maximum")
```

---

## Best Practices

1. **Use appropriate mode**: Fast for previews, Maximum for final masters
2. **Enable caching**: For repeated processing of same audio
3. **Use GPU**: When available for 10-100x speedup
4. **Batch processing**: For multiple files
5. **Monitor quality**: Check quality metrics after processing

---

*Advanced usage patterns and best practices.*








