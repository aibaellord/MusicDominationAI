/*
  ==============================================================================
    AuroraMaximus DAW - Intelligent Mode Selector
    Automatically selects optimal processing mode based on input quality and requirements.
    Maximum efficiency, maximum quality.
  ==============================================================================
*/

#include <JuceHeader.h>
#include "input_quality_analyzer.h"
#include <algorithm>

//==============================================================================
/**
    Intelligent mode selector.
    Automatically selects best processing mode for maximum efficiency and quality.
*/
class IntelligentModeSelector
{
public:
    enum ProcessingMode
    {
        UltraFast,   // Essential components only (<15s, real-time)
        Fast,        // Most components (<30s)
        Balanced,    // All components, optimized (30-60s)
        Maximum      // All components, maximum quality (60-120s)
    };
    
    struct ModeRecommendation
    {
        ProcessingMode mode;
        juce::String reason;
        double estimatedTimeSeconds;
        float qualityGuarantee; // 0-1
    };
    
    ModeRecommendation selectOptimalMode(
        const InputQualityAnalyzer::QualityAnalysis& analysis,
        bool realTimeRequired = false,
        bool maximumQualityRequired = false)
    {
        ModeRecommendation recommendation;
        
        // Real-time requirement overrides everything
        if (realTimeRequired)
        {
            recommendation.mode = UltraFast;
            recommendation.reason = "Real-time processing required";
            recommendation.estimatedTimeSeconds = 0.001; // <1ms
            recommendation.qualityGuarantee = 0.85f; // Still high quality
            return recommendation;
        }
        
        // Maximum quality requirement
        if (maximumQualityRequired)
        {
            recommendation.mode = Maximum;
            recommendation.reason = "Maximum quality required";
            recommendation.estimatedTimeSeconds = 90.0;
            recommendation.qualityGuarantee = 0.98f;
            return recommendation;
        }
        
        // Intelligent selection based on input quality
        int qualityLevel = analysis.quality_level;
        
        if (qualityLevel >= 8)
        {
            // Already professional - fast processing
            recommendation.mode = Fast;
            recommendation.reason = "Input already professional quality";
            recommendation.estimatedTimeSeconds = 20.0;
            recommendation.qualityGuarantee = 0.95f;
        }
        else if (qualityLevel >= 6)
        {
            // Good input - balanced processing
            recommendation.mode = Balanced;
            recommendation.reason = "Good input quality, balanced processing";
            recommendation.estimatedTimeSeconds = 45.0;
            recommendation.qualityGuarantee = 0.96f;
        }
        else if (qualityLevel >= 4)
        {
            // Fair input - balanced processing
            recommendation.mode = Balanced;
            recommendation.reason = "Fair input quality, needs enhancement";
            recommendation.estimatedTimeSeconds = 60.0;
            recommendation.qualityGuarantee = 0.95f;
        }
        else if (qualityLevel >= 2)
        {
            // Poor input - maximum processing
            recommendation.mode = Maximum;
            recommendation.reason = "Poor input quality, maximum processing needed";
            recommendation.estimatedTimeSeconds = 90.0;
            recommendation.qualityGuarantee = 0.97f;
        }
        else
        {
            // Worst input - maximum processing
            recommendation.mode = Maximum;
            recommendation.reason = "Worst input quality, aggressive processing";
            recommendation.estimatedTimeSeconds = 120.0;
            recommendation.qualityGuarantee = 0.98f;
        }
        
        // Adjust based on specific issues
        if (analysis.has_noise && analysis.snr_db < 10.0f)
        {
            recommendation.mode = Maximum;
            recommendation.reason += " (noise reduction needed)";
            recommendation.estimatedTimeSeconds += 20.0;
        }
        
        if (analysis.has_distortion)
        {
            recommendation.mode = Maximum;
            recommendation.reason += " (distortion repair needed)";
            recommendation.estimatedTimeSeconds += 15.0;
        }
        
        if (analysis.is_clipped)
        {
            recommendation.mode = Balanced;
            recommendation.reason += " (clipping repair needed)";
            recommendation.estimatedTimeSeconds += 10.0;
        }
        
        return recommendation;
    }
    
    //==============================================================================
    // Convert to string mode for Python bridge
    juce::String modeToString(ProcessingMode mode)
    {
        switch (mode)
        {
            case UltraFast: return "ultra_fast";
            case Fast: return "fast";
            case Balanced: return "balanced";
            case Maximum: return "full";
            default: return "balanced";
        }
    }
    
    //==============================================================================
    // Quality guarantees
    float getQualityGuarantee(ProcessingMode mode)
    {
        switch (mode)
        {
            case UltraFast: return 0.85f; // 85% quality
            case Fast: return 0.90f;      // 90% quality
            case Balanced: return 0.95f;  // 95% quality
            case Maximum: return 0.98f;   // 98% quality
            default: return 0.90f;
        }
    }
    
    double getEstimatedTime(ProcessingMode mode, int audioLengthSeconds)
    {
        double baseTime = 0.0;
        switch (mode)
        {
            case UltraFast: baseTime = 0.001; break; // <1ms
            case Fast: baseTime = 0.5 * audioLengthSeconds; break; // 0.5x
            case Balanced: baseTime = 1.0 * audioLengthSeconds; break; // 1x
            case Maximum: baseTime = 2.0 * audioLengthSeconds; break; // 2x
        }
        
        return juce::jmax(5.0, baseTime); // Minimum 5 seconds
    }
};

