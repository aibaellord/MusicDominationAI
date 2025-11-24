/*
  ==============================================================================
    AudioBufferQueue.h
    Single-producer single-consumer FIFO for audio scope data (lock-free).
  ==============================================================================
*/

#pragma once

#include <JuceHeader.h>

template <typename SampleType, size_t numChannels, size_t queueSize>
class AudioBufferQueue
{
public:
  AudioBufferQueue() : abstractFifo ((int) queueSize) {}

  void push (const SampleType* const* data, int numSamples)
  {
    jassert (numSamples <= (int) buffer.getNumSamples());
    int start1, size1, start2, size2;
    abstractFifo.prepareToWrite (1, start1, size1, start2, size2);
    if (size1 > 0)
    {
      for (size_t ch = 0; ch < numChannels; ++ch)
        buffer.copyFrom ((int) ch, start1, data[ch], numSamples);
      sizes[start1] = numSamples;
    }
    abstractFifo.finishedWrite (size1);
  }

  bool pop (juce::AudioBuffer<SampleType>& dest)
  {
    int start1, size1, start2, size2;
    abstractFifo.prepareToRead (1, start1, size1, start2, size2);
    if (size1 > 0)
    {
      const auto ns = sizes[start1];
      dest.setSize ((int) numChannels, ns, false, false, true);
      for (size_t ch = 0; ch < numChannels; ++ch)
        dest.copyFrom ((int) ch, 0, buffer, (int) ch, start1, ns);
    }
    abstractFifo.finishedRead (size1);
    return size1 > 0;
  }

private:
  juce::AbstractFifo abstractFifo;
  std::array<int, queueSize> sizes { 0 };
  juce::AudioBuffer<SampleType> buffer { (int) numChannels, 8192 };
};


