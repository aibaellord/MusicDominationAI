/*
  ==============================================================================
    AuroraMaximus DAW - Quality Meters
    Real-time quality indicators from all 9 sound quality components.
    Simple, clear visualization.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <atomic>
#include <vector>

//==============================================================================
/**
    Quality meter component.
    Displays quality metrics from sound quality components.
*/
class QualityMeter : public juce::Component,
                     public juce::Timer
{
public:
    QualityMeter()
    {
        startTimerHz(30); // Update 30 times per second
    }
    
    ~QualityMeter()
    {
        stopTimer();
    }
    
    //==============================================================================
    void resized() override
    {
        // Layout meters
    }
    
    void paint(juce::Graphics& g) override
    {
        g.fillAll(juce::Colours::black);
        
        // Draw meters
        drawMeter(g, "Perceptual", perceptualQuality.load(), 0, 0, getWidth(), 20);
        drawMeter(g, "Temporal", temporalQuality.load(), 0, 25, getWidth(), 20);
        drawMeter(g, "Spectral", spectralQuality.load(), 0, 50, getWidth(), 20);
        drawMeter(g, "Dynamic", dynamicQuality.load(), 0, 75, getWidth(), 20);
        drawMeter(g, "Phase", phaseQuality.load(), 0, 100, getWidth(), 20);
        drawMeter(g, "Harmonic", harmonicQuality.load(), 0, 125, getWidth(), 20);
        drawMeter(g, "Transient", transientQuality.load(), 0, 150, getWidth(), 20);
        drawMeter(g, "Spatial", spatialQuality.load(), 0, 175, getWidth(), 20);
        drawMeter(g, "Overall", overallQuality.load(), 0, 200, getWidth(), 30);
    }
    
    void timerCallback() override
    {
        repaint();
    }
    
    //==============================================================================
    // Update quality values
    void setPerceptualQuality(float q) { perceptualQuality.store(q); }
    void setTemporalQuality(float q) { temporalQuality.store(q); }
    void setSpectralQuality(float q) { spectralQuality.store(q); }
    void setDynamicQuality(float q) { dynamicQuality.store(q); }
    void setPhaseQuality(float q) { phaseQuality.store(q); }
    void setHarmonicQuality(float q) { harmonicQuality.store(q); }
    void setTransientQuality(float q) { transientQuality.store(q); }
    void setSpatialQuality(float q) { spatialQuality.store(q); }
    void setOverallQuality(float q) { overallQuality.store(q); }
    
private:
    //==============================================================================
    std::atomic<float> perceptualQuality{0.0f};
    std::atomic<float> temporalQuality{0.0f};
    std::atomic<float> spectralQuality{0.0f};
    std::atomic<float> dynamicQuality{0.0f};
    std::atomic<float> phaseQuality{0.0f};
    std::atomic<float> harmonicQuality{0.0f};
    std::atomic<float> transientQuality{0.0f};
    std::atomic<float> spatialQuality{0.0f};
    std::atomic<float> overallQuality{0.0f};
    
    //==============================================================================
    void drawMeter(juce::Graphics& g, const juce::String& label,
                   float value, int x, int y, int w, int h)
    {
        // Background
        g.setColour(juce::Colours::darkgrey);
        g.fillRect(x, y, w, h);
        
        // Meter fill
        float fillWidth = w * juce::jlimit(0.0f, 1.0f, value);
        juce::Colour fillColour = value > 0.8f ? juce::Colours::green :
                                  value > 0.6f ? juce::Colours::yellow :
                                  juce::Colours::red;
        g.setColour(fillColour);
        g.fillRect(x, y, (int)fillWidth, h);
        
        // Label
        g.setColour(juce::Colours::white);
        g.setFont(12.0f);
        g.drawText(label + ": " + juce::String(value * 100.0f, 1) + "%",
                   x + 5, y, w - 10, h,
                   juce::Justification::left, true);
    }
};

