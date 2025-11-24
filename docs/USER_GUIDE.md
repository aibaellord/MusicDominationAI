# AuroraMaximus User Guide

## Getting Started

### Installation

#### Option 1: Docker Compose (Recommended for Development)

```bash
cd docker
docker-compose up -d
```

#### Option 2: Kubernetes (Production)

```bash
./scripts/deploy.sh production
```

#### Option 3: Local Development

```bash
pip install -r requirements.txt
python -m uvicorn ingestion.app:app --reload
```

### VST Plugin Installation

1. Build the plugin using JUCE Projucer
2. Install VST3/AU to your DAW's plugin directory
3. Restart your DAW
4. Load "AuroraMaximus" from your plugin list

## Basic Usage

### 1. Upload Audio

```bash
curl -X POST http://localhost:8000/ingest \
  -F "file=@your_audio.wav" \
  -F "project_id=my_project"
```

Response:
```json
{
  "take_id": "uuid",
  "filename": "uuid.wav",
  "status": "queued"
}
```

### 2. Start Optimization

```bash
curl -X POST http://localhost:8000/optimize \
  -H "Content-Type: application/json" \
  -d '{
    "project_id": "my_project",
    "take_ids": ["take1", "take2"],
    "target_emotion": [0.6, 0.7, 0.5, 0.8],
    "max_iterations": 250
  }'
```

### 3. Check Job Status

```bash
curl http://localhost:8000/jobs/{job_id}
```

### 4. Download Result

```bash
curl http://localhost:8000/takes/{take_id}/download?format=wav -o output.wav
```

## Advanced Features

### Neural Style Transfer

Apply characteristics from a reference track:

```python
from ai.models.style_transfer import StyleTransferProcessor

processor = StyleTransferProcessor()
style_features = processor.extract_style_features(reference_audio, sr=44100)
stylized = processor.apply_style(target_audio, style_features, strength=0.5)
```

### Adaptive Learning

Record feedback to improve future processing:

```python
from ai.adaptive_learning import UserPreferenceLearner

learner = UserPreferenceLearner(user_id="user123")
learner.record_feedback(
    job_id="job123",
    rating=0.9,  # 0.0-1.0
    config={"target_lufs": -14.0, "comp_ratio": 2.5}
)
```

### Context-Aware Suggestions

Get AI-powered processing recommendations:

```python
from ai.context_aware import ProcessingRecommender

recommender = ProcessingRecommender()
recommendations = recommender.recommend(audio, sr=44100, target_emotion=[0.6, 0.7, 0.5, 0.8])
print(recommendations["rationale"])
```

### Automated Mixing

Fully automated mixing with stem separation:

```python
from modules.automix.service import AutoMixer

mixer = AutoMixer()
mixed_audio, metadata = mixer.mix(audio, sr=44100, target_lufs=-14.0)
```

### Golden Ratio Processing

Apply sacred geometry to DSP parameters:

```python
from dsp.golden_ratio import integrate_golden_ratio_into_config

config = {"target_lufs": -14.0, "comp_ratio": 2.5}
enhanced_config = integrate_golden_ratio_into_config(config, duration=180.0, sr=44100)
```

## VST Plugin Usage

### Real-Time Processing

1. Load AuroraMaximus on a track
2. Adjust parameters in real-time
3. Use meters to monitor levels
4. Click "Process with AI" for advanced processing

### AB/X Testing

1. Capture snapshot A
2. Adjust parameters
3. Capture snapshot B
4. Click "Randomize X" for blind testing
5. Export results to CSV

### Explain Panel

View AI decision traces:
- See parameter changes
- Understand optimization steps
- Use Undo/Redo to explore alternatives

## Device Profiles

Select appropriate profile for your target platform:

- **Spotify**: -14.0 LUFS, balanced compression
- **YouTube**: -14.0 LUFS, slightly more aggressive
- **Apple Music**: -16.0 LUFS, gentler compression
- **TikTok**: -16.0 LUFS, mobile-optimized
- **Club System**: -6.0 LUFS, high-energy

## Best Practices

1. **Multi-Take Fusion**: Upload multiple takes for best results
2. **Target Emotion**: Specify desired emotional characteristics
3. **Device Profile**: Match your distribution platform
4. **Feedback Loop**: Rate results to improve personalization
5. **Context Awareness**: Let AI suggest optimal settings

## Troubleshooting

### API Not Responding
- Check health endpoint: `curl http://localhost:8000/health`
- Review logs: `docker-compose logs api`

### Processing Slow
- Increase worker count: `CELERY_CONCURRENCY=8`
- Use GPU workers for model inference
- Check queue length in Flower: `http://localhost:5555`

### Plugin Not Loading
- Verify VST3/AU installation path
- Check DAW plugin scanning
- Review JUCE build configuration

## Support

- Documentation: `/docs` endpoint
- API Reference: `docs/API_REFERENCE.md`
- Issues: GitHub Issues
- Community: Discord/Slack (if configured)

