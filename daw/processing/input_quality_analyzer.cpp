/*
  ==============================================================================
    AuroraMaximus DAW - Input Quality Analyzer
    Analyzes input quality and automatically applies appropriate processing.
    Handles worst-case inputs and transforms them to professional.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <cmath>
#include <algorithm>

//==============================================================================
/**
    Analyzes input audio quality and determines processing needs.
*/
class InputQualityAnalyzer
{
public:
    struct QualityAnalysis
    {
        float snr_db = 0.0f;
        bool has_noise = false;
        bool has_distortion = false;
        bool is_clipped = false;
        bool is_too_quiet = false;
        bool is_too_loud = false;
        float dynamic_range = 0.0f;
        float spectral_balance = 0.0f;
        int quality_level = 0; // 0=worst, 10=professional
    };
    
    QualityAnalysis analyze(juce::AudioBuffer<float>& buffer)
    {
        QualityAnalysis analysis;
        
        // Analyze signal-to-noise ratio
        analysis.snr_db = calculateSNR(buffer);
        analysis.has_noise = analysis.snr_db < 20.0f;
        
        // Detect clipping
        analysis.is_clipped = detectClipping(buffer);
        analysis.has_distortion = detectDistortion(buffer);
        
        // Analyze levels
        float rms = calculateRMS(buffer);
        analysis.is_too_quiet = rms < 0.01f;
        analysis.is_too_loud = rms > 0.9f;
        
        // Dynamic range
        analysis.dynamic_range = calculateDynamicRange(buffer);
        
        // Spectral balance
        analysis.spectral_balance = calculateSpectralBalance(buffer);
        
        // Overall quality level
        analysis.quality_level = calculateQualityLevel(analysis);
        
        return analysis;
    }
    
    //==============================================================================
    // Processing recommendations
    struct ProcessingRecommendations
    {
        bool needs_restoration = false;
        bool needs_enhancement = false;
        bool needs_mixing = false;
        bool needs_mastering = true;
        juce::String processing_mode = "maximum";
    };
    
    ProcessingRecommendations getRecommendations(const QualityAnalysis& analysis)
    {
        ProcessingRecommendations rec;
        
        // Determine processing needs
        rec.needs_restoration = analysis.has_noise || 
                               analysis.has_distortion || 
                               analysis.is_clipped;
        
        rec.needs_enhancement = analysis.quality_level < 7;
        rec.needs_mixing = analysis.dynamic_range < 0.3f;
        rec.needs_mastering = true; // Always master for professional output
        
        // Determine processing mode
        if (analysis.quality_level < 3)
            rec.processing_mode = "maximum"; // Worst input - use all components
        else if (analysis.quality_level < 7)
            rec.processing_mode = "balanced";
        else
            rec.processing_mode = "fast"; // Good input - fast processing
        
        return rec;
    }
    
private:
    //==============================================================================
    float calculateSNR(juce::AudioBuffer<float>& buffer)
    {
        // Simplified SNR calculation
        // (Full implementation would use noise estimation)
        
        float signal_power = 0.0f;
        float noise_power = 0.0f;
        
        for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
        {
            const float* data = buffer.getReadPointer(ch);
            for (int i = 0; i < buffer.getNumSamples(); ++i)
            {
                float sample = data[i];
                signal_power += sample * sample;
                
                // Estimate noise (simplified)
                if (std::abs(sample) < 0.001f)
                    noise_power += sample * sample;
            }
        }
        
        signal_power /= (buffer.getNumChannels() * buffer.getNumSamples());
        noise_power /= (buffer.getNumChannels() * buffer.getNumSamples());
        
        if (noise_power > 0.0f)
            return 10.0f * std::log10(signal_power / noise_power);
        
        return 60.0f; // High SNR
    }
    
    bool detectClipping(juce::AudioBuffer<float>& buffer)
    {
        for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
        {
            const float* data = buffer.getReadPointer(ch);
            for (int i = 0; i < buffer.getNumSamples(); ++i)
            {
                if (std::abs(data[i]) >= 1.0f - 0.001f)
                    return true;
            }
        }
        return false;
    }
    
    bool detectDistortion(juce::AudioBuffer<float>& buffer)
    {
        // Detect harmonic distortion
        // (Simplified - full implementation would use FFT)
        return false; // Placeholder
    }
    
    float calculateRMS(juce::AudioBuffer<float>& buffer)
    {
        float sum_squares = 0.0f;
        int count = 0;
        
        for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
        {
            const float* data = buffer.getReadPointer(ch);
            for (int i = 0; i < buffer.getNumSamples(); ++i)
            {
                sum_squares += data[i] * data[i];
                count++;
            }
        }
        
        return std::sqrt(sum_squares / count);
    }
    
    float calculateDynamicRange(juce::AudioBuffer<float>& buffer)
    {
        float peak = 0.0f;
        float rms = calculateRMS(buffer);
        
        for (int ch = 0; ch < buffer.getNumChannels(); ++ch)
        {
            const float* data = buffer.getReadPointer(ch);
            for (int i = 0; i < buffer.getNumSamples(); ++i)
            {
                peak = std::max(peak, std::abs(data[i]));
            }
        }
        
        if (rms > 0.0f)
            return peak / rms;
        
        return 1.0f;
    }
    
    float calculateSpectralBalance(juce::AudioBuffer<float>& buffer)
    {
        // Simplified spectral balance
        // (Full implementation would use FFT)
        return 0.5f; // Placeholder
    }
    
    int calculateQualityLevel(const QualityAnalysis& analysis)
    {
        int level = 10; // Start at professional
        
        // Reduce level based on issues
        if (analysis.has_noise) level -= 2;
        if (analysis.has_distortion) level -= 2;
        if (analysis.is_clipped) level -= 2;
        if (analysis.is_too_quiet) level -= 1;
        if (analysis.is_too_loud) level -= 1;
        if (analysis.snr_db < 10.0f) level -= 2;
        if (analysis.dynamic_range < 0.2f) level -= 1;
        
        return juce::jlimit(0, 10, level);
    }
};

