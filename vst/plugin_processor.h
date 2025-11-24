/*
  ==============================================================================

    This file contains the basic framework code for a JUCE plugin processor.

  ==============================================================================
*/

#pragma once

#include <JuceHeader.h>
#include "AudioBufferQueue.h"

//==============================================================================
/**
    Audio processor for AuroraMaximus VST plugin.
    Handles real-time audio processing and communication with Python backend.
*/
class AuroraProcessor : public juce::AudioProcessor
{
public:
    //==============================================================================
    AuroraProcessor();
    ~AuroraProcessor() override;

    //==============================================================================
    void prepareToPlay (double sampleRate, int samplesPerBlock) override;
    void releaseResources() override;

   #ifndef JucePlugin_PreferredChannelConfigurations
    bool isBusesLayoutSupported (const BusesLayout& layouts) const override;
   #endif

    void processBlock (juce::AudioBuffer<float>&, juce::MidiBuffer&) override;

    //==============================================================================
    juce::AudioProcessorEditor* createEditor() override;
    bool hasEditor() const override;

    //==============================================================================
    const juce::String getName() const override;

    bool acceptsMidi() const override;
    bool producesMidi() const override;
    bool isMidiEffect() const override;
    double getTailLengthSeconds() const override;

    //==============================================================================
    int getNumPrograms() override;
    int getCurrentProgram() override;
    void setCurrentProgram (int index) override;
    const juce::String getProgramName (int index) override;
    void changeProgramName (int index, const juce::String& newName) override;

    //==============================================================================
    void getStateInformation (juce::MemoryBlock& destData) override;
    void setStateInformation (const void* data, int sizeInBytes) override;

    //==============================================================================
    // AuroraMaximus-specific methods
    void triggerProcessing();
    bool isProcessing() const { return m_isProcessing; }
    juce::String getStatusMessage() const { return m_statusMessage; }
    float getPeakLevel() const noexcept { return m_peakLevel.load(); }
    float getRmsLevel() const noexcept { return m_rmsLevel.load(); }
    float getGrDb() const noexcept { return m_grDb.load(); }
    AudioBufferQueue<float, 2, 64>& getScopeQueue() noexcept { return m_scopeQueue; }
    
    // AB/X snapshots
    struct Snapshot
    {
        float mixGain = 0.0f;
        float compRatio = 2.0f;
        float compThreshold = -12.0f;
    };
    void captureSnapshotA()
    {
        m_hasA = true;
        m_snapshotA.mixGain = m_mixGainParam != nullptr ? m_mixGainParam->get() : 0.0f;
        m_snapshotA.compRatio = m_compRatioParam != nullptr ? m_compRatioParam->get() : 2.0f;
        m_snapshotA.compThreshold = m_compThresholdParam != nullptr ? m_compThresholdParam->get() : -12.0f;
    }
    void captureSnapshotB()
    {
        m_hasB = true;
        m_snapshotB.mixGain = m_mixGainParam != nullptr ? m_mixGainParam->get() : 0.0f;
        m_snapshotB.compRatio = m_compRatioParam != nullptr ? m_compRatioParam->get() : 2.0f;
        m_snapshotB.compThreshold = m_compThresholdParam != nullptr ? m_compThresholdParam->get() : -12.0f;
    }
    bool applySnapshotA()
    {
        if (! m_hasA) return false;
        if (m_mixGainParam) m_mixGainParam->setValueNotifyingHost (m_snapshotA.mixGain);
        if (m_compRatioParam) m_compRatioParam->setValueNotifyingHost (m_snapshotA.compRatio);
        if (m_compThresholdParam) m_compThresholdParam->setValueNotifyingHost (m_snapshotA.compThreshold);
        return true;
    }
    bool applySnapshotB()
    {
        if (! m_hasB) return false;
        if (m_mixGainParam) m_mixGainParam->setValueNotifyingHost (m_snapshotB.mixGain);
        if (m_compRatioParam) m_compRatioParam->setValueNotifyingHost (m_snapshotB.compRatio);
        if (m_compThresholdParam) m_compThresholdParam->setValueNotifyingHost (m_snapshotB.compThreshold);
        return true;
    }
    bool hasSnapshotA() const noexcept { return m_hasA; }
    bool hasSnapshotB() const noexcept { return m_hasB; }
    bool randomizeX();
    bool getLastXIsA() const noexcept { return m_lastXIsA.load(); }
    
    // Decision trace storage for explainability
    juce::var getDecisionTrace() const { return m_decisionTrace; }
    void setDecisionTrace(const juce::var& trace) { m_decisionTrace = trace; }

private:
    //==============================================================================
    double m_sampleRate = 44100.0;
    int m_samplesPerBlock = 512;
    bool m_isProcessing = false;
    juce::String m_statusMessage = "Ready";

    // Parameters
    juce::AudioParameterFloat* m_mixGainParam = nullptr;
    juce::AudioParameterFloat* m_compRatioParam = nullptr;
    juce::AudioParameterFloat* m_compThresholdParam = nullptr;

    // Processing state
    float m_currentGain = 1.0f;
    juce::SmoothedValue<float, juce::ValueSmoothingTypes::Linear> m_mixGainSmoothed;
    std::atomic<float> m_peakLevel { 0.0f };
    std::atomic<float> m_rmsLevel { 0.0f };
    AudioBufferQueue<float, 2, 64> m_scopeQueue;
    std::atomic<float> m_grDb { 0.0f };
    Snapshot m_snapshotA;
    Snapshot m_snapshotB;
    bool m_hasA { false };
    bool m_hasB { false };
    std::atomic<bool> m_lastXIsA { false };
    juce::Random m_rng;
    
    // Decision trace for explainability
    juce::var m_decisionTrace;
    
    JUCE_DECLARE_NON_COPYABLE_WITH_LEAK_DETECTOR (AuroraProcessor)
};

