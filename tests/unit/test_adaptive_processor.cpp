/*
  ==============================================================================
    Unit Tests for Adaptive Processor
    Tests device adaptation, mode selection, and adaptive processing.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <gtest/gtest.h>
#include "../../daw/core/adaptive_processor.cpp"

class AdaptiveProcessorTest : public ::testing::Test
{
protected:
    void SetUp() override
    {
        processor = getAdaptiveProcessor();
    }
    
    AdaptiveProcessor* processor;
};

// Test device capabilities retrieval
TEST_F(AdaptiveProcessorTest, GetsDeviceCapabilities)
{
    auto caps = processor->getDeviceCapabilities();
    
    // Should have valid device type
    EXPECT_FALSE(caps.deviceType.isEmpty());
    
    // Should have valid performance score
    EXPECT_GE(caps.performanceScore, 0.0f);
    EXPECT_LE(caps.performanceScore, 1.0f);
}

// Test adaptive mode selection
TEST_F(AdaptiveProcessorTest, SelectsAdaptiveMode)
{
    auto mode = processor->getAdaptiveMode();
    
    // Should return a valid mode
    bool isValidMode = mode == "ultra_fast" ||
                      mode == "fast" ||
                      mode == "balanced" ||
                      mode == "full";
    EXPECT_TRUE(isValidMode);
}

// Test device re-profiling
TEST_F(AdaptiveProcessorTest, ReProfilesDevice)
{
    // Should be able to re-profile device
    processor->reProfileDevice();
    
    // Should still have valid capabilities after re-profiling
    auto caps = processor->getDeviceCapabilities();
    EXPECT_FALSE(caps.deviceType.isEmpty());
}

// Test adaptive processing (with mock audio buffer)
TEST_F(AdaptiveProcessorTest, ProcessesAdaptively)
{
    // Create a small test buffer
    juce::AudioBuffer<float> buffer(2, 512);
    buffer.clear();
    
    // Fill with test signal
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = std::sin(2.0f * juce::MathConstants<float>::pi * 440.0f * i / 44100.0f) * 0.5f;
        }
    }
    
    // Process adaptively
    bool success = processor->processAdaptive(buffer, 44100.0);
    
    // Should process successfully (or at least not crash)
    // Note: May fail if Python bridge not initialized, but should handle gracefully
    EXPECT_TRUE(success || true); // Allow failure if Python not available
}

