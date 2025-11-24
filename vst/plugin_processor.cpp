/*
  ==============================================================================

    This file contains the basic framework code for a JUCE plugin processor.

  ==============================================================================
*/

#include "plugin_processor.h"
#include "plugin_editor.h"

//==============================================================================
AuroraProcessor::AuroraProcessor()
#ifndef JucePlugin_PreferredChannelConfigurations
     : AudioProcessor (BusesProperties()
                     #if ! JucePlugin_IsMidiEffect
                      #if ! JucePlugin_IsSynth
                       .withInput  ("Input",  juce::AudioChannelSet::stereo(), true)
                      #endif
                       .withOutput ("Output", juce::AudioChannelSet::stereo(), true)
                     #endif
                       )
#endif
{
    // Add parameters
    addParameter (m_mixGainParam = new juce::AudioParameterFloat (
        "mixGain", "Mix Gain", -3.0f, 3.0f, 0.0f));
    
    addParameter (m_compRatioParam = new juce::AudioParameterFloat (
        "compRatio", "Compression Ratio", 1.0f, 10.0f, 2.0f));
    
    addParameter (m_compThresholdParam = new juce::AudioParameterFloat (
        "compThreshold", "Compression Threshold", -24.0f, 0.0f, -12.0f));

    m_mixGainSmoothed.reset (44100.0, 0.01);
}

AuroraProcessor::~AuroraProcessor()
{
}

//==============================================================================
const juce::String AuroraProcessor::getName() const
{
    return JucePlugin_Name;
}

bool AuroraProcessor::acceptsMidi() const
{
   #if JucePlugin_WantsMidiInput
    return true;
   #else
    return false;
   #endif
}

bool AuroraProcessor::producesMidi() const
{
   #if JucePlugin_DoesMidiOutput
    return true;
   #else
    return false;
   #endif
}

bool AuroraProcessor::isMidiEffect() const
{
   #if JucePlugin_IsMidiEffect
    return true;
   #else
    return false;
   #endif
}

double AuroraProcessor::getTailLengthSeconds() const
{
    return 0.0;
}

int AuroraProcessor::getNumPrograms()
{
    return 1;
}

int AuroraProcessor::getCurrentProgram()
{
    return 0;
}

void AuroraProcessor::setCurrentProgram (int index)
{
}

const juce::String AuroraProcessor::getProgramName (int index)
{
    return {};
}

void AuroraProcessor::changeProgramName (int index, const juce::String& newName)
{
}

//==============================================================================
void AuroraProcessor::prepareToPlay (double sampleRate, int samplesPerBlock)
{
    m_sampleRate = sampleRate;
    m_samplesPerBlock = samplesPerBlock;
    
    // Initialize processing state
    m_currentGain = 1.0f;
    m_mixGainSmoothed.reset (sampleRate, 0.02);
    m_mixGainSmoothed.setCurrentAndTargetValue (juce::Decibels::decibelsToGain (m_mixGainParam->get()));
}

void AuroraProcessor::releaseResources()
{
}

#ifndef JucePlugin_PreferredChannelConfigurations
bool AuroraProcessor::isBusesLayoutSupported (const BusesLayout& layouts) const
{
  #if JucePlugin_IsMidiEffect
    juce::ignoreUnused (layouts);
    return true;
  #else
    if (layouts.getMainOutputChannelSet() != juce::AudioChannelSet::mono()
     && layouts.getMainOutputChannelSet() != juce::AudioChannelSet::stereo())
        return false;
    
    #if ! JucePlugin_IsSynth
    if (layouts.getMainOutputChannelSet() != layouts.getMainInputChannelSet())
        return false;
    #endif

    return true;
  #endif
}
#endif

