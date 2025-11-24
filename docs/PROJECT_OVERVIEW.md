# AuroraMaximus - Complete Project Overview

## Executive Summary

AuroraMaximus is a revolutionary AI-powered music production system that combines real-time DSP processing, advanced machine learning models, psychoacoustic optimization, and sacred geometry principles to create professional-quality music from any input, including poorly recorded takes.

## Architecture Overview

### Hybrid Architecture

The system uses a **hybrid architecture** that combines:

1. **Real-Time Processing (C++/JUCE)**: VST/AU plugin for low-latency audio processing within DAWs
2. **AI Backend (Python)**: FastAPI server with Celery workers for heavy AI/ML processing
3. **Cloud Infrastructure**: Docker-based services (Redis, Postgres, MinIO) for scalability
4. **Local Processing**: On-device feature extraction and lightweight model inference

### Component Layers

#### 1. Input Layer (`ingestion/`)
- **File Upload API**: RESTful endpoint for audio file ingestion
- **Format Support**: WAV, FLAC, MP3
- **Validation**: File type, size, and format validation
- **Queue Management**: Celery-based task queuing

#### 2. Analytical Layer (`ai/`)
- **Feature Extraction**: Comprehensive audio feature extraction (MFCC, mel spectrogram, pitch, tempo, etc.)
- **Take Classifier**: CNN-based model for quality assessment and SNR prediction
- **Emotion Model**: CNN + Transformer for emotion vector prediction (valence, arousal, tension, clarity)
- **Feature Storage**: HDF5-based feature caching

#### 3. DSP Layer (`dsp/`)
- **Normalization**: Peak, RMS, and LUFS-based loudness normalization
- **Compression**: Single-band and multi-band compression with configurable parameters
- **EQ**: Frequency response shaping (to be expanded)
- **Psychoacoustics**: HRTF spatialization, masking models (to be expanded)

#### 4. Optimization Layer (`ai/recursive_optimizer.py`)
- **Bayesian Optimization**: Gaussian Process-based surrogate models
- **Acquisition Functions**: Upper Confidence Bound (UCB) for exploration
- **Parallel Evaluation**: Multi-threaded candidate evaluation
- **Iterative Refinement**: 50-1000+ iteration loops for fine-tuning

#### 5. Mastering Layer (`modules/mastersmith/`)
- **Device-Specific Mastering**: Profiles for Spotify, YouTube, Apple Music, iPhone, etc.
- **LUFS Targeting**: Automatic loudness normalization
- **Format Conversion**: WAV, FLAC, MP3 export
- **Psychoacoustic Enhancement**: Device-aware processing

#### 6. Output Layer
- **Format Conversion**: Multiple output formats
- **Metadata Embedding**: Processing metadata in output files
- **Quality Reports**: Detailed processing reports

## Technical Implementation Details

### AI Models

#### TakeClassifier (`ai/models/take_classifier.py`)
- **Architecture**: CNN with 3 convolutional blocks + fully connected layers
- **Input**: Mel spectrogram (128 x T)
- **Output**: Quality score [0, 1] and SNR estimate
- **Training**: PyTorch-based (checkpoint loading supported)

#### EmotionModel (`ai/models/emotion_model.py`)
- **Architecture**: Bidirectional GRU + Multi-head Attention + FC layers
- **Input**: MFCC features (13 x T)
- **Output**: Emotion vector [valence, arousal, tension, clarity] each in [0, 1]
- **Training**: PyTorch-based (checkpoint loading supported)

### Optimization Algorithm

#### Recursive Optimizer (`ai/recursive_optimizer.py`)
- **Method**: Bayesian Optimization with Gaussian Process surrogate
- **Acquisition**: Upper Confidence Bound (UCB) with β=2.0
- **Parallelism**: Configurable parallel workers (default: 8)
- **Iterations**: 50-1000+ iterations (default: 250)
- **Parameter Space**: 6-dimensional (mix_gain, comp_ratio, comp_threshold, fractal_eq_scale, reverb_wet, delay_feedback)

