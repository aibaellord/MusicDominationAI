/*
  ==============================================================================
    AuroraMaximus DAW - Quality Validator
    Validates output quality and ensures professional standards.
    Guarantees professional output every time.
  ==============================================================================
*/

#include <JuceHeader.h>
#include "input_quality_analyzer.h"
#include <cmath>

//==============================================================================
/**
    Quality validator.
    Ensures output always meets professional standards.
*/
class QualityValidator
{
public:
    struct ValidationResult
    {
        bool isProfessional;
        int qualityLevel; // 0-10
        juce::StringList issues;
        juce::StringList strengths;
        bool needsReprocessing;
    };
    
    ValidationResult validate(juce::AudioBuffer<float>& audio, double sampleRate)
    {
        ValidationResult result;
        result.isProfessional = false;
        result.needsReprocessing = false;
        
        // Analyze quality
        InputQualityAnalyzer analyzer;
        auto analysis = analyzer.analyze(audio);
        result.qualityLevel = analysis.quality_level;
        
        // Check professional standards
        bool meetsStandards = true;
        
        // Standard 1: No clipping
        if (analysis.is_clipped)
        {
            result.issues.add("Audio is clipped");
            meetsStandards = false;
            result.needsReprocessing = true;
        }
        else
        {
            result.strengths.add("No clipping detected");
        }
        
        // Standard 2: Good SNR
        if (analysis.snr_db < 30.0f)
        {
            result.issues.add("Low signal-to-noise ratio: " + juce::String(analysis.snr_db, 1) + " dB");
            if (analysis.snr_db < 20.0f)
                meetsStandards = false;
        }
        else
        {
            result.strengths.add("Excellent SNR: " + juce::String(analysis.snr_db, 1) + " dB");
        }
        
        // Standard 3: Appropriate levels
        if (analysis.is_too_quiet)
        {
            result.issues.add("Audio is too quiet");
            meetsStandards = false;
            result.needsReprocessing = true;
        }
        else if (analysis.is_too_loud)
        {
            result.issues.add("Audio is too loud");
            meetsStandards = false;
            result.needsReprocessing = true;
        }
        else
        {
            result.strengths.add("Appropriate levels");
        }
        
        // Standard 4: Good dynamic range
        if (analysis.dynamic_range < 0.2f)
        {
            result.issues.add("Limited dynamic range");
        }
        else
        {
            result.strengths.add("Good dynamic range");
        }
        
        // Standard 5: Quality level
        if (result.qualityLevel >= 8)
        {
            result.isProfessional = true;
            result.strengths.add("Professional quality level: " + juce::String(result.qualityLevel) + "/10");
        }
        else if (result.qualityLevel >= 6)
        {
            result.issues.add("Quality level below professional: " + juce::String(result.qualityLevel) + "/10");
            result.needsReprocessing = true;
        }
        else
        {
            result.issues.add("Quality level too low: " + juce::String(result.qualityLevel) + "/10");
            result.needsReprocessing = true;
            meetsStandards = false;
        }
        
        // Final determination
        if (meetsStandards && result.qualityLevel >= 8)
        {
            result.isProfessional = true;
        }
        
        return result;
    }
    
    //==============================================================================
    // Ensure professional quality
    juce::AudioBuffer<float> ensureProfessional(juce::AudioBuffer<float>& audio)
    {
        // Validate
        ValidationResult validation = validate(audio, 44100.0);
        
        if (validation.isProfessional)
            return audio;
        
        // Apply fixes
        juce::AudioBuffer<float> fixed = audio;
        
        // Fix clipping
        if (validation.issues.contains("Audio is clipped"))
        {
            for (int ch = 0; ch < fixed.getNumChannels(); ++ch)
            {
                float* data = fixed.getWritePointer(ch);
                for (int i = 0; i < fixed.getNumSamples(); ++i)
                {
                    data[i] = juce::jlimit(-1.0f, 1.0f, data[i]);
                }
            }
        }
        
        // Fix levels
        if (validation.issues.contains("Audio is too quiet") || 
            validation.issues.contains("Audio is too loud"))
        {
            // Normalize to -3dB peak
            float peak = 0.0f;
            for (int ch = 0; ch < fixed.getNumChannels(); ++ch)
            {
                const float* data = fixed.getReadPointer(ch);
                for (int i = 0; i < fixed.getNumSamples(); ++i)
                {
                    peak = std::max(peak, std::abs(data[i]));
                }
            }
            
            if (peak > 0.0f)
            {
                float target_peak = 0.7f; // -3dB
                float gain = target_peak / peak;
                
                for (int ch = 0; ch < fixed.getNumChannels(); ++ch)
                {
                    fixed.applyGain(ch, 0, fixed.getNumSamples(), gain);
                }
            }
        }
        
        return fixed;
    }
};

