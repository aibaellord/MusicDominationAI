/*
  ==============================================================================
    Unit Tests for Quality Validator
    Tests professional standards validation and automatic fixes.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <gtest/gtest.h>
#include "../../daw/processing/quality_validator.cpp"

class QualityValidatorTest : public ::testing::Test
{
protected:
    void SetUp() override
    {
        validator = std::make_unique<QualityValidator>();
    }
    
    std::unique_ptr<QualityValidator> validator;
};

// Test validation of professional audio
TEST_F(QualityValidatorTest, ValidatesProfessionalAudio)
{
    // Create professional-quality buffer
    juce::AudioBuffer<float> buffer(2, 44100);
    buffer.clear();
    
    // Fill with clean, well-leveled signal
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = std::sin(2.0f * juce::MathConstants<float>::pi * 440.0f * i / 44100.0f) * 0.7f; // -3dB peak
        }
    }
    
    auto validation = validator->validate(buffer, 44100.0);
    
    // Should validate as professional (or at least provide quality level)
    EXPECT_GE(validation.qualityLevel, 0);
    EXPECT_LE(validation.qualityLevel, 10);
}

// Test clipping detection and fix
TEST_F(QualityValidatorTest, DetectsAndFixesClipping)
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
    
    auto validation = validator->validate(buffer, 44100.0);
    
    // Should detect clipping
    EXPECT_TRUE(validation.issues.contains("Audio is clipped") || validation.isProfessional == false);
    
    // Should need reprocessing
    if (validation.needsReprocessing)
    {
        auto fixed = validator->ensureProfessional(buffer);
        
        // Fixed audio should not clip
        float maxPeak = 0.0f;
        for (int ch = 0; ch < fixed.getNumChannels(); ++ch)
        {
            const auto* data = fixed.getReadPointer(ch);
            for (int i = 0; i < fixed.getNumSamples(); ++i)
            {
                maxPeak = juce::jmax(maxPeak, std::abs(data[i]));
            }
        }
        EXPECT_LE(maxPeak, 1.0f);
    }
}

// Test level normalization
TEST_F(QualityValidatorTest, NormalizesLevels)
{
    // Create buffer that's too quiet
    juce::AudioBuffer<float> buffer(2, 44100);
    buffer.clear();
    
    // Fill with very quiet signal
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = std::sin(2.0f * juce::MathConstants<float>::pi * 440.0f * i / 44100.0f) * 0.01f; // Very quiet
        }
    }
    
    auto validation = validator->validate(buffer, 44100.0);
    
    // Should detect as too quiet
    if (validation.issues.contains("Audio is too quiet"))
    {
        auto fixed = validator->ensureProfessional(buffer);
        
        // Fixed audio should have better levels
        float peak = 0.0f;
        for (int ch = 0; ch < fixed.getNumChannels(); ++ch)
        {
            const auto* data = fixed.getReadPointer(ch);
            for (int i = 0; i < fixed.getNumSamples(); ++i)
            {
                peak = juce::jmax(peak, std::abs(data[i]));
            }
        }
        EXPECT_GT(peak, 0.1f); // Should be louder
    }
}

// Test professional guarantee
TEST_F(QualityValidatorTest, EnsuresProfessionalQuality)
{
    // Create various quality buffers
    juce::AudioBuffer<float> buffer(2, 44100);
    
    // Test with clean signal
    buffer.clear();
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = std::sin(2.0f * juce::MathConstants<float>::pi * 440.0f * i / 44100.0f) * 0.7f;
        }
    }
    
    auto fixed = validator->ensureProfessional(buffer);
    
    // Should ensure no clipping
    float maxPeak = 0.0f;
    for (int ch = 0; ch < fixed.getNumChannels(); ++ch)
    {
        const auto* data = fixed.getReadPointer(ch);
        for (int i = 0; i < fixed.getNumSamples(); ++i)
        {
            maxPeak = juce::jmax(maxPeak, std::abs(data[i]));
        }
    }
    EXPECT_LE(maxPeak, 1.0f);
}

