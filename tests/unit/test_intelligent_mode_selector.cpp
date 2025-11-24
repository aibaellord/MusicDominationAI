/*
  ==============================================================================
    Unit Tests for Intelligent Mode Selector
    Tests mode selection, quality guarantees, and time estimation.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <gtest/gtest.h>
#include "../../daw/processing/intelligent_mode_selector.cpp"
#include "../../daw/processing/input_quality_analyzer.cpp"

class IntelligentModeSelectorTest : public ::testing::Test
{
protected:
    void SetUp() override
    {
        selector = std::make_unique<IntelligentModeSelector>();
        analyzer = std::make_unique<InputQualityAnalyzer>();
    }
    
    std::unique_ptr<IntelligentModeSelector> selector;
    std::unique_ptr<InputQualityAnalyzer> analyzer;
};

// Test mode selection for worst input
TEST_F(IntelligentModeSelectorTest, SelectsMaximumModeForWorstInput)
{
    // Create worst quality buffer
    juce::AudioBuffer<float> buffer(2, 44100);
    buffer.clear();
    
    // Fill with noisy, clipped signal
    juce::Random random;
    for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
    {
        auto* data = buffer.getWritePointer(ch);
        for (int i = 0; i < buffer.getNumSamples(); ++i)
        {
            data[i] = (random.nextFloat() - 0.5f) * 2.0f; // Random noise, some clipping
        }
    }
    
    auto analysis = analyzer->analyze(buffer);
    auto recommendation = selector->selectOptimalMode(analysis, false, true);
    
    // Should recommend maximum mode for worst input
    EXPECT_EQ(recommendation.mode, IntelligentModeSelector::Maximum);
    EXPECT_GE(recommendation.qualityGuarantee, 0.95f); // High quality guarantee
}

// Test mode selection for good input
TEST_F(IntelligentModeSelectorTest, SelectsFastModeForGoodInput)
{
    // Create good quality buffer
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
    auto recommendation = selector->selectOptimalMode(analysis, false, false);
    
    // Should recommend fast or balanced mode for good input
    EXPECT_TRUE(recommendation.mode == IntelligentModeSelector::Fast ||
               recommendation.mode == IntelligentModeSelector::Balanced);
}

// Test real-time mode selection
TEST_F(IntelligentModeSelectorTest, SelectsUltraFastForRealTime)
{
    // Create any quality buffer
    juce::AudioBuffer<float> buffer(2, 44100);
    buffer.clear();
    
    auto analysis = analyzer->analyze(buffer);
    auto recommendation = selector->selectOptimalMode(analysis, true, false); // Real-time required
    
    // Should always recommend ultra-fast for real-time
    EXPECT_EQ(recommendation.mode, IntelligentModeSelector::UltraFast);
    EXPECT_LT(recommendation.estimatedTimeSeconds, 0.01); // <10ms
}

// Test quality guarantees
TEST_F(IntelligentModeSelectorTest, ProvidesQualityGuarantees)
{
    // Test each mode
    auto ultraFast = selector->getQualityGuarantee(IntelligentModeSelector::UltraFast);
    auto fast = selector->getQualityGuarantee(IntelligentModeSelector::Fast);
    auto balanced = selector->getQualityGuarantee(IntelligentModeSelector::Balanced);
    auto maximum = selector->getQualityGuarantee(IntelligentModeSelector::Maximum);
    
    // Quality guarantees should be between 0.0 and 1.0
    EXPECT_GE(ultraFast, 0.0f);
    EXPECT_LE(ultraFast, 1.0f);
    EXPECT_GE(fast, 0.0f);
    EXPECT_LE(fast, 1.0f);
    EXPECT_GE(balanced, 0.0f);
    EXPECT_LE(balanced, 1.0f);
    EXPECT_GE(maximum, 0.0f);
    EXPECT_LE(maximum, 1.0f);
    
    // Maximum should have highest guarantee
    EXPECT_GE(maximum, balanced);
    EXPECT_GE(balanced, fast);
    EXPECT_GE(fast, ultraFast);
}

// Test time estimation
TEST_F(IntelligentModeSelectorTest, EstimatesProcessingTime)
{
    int audioLengthSeconds = 180; // 3 minutes
    
    auto ultraFast = selector->getEstimatedTime(IntelligentModeSelector::UltraFast, audioLengthSeconds);
    auto fast = selector->getEstimatedTime(IntelligentModeSelector::Fast, audioLengthSeconds);
    auto balanced = selector->getEstimatedTime(IntelligentModeSelector::Balanced, audioLengthSeconds);
    auto maximum = selector->getEstimatedTime(IntelligentModeSelector::Maximum, audioLengthSeconds);
    
    // All should be positive
    EXPECT_GT(ultraFast, 0.0);
    EXPECT_GT(fast, 0.0);
    EXPECT_GT(balanced, 0.0);
    EXPECT_GT(maximum, 0.0);
    
    // Ultra-fast should be fastest
    EXPECT_LE(ultraFast, fast);
    EXPECT_LE(fast, balanced);
    EXPECT_LE(balanced, maximum);
}

// Test mode to string conversion
TEST_F(IntelligentModeSelectorTest, ConvertsModeToString)
{
    auto ultraFast = selector->modeToString(IntelligentModeSelector::UltraFast);
    auto fast = selector->modeToString(IntelligentModeSelector::Fast);
    auto balanced = selector->modeToString(IntelligentModeSelector::Balanced);
    auto maximum = selector->modeToString(IntelligentModeSelector::Maximum);
    
    // Should return valid strings
    EXPECT_EQ(ultraFast, "ultra_fast");
    EXPECT_EQ(fast, "fast");
    EXPECT_EQ(balanced, "balanced");
    EXPECT_EQ(maximum, "full");
}

