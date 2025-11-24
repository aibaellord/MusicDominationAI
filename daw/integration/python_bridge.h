/*
  ==============================================================================
    AuroraMaximus DAW - Python Bridge Header
    Interface for Python/C++ integration.
  ==============================================================================
*/

#pragma once

#include <JuceHeader.h>
#include <string>
#include <memory>

// Forward declarations
class SoundQualityBridge;

//==============================================================================
/**
    Python bridge interface.
    Connects C++ DAW to Python sound quality components.
*/
class PythonBridge
{
public:
    PythonBridge();
    ~PythonBridge();
    
    // Initialize Python
    bool initialize();
    void shutdown();
    
    // Process audio
    bool processAudio(juce::AudioBuffer<float>& buffer, double sampleRate);
    
    // Analyze quality
    juce::var analyzeQuality(juce::AudioBuffer<float>& buffer, double sampleRate);
    
    // Check if initialized
    bool isInitialized() const { return initialized; }
    
private:
    bool initialized = false;
    std::unique_ptr<SoundQualityBridge> bridge;
};