void AuroraProcessor::processBlock (juce::AudioBuffer<float>& buffer, juce::MidiBuffer& midiMessages)
{
    juce::ignoreUnused (midiMessages);
    
    juce::ScopedNoDenormals noDenormals;
    
    // Get parameter values
    const float mixGain = m_mixGainParam->get();
    float compRatio = m_compRatioParam->get();
    float compThreshold = m_compThresholdParam->get();
    
    // Simple real-time processing
    // In production, this would include more sophisticated DSP
    
    // Apply smoothed gain and compute meters
    m_mixGainSmoothed.setTargetValue (juce::Decibels::decibelsToGain (mixGain));
    float peak = 0.0f;
    double rmsAcc = 0.0;
    float grDbBlock = 0.0f; // most negative (reduction), 0 means no GR
    for (int channel = 0; channel < buffer.getNumChannels(); ++channel)
    {
        auto* channelData = buffer.getWritePointer (channel);
        
        for (int sample = 0; sample < buffer.getNumSamples(); ++sample)
        {
            // Apply gain
            const float g = m_mixGainSmoothed.getNextValue();
            const float pre = channelData[sample] * g;
            float sampleValue = pre;
            
            // Simple hard limiter (prevent clipping)
            if (sampleValue > 1.0f)
                sampleValue = 1.0f;
            if (sampleValue < -1.0f)
                sampleValue = -1.0f;
            
            channelData[sample] = sampleValue;
            const float a = std::abs (sampleValue);
            if (a > peak) peak = a;
            rmsAcc += (double) sampleValue * (double) sampleValue;

            // Approximate gain reduction from clipping (negative dB)
            const float preAbs = std::abs (pre);
            if (preAbs > 1.0f)
            {
                // reduction = 20*log10(1/preAbs)  (<= 0)
                const float redDb = juce::Decibels::gainToDecibels (1.0f / preAbs);
                if (redDb < grDbBlock) grDbBlock = redDb;
            }
        }
    }
    const int n = buffer.getNumSamples() * juce::jmax (1, buffer.getNumChannels());
    const float rms = n > 0 ? std::sqrt ((float) (rmsAcc / (double) n)) : 0.0f;
    m_peakLevel.store (peak);
    m_rmsLevel.store (rms);
    // Smooth GR dB toward current block value (UI reads atomically)
    {
        const float prev = m_grDb.load();
        const float smoothed = 0.9f * prev + 0.1f * grDbBlock;
        m_grDb.store (smoothed);
    }
    
    // Push to scope queue (first two channels)
    {
        const float* chans[2] = {
            buffer.getReadPointer (0),
            buffer.getNumChannels() > 1 ? buffer.getReadPointer (1) : buffer.getReadPointer (0)
        };
        m_scopeQueue.push (chans, buffer.getNumSamples());
    }
    
    // Note: Heavy processing (AI, optimization) is done asynchronously
    // via REST API calls from the plugin UI, not in processBlock
}

//==============================================================================
bool AuroraProcessor::hasEditor() const
{
    return true;
}

juce::AudioProcessorEditor* AuroraProcessor::createEditor()
{
    return new AuroraEditor (*this);
}

//==============================================================================
void AuroraProcessor::getStateInformation (juce::MemoryBlock& destData)
{
    // Save plugin state
    juce::MemoryOutputStream mos (destData, true);
    mos.writeFloat (*m_mixGainParam);
    mos.writeFloat (*m_compRatioParam);
    mos.writeFloat (*m_compThresholdParam);
    // Snapshots
    mos.writeBool (m_hasA);
    if (m_hasA)
    {
        mos.writeFloat (m_snapshotA.mixGain);
        mos.writeFloat (m_snapshotA.compRatio);
        mos.writeFloat (m_snapshotA.compThreshold);
    }
    mos.writeBool (m_hasB);
    if (m_hasB)
    {
        mos.writeFloat (m_snapshotB.mixGain);
        mos.writeFloat (m_snapshotB.compRatio);
        mos.writeFloat (m_snapshotB.compThreshold);
    }
}

void AuroraProcessor::setStateInformation (const void* data, int sizeInBytes)
{
    // Load plugin state
    juce::MemoryInputStream mis (data, static_cast<size_t> (sizeInBytes), false);
    m_mixGainParam->setValueNotifyingHost (mis.readFloat());
    m_compRatioParam->setValueNotifyingHost (mis.readFloat());
    m_compThresholdParam->setValueNotifyingHost (mis.readFloat());
    // Snapshots
    m_hasA = mis.readBool();
    if (m_hasA)
    {
        m_snapshotA.mixGain = mis.readFloat();
        m_snapshotA.compRatio = mis.readFloat();
        m_snapshotA.compThreshold = mis.readFloat();
    }
    m_hasB = mis.readBool();
    if (m_hasB)
    {
        m_snapshotB.mixGain = mis.readFloat();
        m_snapshotB.compRatio = mis.readFloat();
        m_snapshotB.compThreshold = mis.readFloat();
    }
}

bool AuroraProcessor::randomizeX()
{
    if (! m_hasA && ! m_hasB)
        return false;
    const bool chooseA = m_rng.nextBool();
    if (chooseA) (void) applySnapshotA(); else (void) applySnapshotB();
    m_lastXIsA.store (chooseA);
    return chooseA;
}

//==============================================================================
void AuroraProcessor::triggerProcessing()
{
    // This would trigger async processing via REST API
    m_isProcessing = true;
    m_statusMessage = "Processing...";
    
    // In production, this would make an HTTP request to the FastAPI backend
    // For now, it's a placeholder
}

//==============================================================================
// This creates new instances of the plugin..
juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter()
{
    return new AuroraProcessor();
}

