/*
  ==============================================================================
    AuroraMaximus DAW - One-Click Professional Processor
    Single button to transform ANY input to professional quality.
    Maximum automation, maximum quality, fastest processing.
  ==============================================================================
*/

#include <JuceHeader.h>
#include "../processing/complete_automation_engine.h"
#include <atomic>
#include <memory>

//==============================================================================
/**
    One-click professional processor UI.
    Simplest possible interface for maximum quality output.
*/
class OneClickProfessional : public juce::Component,
                             public juce::Button::Listener,
                             public juce::Timer
{
public:
    OneClickProfessional()
        : automationEngine(std::make_unique<CompleteAutomationEngine>()),
          isProcessing(false),
          progress(0.0f)
    {
        // Main process button (large, prominent)
        processButton.setButtonText("Transform to Professional");
        processButton.addListener(this);
        processButton.setColour(juce::TextButton::buttonColourId, juce::Colours::green);
        processButton.setColour(juce::TextButton::textColourOffId, juce::Colours::white);
        addAndMakeVisible(&processButton);
        
        // Fast process button
        fastProcessButton.setButtonText("Fast Process (<30s)");
        fastProcessButton.addListener(this);
        fastProcessButton.setColour(juce::TextButton::buttonColourId, juce::Colours::blue);
        addAndMakeVisible(&fastProcessButton);
        
        // Platform selector (simple)
        platformLabel.setText("Platform:", juce::dontSendNotification);
        platformLabel.attachToComponent(&platformCombo, true);
        platformCombo.addItem("Spotify", 1);
        platformCombo.addItem("Apple Music", 2);
        platformCombo.addItem("YouTube", 3);
        platformCombo.addItem("TikTok", 4);
        platformCombo.addItem("All Platforms", 5);
        platformCombo.setSelectedId(5);
        addAndMakeVisible(&platformCombo);
        
        // Mastering toggle (optional)
        masteringToggle.setButtonText("Enable Mastering");
        masteringToggle.setToggleState(true, juce::dontSendNotification);
        addAndMakeVisible(&masteringToggle);
        
        // Progress
        progressBar.setPercentageDisplay(false);
        addAndMakeVisible(&progressBar);
        
        // Status
        statusLabel.setText("Ready - Drop any audio file", juce::dontSendNotification);
        statusLabel.setJustificationType(juce::Justification::centred);
        addAndMakeVisible(&statusLabel);
        
        // Quality improvement display
        qualityLabel.setText("Quality: --", juce::dontSendNotification);
        qualityLabel.setJustificationType(juce::Justification::centred);
        addAndMakeVisible(&qualityLabel);
        
        startTimer(100);
    }
    
    ~OneClickProfessional()
    {
        stopTimer();
    }
    
    //==============================================================================
    void resized() override
    {
        auto area = getLocalBounds();
        
        // Main button (large)
        processButton.setBounds(area.removeFromTop(80).reduced(20));
        
        // Fast button
        fastProcessButton.setBounds(area.removeFromTop(50).reduced(20));
        
        // Options
        auto optionsArea = area.removeFromTop(40).reduced(20);
        platformLabel.setBounds(optionsArea.removeFromLeft(80));
        platformCombo.setBounds(optionsArea.removeFromLeft(150));
        optionsArea.removeFromLeft(20);
        masteringToggle.setBounds(optionsArea.removeFromLeft(150));
        
        // Progress
        progressBar.setBounds(area.removeFromTop(25).reduced(20));
        
        // Status
        statusLabel.setBounds(area.removeFromTop(30).reduced(20));
        qualityLabel.setBounds(area.removeFromTop(30).reduced(20));
    }
    
    void paint(juce::Graphics& g) override
    {
        g.fillAll(juce::Colours::darkgrey);
    }
    
    //==============================================================================
    void buttonClicked(juce::Button* button) override
    {
        if (button == &processButton)
        {
            startProcessing(false); // Full quality
        }
        else if (button == &fastProcessButton)
        {
            startProcessing(true); // Fast mode
        }
    }
    
    void timerCallback() override
    {
        if (isProcessing.load())
        {
            progressBar.setProgress(progress.load());
        }
    }
    
    //==============================================================================
    // Callbacks
    std::function<void(juce::AudioBuffer<float>&)> onProcessingComplete;
    
    void setAudioBuffer(juce::AudioBuffer<float>* buffer) { audioBuffer = buffer; }
    
private:
    //==============================================================================
    std::unique_ptr<CompleteAutomationEngine> automationEngine;
    juce::AudioBuffer<float>* audioBuffer = nullptr;
    
    std::atomic<bool> isProcessing;
    std::atomic<float> progress;
    
    // UI
    juce::TextButton processButton;
    juce::TextButton fastProcessButton;
    juce::Label platformLabel;
    juce::ComboBox platformCombo;
    juce::ToggleButton masteringToggle;
    juce::ProgressBar progressBar;
    juce::Label statusLabel;
    juce::Label qualityLabel;
    
    //==============================================================================
    void startProcessing(bool fastMode)
    {
        if (audioBuffer == nullptr || isProcessing.load())
            return;
        
        isProcessing.store(true);
        progress.store(0.0f);
        statusLabel.setText("Processing...", juce::dontSendNotification);
        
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
        
        // Process in background
        std::thread([this, fastMode, platform]()
        {
            juce::AudioBuffer<float> inputCopy = *audioBuffer;
            
            CompleteAutomationEngine::AutomationResult result;
            if (fastMode)
            {
                result = automationEngine->transformFast(inputCopy);
            }
            else
            {
                result = automationEngine->transformToProfessional(
                    inputCopy,
                    "", // genre (auto-detect)
                    platform,
                    masteringToggle.getToggleState()
                );
            }
            
            if (result.success)
            {
                juce::MessageManager::callAsync([this, result]()
                {
                    if (audioBuffer != nullptr)
                    {
                        *audioBuffer = result.processedAudio;
                        
                        // Update quality label
                        qualityLabel.setText(
                            "Quality Improvement: +" + juce::String(result.qualityImprovement) +
                            " | Time: " + juce::String(result.processingTimeSeconds, 1) + "s",
                            juce::dontSendNotification
                        );
                        
                        // Callback
                        if (onProcessingComplete)
                            onProcessingComplete(*audioBuffer);
                    }
                    
                    isProcessing.store(false);
                    progress.store(1.0f);
                    statusLabel.setText("Complete! Professional quality achieved.",
                                       juce::dontSendNotification);
                });
            }
            else
            {
                juce::MessageManager::callAsync([this]()
                {
                    isProcessing.store(false);
                    statusLabel.setText("Error during processing.",
                                       juce::dontSendNotification);
                });
            }
        }).detach();
    }
};

