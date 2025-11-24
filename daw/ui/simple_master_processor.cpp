/*
  ==============================================================================
    AuroraMaximus DAW - Simple Master Processor UI
    One-click professional mastering with all 9 components.
    Simple interface, maximum quality, fastest processing.
  ==============================================================================
*/

#include <JuceHeader.h>
#include "../processing/automated_production_engine.h"
#include <atomic>

//==============================================================================
/**
    Simple master processor UI component.
    One button for professional results.
*/
class SimpleMasterProcessor : public juce::Component,
                               public juce::Button::Listener,
                               public juce::Timer
{
public:
    SimpleMasterProcessor()
        : processingEngine(std::make_unique<AutomatedProductionEngine>()),
          isProcessing(false),
          progress(0.0f)
    {
        // Master button
        masterButton.setButtonText("Master with All 9 Components");
        masterButton.addListener(this);
        masterButton.setColour(juce::TextButton::buttonColourId, juce::Colours::green);
        addAndMakeVisible(&masterButton);
        
        // Fast master button
        fastMasterButton.setButtonText("Fast Master (<30s)");
        fastMasterButton.addListener(this);
        fastMasterButton.setColour(juce::TextButton::buttonColourId, juce::Colours::blue);
        addAndMakeVisible(&fastMasterButton);
        
        // Platform selector
        platformCombo.addItem("Spotify", 1);
        platformCombo.addItem("Apple Music", 2);
        platformCombo.addItem("YouTube", 3);
        platformCombo.addItem("TikTok", 4);
        platformCombo.addItem("All Platforms", 5);
        platformCombo.setSelectedId(5);
        addAndMakeVisible(&platformCombo);
        
        // Mastering toggle
        masteringToggle.setButtonText("Enable Mastering");
        masteringToggle.setToggleState(true, juce::dontSendNotification);
        addAndMakeVisible(&masteringToggle);
        
        // Progress bar
        progressBar.setPercentageDisplay(false);
        addAndMakeVisible(&progressBar);
        
        // Status label
        statusLabel.setText("Ready", juce::dontSendNotification);
        statusLabel.setJustificationType(juce::Justification::centred);
        addAndMakeVisible(&statusLabel);
        
        // Quality indicators (simple)
        qualityLabel.setText("Quality: --", juce::dontSendNotification);
        qualityLabel.setJustificationType(juce::Justification::centred);
        addAndMakeVisible(&qualityLabel);
        
        startTimer(100); // Update UI every 100ms
    }
    
    ~SimpleMasterProcessor()
    {
        stopTimer();
    }
    
    //==============================================================================
    void resized() override
    {
        auto area = getLocalBounds();
        
        // Master button (large, prominent)
        masterButton.setBounds(area.removeFromTop(60).reduced(10));
        
        // Fast master button
        fastMasterButton.setBounds(area.removeFromTop(40).reduced(10));
        
        // Options row
        auto optionsRow = area.removeFromTop(30).reduced(10);
        platformCombo.setBounds(optionsRow.removeFromLeft(150));
        optionsRow.removeFromLeft(10);
        masteringToggle.setBounds(optionsRow.removeFromLeft(150));
        
        // Progress
        progressBar.setBounds(area.removeFromTop(20).reduced(10));
        
        // Status
        statusLabel.setBounds(area.removeFromTop(25).reduced(10));
        qualityLabel.setBounds(area.removeFromTop(25).reduced(10));
    }
    
    void paint(juce::Graphics& g) override
    {
        g.fillAll(juce::Colours::darkgrey);
    }
    
    //==============================================================================
    void buttonClicked(juce::Button* button) override
    {
        if (button == &masterButton)
        {
            startMastering(false); // Full quality
        }
        else if (button == &fastMasterButton)
        {
            startMastering(true); // Fast mode
        }
    }
    
    void timerCallback() override
    {
        // Update progress
        if (isProcessing.load())
        {
            progressBar.setProgress(progress.load());
            statusLabel.setText("Processing... " + juce::String((int)(progress.load() * 100)) + "%",
                               juce::dontSendNotification);
        }
    }
    
    //==============================================================================
    // Callbacks
    std::function<void(juce::AudioBuffer<float>&, bool)> onMasteringComplete;
    
    void setAudioBuffer(juce::AudioBuffer<float>* buffer) { audioBuffer = buffer; }
    void setSampleRate(double sr) { sampleRate = sr; processingEngine->setSampleRate(sr); }
    
private:
    //==============================================================================
    std::unique_ptr<AutomatedProductionEngine> processingEngine;
    juce::AudioBuffer<float>* audioBuffer = nullptr;
    double sampleRate = 44100.0;
    
    std::atomic<bool> isProcessing;
    std::atomic<float> progress;
    
    // UI components
    juce::TextButton masterButton;
    juce::TextButton fastMasterButton;
    juce::ComboBox platformCombo;
    juce::ToggleButton masteringToggle;
    juce::ProgressBar progressBar;
    juce::Label statusLabel;
    juce::Label qualityLabel;
    
    //==============================================================================
    void startMastering(bool fastMode)
    {
        if (audioBuffer == nullptr || isProcessing.load())
            return;
        
        isProcessing.store(true);
        progress.store(0.0f);
        
        // Get platform
        juce::String platform = "spotify";
        switch (platformCombo.getSelectedId())
        {
            case 1: platform = "spotify"; break;
            case 2: platform = "apple_music"; break;
            case 3: platform = "youtube"; break;
            case 4: platform = "tiktok"; break;
            case 5: platform = "all"; break;
        }
        
        // Process in background thread
        std::thread([this, fastMode, platform]()
        {
            juce::AudioBuffer<float> inputCopy = *audioBuffer;
            
            AutomatedProductionEngine::ProcessingResult result;
            if (fastMode)
            {
                result = processingEngine->processFast(inputCopy);
            }
            else
            {
                result = processingEngine->processToProfessional(
                    inputCopy,
                    "", // genre (auto-detect)
                    platform,
                    masteringToggle.getToggleState()
                );
            }
            
            if (result.success)
            {
                // Update audio buffer on message thread
                juce::MessageManager::callAsync([this, result]()
                {
                    if (audioBuffer != nullptr)
                    {
                        *audioBuffer = result.processedAudio;
                        
                        // Update quality label
                        if (result.qualityReport.isObject())
                        {
                            double lufs = result.qualityReport.getProperty("lufs", -14.0);
                            qualityLabel.setText("Quality: " + juce::String(lufs, 1) + " LUFS",
                                                 juce::dontSendNotification);
                        }
                        
                        // Callback
                        if (onMasteringComplete)
                            onMasteringComplete(*audioBuffer, false);
                    }
                    
                    isProcessing.store(false);
                    progress.store(1.0f);
                    statusLabel.setText("Complete!", juce::dontSendNotification);
                });
            }
            else
            {
                juce::MessageManager::callAsync([this, result]()
                {
                    isProcessing.store(false);
                    statusLabel.setText("Error: " + result.errorMessage,
                                       juce::dontSendNotification);
                });
            }
        }).detach();
    }
};

