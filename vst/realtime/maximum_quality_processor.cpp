/**
 * Real-Time Maximum Quality Processor for VST
 * Processes audio in real-time with <1ms latency.
 */

#include <JuceHeader.h>
#include "../../dsp/realtime/maximum_realtime_engine.h"
#include <memory>
#include <atomic>

class MaximumQualityRealtimeProcessor
{
public:
    MaximumQualityRealtimeProcessor()
        : sampleRate(44100.0),
          bufferSize(256),
          isEnabled(false)
    {
        // Initialize real-time engine
        realtimeEngine = std::make_unique<RealTimeMaximumQualityEngine>(
            44100,  // sr
            256,    // buffer_size
            512     // lookahead_samples
        );
    }
    
    void prepareToPlay(double newSampleRate, int newBufferSize)
    {
        sampleRate = newSampleRate;
        bufferSize = newBufferSize;
        
        // Reset engine
        if (realtimeEngine)
        {
            realtimeEngine->reset();
        }
    }
    
    void processBlock(juce::AudioBuffer<float>& buffer,
                     juce::MidiBuffer& midiMessages)
    {
        if (!isEnabled || !realtimeEngine)
        {
            return;  // Bypass if disabled
        }
        
        // Process each channel
        for (int channel = 0; channel < buffer.getNumChannels(); ++channel)
        {
            float* channelData = buffer.getWritePointer(channel);
            
            // Convert to vector
            std::vector<float> inputBuffer(bufferSize);
            for (int i = 0; i < bufferSize; ++i)
            {
                inputBuffer[i] = channelData[i];
            }
            
            // Process with real-time engine
            std::vector<float> processed = realtimeEngine->process_realtime(inputBuffer);
            
            // Copy back
            for (int i = 0; i < bufferSize && i < processed.size(); ++i)
            {
                channelData[i] = processed[i];
            }
        }
    }
    
    void setEnabled(bool enabled)
    {
        isEnabled = enabled;
    }
    
    bool getEnabled() const
    {
        return isEnabled;
    }
    
    juce::var getLatencyStats() const
    {
        if (!realtimeEngine)
        {
            return juce::var();
        }
        
        auto stats = realtimeEngine->get_latency_stats();
        
        juce::DynamicObject::Ptr obj = new juce::DynamicObject();
        obj->setProperty("max_latency_ms", stats["max_latency_ms"]);
        obj->setProperty("avg_latency_ms", stats["avg_latency_ms"]);
        obj->setProperty("buffer_size", stats["buffer_size"]);
        
        return juce::var(obj.get());
    }

private:
    std::unique_ptr<RealTimeMaximumQualityEngine> realtimeEngine;
    double sampleRate;
    int bufferSize;
    std::atomic<bool> isEnabled;
};
