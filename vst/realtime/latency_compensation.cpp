/**
 * Latency Compensation for VST
 * Compensates for processing latency in real-time.
 */

#include <JuceHeader.h>
#include <deque>
#include <atomic>

class LatencyCompensator
{
public:
    LatencyCompensator()
        : latencySamples(0),
          compensationBuffer(4096)  // Max 4096 samples compensation
    {
    }
    
    void setLatency(int samples)
    {
        latencySamples = samples;
        compensationBuffer.resize(samples);
    }
    
    void processBlock(juce::AudioBuffer<float>& buffer)
    {
        if (latencySamples == 0)
        {
            return;  // No compensation needed
        }
        
        // Delay input by latency samples
        for (int channel = 0; channel < buffer.getNumChannels(); ++channel)
        {
            float* channelData = buffer.getWritePointer(channel);
            
            // Store current samples
            for (int i = 0; i < buffer.getNumSamples(); ++i)
            {
                compensationBuffer.push_back(channelData[i]);
            }
            
            // Output delayed samples
            for (int i = 0; i < buffer.getNumSamples(); ++i)
            {
                if (!compensationBuffer.empty())
                {
                    channelData[i] = compensationBuffer.front();
                    compensationBuffer.pop_front();
                }
            }
        }
    }
    
    int getLatency() const
    {
        return latencySamples;
    }

private:
    int latencySamples;
    std::deque<float> compensationBuffer;
};








