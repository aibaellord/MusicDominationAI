/*
  ==============================================================================
    Unit Tests for Input Quality Analyzer
    Tests quality detection, recommendations, and analysis.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <gtest/gtest.h>
#include "../../daw/processing/input_quality_analyzer.cpp"

class InputQualityAnalyzerTest : public ::testing::Test
{
protected:
    void SetUp() override
    {
        analyzer = std::make_unique<InputQualityAnalyzer>();
    }
    
    std::unique_ptr<InputQualityAnalyzer> analyzer;
};

// Test quality analysis
TEST_F(InputQualityAnalyzerTest, AnalyzesQuality)
{
    // Create test buffer with clean signal
    juce::AudioBuffer<float> buffer(2, 44100); // 1 second at 44.1kHz
    buffer.clear();
    
    // Fill with clean sine wave
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = std::sin(2.0f * juce::MathConstants<float>::pi * 440.0f * i / 44100.0f) * 0.8f;
        }
    }
    
    auto analysis = analyzer->analyze(buffer);
    
    // Should have valid quality level
    EXPECT_GE(analysis.quality_level, 0);
    EXPECT_LE(analysis.quality_level, 10);
    
    // Should have valid SNR
    EXPECT_GE(analysis.snr_db, -20.0f); // Allow negative for very noisy signals
    EXPECT_LE(analysis.snr_db, 100.0f);
    
    // Should have valid dynamic range
    EXPECT_GE(analysis.dynamic_range, 0.0f);
}

// Test clipping detection
TEST_F(InputQualityAnalyzerTest, DetectsClipping)
{
    // Create buffer with clipping
    juce::AudioBuffer<float> buffer(2, 44100);
    buffer.clear();
    
    // Fill with clipped signal
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = 1.5f; // Clipped
        }
    }
    
    auto analysis = analyzer->analyze(buffer);
    
    // Should detect clipping
    EXPECT_TRUE(analysis.is_clipped);
}

// Test recommendations
TEST_F(InputQualityAnalyzerTest, ProvidesRecommendations)
{
    // Create test buffer
    juce::AudioBuffer<float> buffer(2, 44100);
    buffer.clear();
    
    // Fill with clean signal
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = std::sin(2.0f * juce::MathConstants<float>::pi * 440.0f * i / 44100.0f) * 0.8f;
        }
    }
    
    auto analysis = analyzer->analyze(buffer);
    auto recommendations = analyzer->getRecommendations(analysis);
    
    // Should provide valid processing mode
    bool isValidMode = recommendations.processing_mode == "maximum" ||
                      recommendations.processing_mode == "balanced" ||
                      recommendations.processing_mode == "fast";
    EXPECT_TRUE(isValidMode);
}

// Test noise detection
TEST_F(InputQualityAnalyzerTest, DetectsNoise)
{
    // Create buffer with noise
    juce::AudioBuffer<float> buffer(2, 44100);
    buffer.clear();
    
    // Fill with noisy signal (random noise)
    juce::Random random;
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = random.nextFloat() * 0.1f - 0.05f; // Low-level noise
        }
    }
    
    auto analysis = analyzer->analyze(buffer);
    
    // Should detect noise (low SNR)
    // Note: Exact detection depends on implementation
    EXPECT_TRUE(analysis.snr_db < 30.0f || analysis.has_noise);
}