### DSP Algorithms

#### Normalization (`dsp/normalization.py`)
- **Peak Normalization**: Target dB level (default: -0.1 dB)
- **RMS Normalization**: Target RMS level (default: 0.1)
- **LUFS Normalization**: Target LUFS level (default: -14.0 LUFS)
- **Adaptive Method**: Automatically chooses best method based on audio characteristics

#### Compression (`dsp/compression.py`)
- **Single-Band Compressor**: Configurable threshold, ratio, attack, release, knee
- **Multi-Band Compressor**: Frequency-dependent compression with crossover filters
- **Envelope Follower**: Exponential attack/release with configurable time constants

### Database Schema

#### Tables
- **takes**: Audio file metadata, quality scores, emotion vectors
- **projects**: Project organization and target emotions
- **project_takes**: Many-to-many relationship between projects and takes
- **processing_jobs**: Job tracking and results
- **model_versions**: AI model versioning and metrics

### API Endpoints

#### Core Endpoints
- `POST /ingest`: Upload and ingest audio file
- `GET /takes/{take_id}`: Get take information
- `POST /optimize`: Start optimization job
- `POST /master`: Start mastering job
- `GET /health`: Health check

## Configuration System

### Project Rules (`configs/project_rules.json`)
- Coding standards
- Audio settings (sample rate, bit depth, target LUFS)
- AI settings (iterations, workers, GPU)
- Optimization parameters
- Processing limits

### User Rules (`configs/user_rules.json`)
- User preferences (device profile, output format)
- AI behavior (aggressiveness, creativity)
- Processing preferences (time limits, notifications)
- Output preferences (metadata, reports)

### Device Profiles (`configs/device_profiles.json`)
- **Spotify**: -14.0 LUFS, 2.5:1 compression
- **YouTube**: -14.0 LUFS, 2.8:1 compression
- **Apple Music**: -16.0 LUFS, 2.2:1 compression
- **iPhone**: -14.0 LUFS, 3.0:1 compression
- **Car Stereo**: -12.0 LUFS, 2.5:1 compression
- **Club System**: -6.0 LUFS, 3.5:1 compression
- **Vinyl**: -12.0 LUFS, 2.0:1 compression
- **CD**: -14.0 LUFS, 2.5:1 compression

### Presets Bank (`configs/presets_bank.json`)
- **Vocal Presets**: Clean, Aggressive
- **Instrumental Presets**: Ambient, Energetic
- **Full Mix Presets**: Balanced, Radio-Ready
- **Acoustic Presets**: Intimate
- **Electronic Presets**: Punchy

## Deployment

### Docker Infrastructure

#### Services
- **Redis**: Task queue and caching
- **Postgres**: Metadata storage
- **MinIO**: S3-compatible object storage
- **FastAPI**: REST API server
- **Celery Worker**: Background task processing
- **Celery Worker (GPU)**: GPU-accelerated processing (optional)
- **Flower**: Celery monitoring

#### Docker Compose
```bash
cd docker
docker-compose up -d
```

### Development Setup

#### Prerequisites
- Python 3.10+
- Docker & Docker Compose
- JUCE framework (for VST development)
- CUDA-capable GPU (optional)

#### Installation
```bash
# Install Python dependencies
pip install -r requirements.txt

# Start infrastructure
cd docker && docker-compose up -d

# Run demo
python scripts/demo_run.py path/to/audio.wav
```

## Use Cases

### 1. Multi-Take Vocal Recording
- Record multiple takes of a vocal performance
- System automatically selects best segments from each take
- Emotion-weighted fusion creates optimal composite
- Output: Professional-quality vocal track

### 2. Poor Quality Audio Enhancement
- Upload low-quality recording (phone, old tape, etc.)
- AI analyzes and enhances quality
- Psychoacoustic optimization improves perceived quality
- Output: Enhanced audio ready for production

