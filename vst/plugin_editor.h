/*
  ==============================================================================

    This file contains the basic framework code for a JUCE plugin editor.

  ==============================================================================
*/

#pragma once

#include <JuceHeader.h>
#include "plugin_processor.h"
#include <atomic>

//==============================================================================
/**
    Audio processor editor for AuroraMaximus VST plugin.
    Provides UI for controlling plugin parameters and triggering processing.
*/
class AuroraEditor  : public juce::AudioProcessorEditor
{
public:
    AuroraEditor (AuroraProcessor&);
    ~AuroraEditor() override;

    //==============================================================================
    void paint (juce::Graphics&) override;
    void resized() override;

private:
    // This reference is provided as a quick way for your editor to
    // access the processor object that created it.
    AuroraProcessor& audioProcessor;
    
    // Simple spectrogram component
    class SpectrogramComponent : public juce::Component, private juce::Timer
    {
    public:
        explicit SpectrogramComponent (AuroraProcessor& p) : proc (p)
        {
            const int fftOrder = 10; // 1024
            fftSize = 1 << fftOrder;
            image = juce::Image (juce::Image::RGB, 512, 256, true);
            startTimerHz (30);
        }
        ~SpectrogramComponent() override { stopTimer(); }
        void paint (juce::Graphics& g) override
        {
            g.fillAll (juce::Colours::black);
            g.setColour (juce::Colours::white);
            g.drawImageWithin (image, 0, 0, getWidth(), getHeight(), juce::RectanglePlacement::fillDestination);
        }
        void timerCallback() override
        {
            // Pop latest buffer and compute a column of magnitudes (very lightweight approximation)
            juce::AudioBuffer<float> tmp;
            if (proc.getScopeQueue().pop (tmp))
            {
                const float* ch0 = tmp.getReadPointer (0);
                int n = tmp.getNumSamples();
                if (n <= 0)
                    return;
                // Downsample to image height bands
                const int bands = image.getHeight();
                juce::Image::BitmapData bd (image, juce::Image::BitmapData::writeOnly);
                // Scroll left
                image.moveImageSection (0, 0, 1, 0, image.getWidth() - 1, image.getHeight());
                // Write rightmost column
                const int x = image.getWidth() - 1;
                for (int y = 0; y < bands; ++y)
                {
                    // Map y to a window of samples
                    int start = (int) ((float) y / (float) bands * (float) n);
                    int end = (int) ((float) (y + 1) / (float) bands * (float) n);
                    start = juce::jlimit (0, n - 1, start);
                    end = juce::jlimit (start + 1, n, end);
                    float accum = 0.0f;
                    for (int i = start; i < end; ++i) accum += std::abs (ch0[i]);
                    float avg = accum / (float) juce::jmax (1, end - start);
                    avg = juce::jlimit (0.0f, 1.0f, avg);
                    juce::Colour c = juce::Colour::fromHSV (0.66f - 0.66f * avg, 1.0f, avg, 1.0f);
                    bd.setPixelColour (x, bands - 1 - y, c);
                }
            }
            repaint();
        }
    private:
        AuroraProcessor& proc;
        juce::Image image;
        int fftSize = 1024;
    };
    
    // UI Components
    juce::Slider m_mixGainSlider;
    juce::Label m_mixGainLabel;
    juce::Slider m_compRatioSlider;
    juce::Label m_compRatioLabel;
    juce::Slider m_compThresholdSlider;
    juce::Label m_compThresholdLabel;
    
    juce::TextButton m_processButton;
    juce::Label m_statusLabel;
    juce::Label m_peakMeterLabel;
    juce::Label m_rmsMeterLabel;
    juce::Label m_grMeterLabel;
    juce::ComboBox m_presetCombo;
    juce::ComboBox m_deviceCombo;
    juce::TextButton m_captureA { "Capture A" };
    juce::TextButton m_captureB { "Capture B" };
    juce::TextButton m_applyA { "Apply A" };
    juce::TextButton m_applyB { "Apply B" };
    juce::TextButton m_randomX { "Randomize X" };
    juce::TextButton m_exportAbx { "Export ABX CSV" };
    juce::TextButton m_explain { "Explain..." };
    juce::TextButton m_saveState { "Save State" };
    juce::TextButton m_undo { "Undo" };
    juce::TextButton m_redo { "Redo" };
    SpectrogramComponent m_spectrogram;
    
    struct ParamState {
        float mix = 0.0f;
        float ratio = 2.0f;
        float thresh = -12.0f;
    };
    juce::Array<ParamState> m_undoStack;
    juce::Array<ParamState> m_redoStack;
    ParamState getCurrentState() const
    {
        ParamState s;
        s.mix = (float) m_mixGainSlider.getValue();
        s.ratio = (float) m_compRatioSlider.getValue();
        s.thresh = (float) m_compThresholdSlider.getValue();
        return s;
    }
    void applyState(const ParamState& s)
    {
        m_mixGainSlider.setValue (s.mix, juce::sendNotification);
        m_compRatioSlider.setValue (s.ratio, juce::sendNotification);
        m_compThresholdSlider.setValue (s.thresh, juce::sendNotification);
    }
    struct MeterTimer : juce::Timer
    {
        AuroraProcessor& proc;
        juce::Label& peak;
        juce::Label& rms;
        juce::Label& gr;
        MeterTimer (AuroraProcessor& p, juce::Label& pk, juce::Label& rm, juce::Label& grLabel)
            : proc (p), peak (pk), rms (rm), gr (grLabel) {}
        void timerCallback() override
        {
            peak.setText (juce::String (proc.getPeakLevel(), 3), juce::dontSendNotification);
            rms.setText (juce::String (proc.getRmsLevel(), 3), juce::dontSendNotification);
            gr.setText (juce::String (proc.getGrDb(), 2), juce::dontSendNotification);
        }
    } m_meterTimer { audioProcessor, m_peakMeterLabel, m_rmsMeterLabel, m_grMeterLabel };
    
    // Explain Panel Component
    class ExplainPanel : public juce::Component
    {
    public:
        ExplainPanel() 
        {
            setSize(600, 400);
        }
        
        void paint(juce::Graphics& g) override
        {
            g.fillAll(juce::Colour(0xff1a1a1a));
            g.setColour(juce::Colours::white);
            g.setFont(16.0f);
            g.drawText("Explain Panel - Decision Traces", getLocalBounds().removeFromTop(30), 
                      juce::Justification::centred);
        }
        
        void resized() override
        {
            // Layout for explain panel components
        }
        
        void loadDecisionTrace(const juce::var& traceData)
        {
            // Load and display decision trace
            repaint();
        }
        
    private:
        juce::var currentTrace;
    };
    
    std::unique_ptr<ExplainPanel> m_explainPanel;
    bool m_explainPanelVisible { false };
    
    JUCE_DECLARE_NON_COPYABLE_WITH_LEAK_DETECTOR (AuroraEditor)
};

