# AuroraMaximus DAW - Developer Guide

## Overview

This guide provides information for developers working with or extending AuroraMaximus DAW.

## Architecture

### Core Components

1. **Audio Engine** (`daw/core/audio_engine.cpp`)
   - Real-time audio processing
   - Lock-free audio thread
   - Multi-threaded processing

2. **Sound Quality Bridge** (`daw/core/sound_quality_bridge.cpp`)
   - Python/C++ integration
   - All 9 sound quality components
   - Real-time processing

3. **Adaptive Processor** (`daw/core/adaptive_processor.cpp`)
   - Device adaptation
   - Performance monitoring
   - Automatic optimization

4. **Complete Automation Engine** (`daw/processing/complete_automation_engine.cpp`)
   - Full automation pipeline
   - Quality validation
   - Professional guarantee

### Sound Quality Components

All 9 components are in `dsp/sound_quality/`:
1. Perceptual Audio Synthesis
2. Neural Audio Physics
3. Temporal Coherence Mastery
4. Spectral Morphing Intelligence
5. Dynamic Range Intelligence
6. Phase Coherence Mastery
7. Harmonic Intelligence
8. Transient Preservation & Enhancement
9. Spatial Coherence & Imaging Mastery

## Building

### Desktop (macOS)

```bash
cd build
cmake ..
make -j8
```

### Desktop (Windows)

```bash
cd build
cmake .. -G "Visual Studio 16 2019"
cmake --build . --config Release
```

### Desktop (Linux)

```bash
cd build
cmake ..
make -j8
```

### Mobile (iOS)

```bash
cd ios
xcodebuild -workspace AuroraMaximus.xcworkspace -scheme AuroraMaximus -configuration Release
```

### Mobile (Android)

```bash
cd android
./gradlew assembleRelease
```

## Testing

### Unit Tests

```bash
# Python tests
pytest tests/unit/ -v

# C++ tests (if using Google Test)
cd build
ctest -V
```

### Integration Tests

```bash
pytest tests/integration/ -v
```

### Performance Tests

```bash
pytest tests/performance/ -v --benchmark-only
```

## Extending the System

### Adding New Sound Quality Component

1. Create component in `dsp/sound_quality/`
2. Implement required methods
3. Add to `UnifiedSoundQualityEngine`
4. Add tests
5. Update documentation

### Adding New Processing Mode

1. Add mode to `IntelligentModeSelector`
2. Configure in `AdaptiveProcessor`
3. Add performance benchmarks
4. Update documentation

### Adding New Device Support

1. Add device detection in `DeviceProfiler`
2. Configure device-specific settings
3. Add device tests
4. Update documentation

## Code Style

### Python

- Follow PEP 8
- Use type hints
- Document all functions
- Maximum line length: 100

### C++

- Follow JUCE coding standards
- Use modern C++ (C++17+)
- Document all classes/functions
- Maximum line length: 100

## Contributing

1. Fork repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit pull request

## License

See LICENSE file for details.

---

**AuroraMaximus Developer Guide**