### 3. Automated Mixing
- Upload individual tracks (vocals, instruments, drums)
- System automatically balances levels, EQ, compression
- Emotion-aware processing matches target mood
- Output: Professional mix

### 4. Device-Specific Mastering
- Upload final mix
- Select target platform (Spotify, YouTube, etc.)
- System applies device-specific mastering
- Output: Platform-optimized master

### 5. Real-Time Processing (VST Plugin)
- Load plugin in DAW
- Process audio in real-time with basic DSP
- Trigger AI processing for offline enhancement
- Output: Enhanced audio with AI suggestions

## Workflow Examples

### Basic Workflow
1. **Upload**: User uploads audio file via API or VST plugin
2. **Ingestion**: File is validated and queued for processing
3. **Feature Extraction**: AI extracts features (quality, emotion, etc.)
4. **Optimization**: System finds optimal processing parameters
5. **Mastering**: Audio is mastered with device-specific settings
6. **Delivery**: Processed audio is returned to user

### Advanced Workflow (Multi-Take)
1. **Multiple Uploads**: User uploads multiple takes
2. **Analysis**: Each take is analyzed for quality and emotion
3. **Fusion**: System creates optimal composite using emotion-weighted fusion
4. **Optimization**: Parameters optimized for target emotion
5. **Mastering**: Final mastering with device profile
6. **Delivery**: Professional-quality output

## Performance Characteristics

### Processing Times (Estimated)
- **Feature Extraction**: 1-5 seconds per minute of audio
- **Optimization (250 iterations)**: 2-5 minutes
- **Mastering**: 5-15 seconds per minute of audio
- **Total Pipeline**: 3-10 minutes for typical song

### Scalability
- **Horizontal Scaling**: Multiple Celery workers
- **GPU Acceleration**: Optional GPU workers for model inference
- **Caching**: Feature caching reduces redundant computation
- **Async Processing**: Non-blocking API with background jobs

## Future Enhancements

### Planned Features
1. **Advanced Psychoacoustics**: Full HRTF spatialization, masking models
2. **Sacred Geometry Integration**: Golden Ratio timing, fractal patterns
3. **Neural Instrument Emulation**: AI-modeled physical instruments
4. **Source Separation**: ConvTasNet for stem separation
5. **Motif Engine**: LSTM/Transformer for motif generation
6. **Engagement Predictor**: Listener engagement prediction
7. **Multi-Take Fusion**: Dynamic Time Warping, phase alignment
8. **Real-Time AI**: Quantized models for real-time processing in VST

## Technical Specifications

### Audio Processing
- **Sample Rate**: 48 kHz (configurable)
- **Bit Depth**: 24-bit (configurable)
- **Channels**: Mono, Stereo (configurable)
- **Formats**: WAV, FLAC, MP3

### AI Models
- **Framework**: PyTorch
- **Inference**: CPU (default), GPU (optional)
- **Quantization**: INT8 quantization for real-time (planned)

### Optimization
- **Method**: Bayesian Optimization (Gaussian Process)
- **Iterations**: 50-1000 (configurable)
- **Parallelism**: 1-32 workers (configurable)
- **Convergence**: Automatic or manual stop

## Security & Privacy

### Data Protection
- Audio files encrypted at rest
- Secure API authentication (planned)
- User data privacy compliance (GDPR, CCPA)

### Ethical AI
- Explainable AI decisions
- Artifact detection
- Consent management
- IP protection

## Documentation

### Available Documentation
- **API Specification**: `docs/API_endpoints.yaml`
- **Coding Standards**: `docs/CODING_STANDARDS.md`
- **Security Policy**: `docs/SECURITY_POLICY.md`
- **Model Cards**: `docs/MODEL_CARDS/` (to be created)
- **QA Validation Plan**: `docs/QA_validation_plan.md` (to be created)

## Support & Contact

- **Documentation**: See `docs/` directory
- **Issues**: Report via GitHub issues (when public)
- **Security**: security@auroramaximus.com

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Status**: Active Development

