/*
  ==============================================================================
    AuroraMaximus DAW - Main Window
    Simple, clean interface focused on maximum quality output.
    Desktop + mobile support.
  ==============================================================================
*/

#include <JuceHeader.h>
#include "../ui/one_click_professional.h"
#include "../ui/quality_meters.h"
#include "../ui/semantic_timeline_view.h"
#include "../ui/ai_council_dashboard.h"
#include "../ui/quantum_preview_panel.h"
#include "../core/audio_engine.h"
#include "../processing/complete_automation_engine.h"

//==============================================================================
/**
    Main DAW window.
    Simple interface, maximum power.
*/
class AuroraMainWindow : public juce::DocumentWindow,
                         public juce::AudioIODeviceCallback
{
public:
    AuroraMainWindow()
        : DocumentWindow("AuroraMaximus DAW",
                       juce::Colours::darkgrey,
                       DocumentWindow::allButtons,
                       true)
    {
        // Initialize audio engine
        audioEngine = std::make_unique<AuroraAudioEngine>();
        
        // Create main content
        contentComponent = std::make_unique<MainContentComponent>(audioEngine.get());
        setContentNonOwned(contentComponent.get(), true);
        
        // Set window size
        setResizable(true, true);
        setUsingNativeTitleBar(true);
        centreWithSize(1200, 800);
        
        // Initialize audio device
        initializeAudio();
    }
    
    ~AuroraMainWindow()
    {
        shutdownAudio();
    }
    
    //==============================================================================
    void closeButtonPressed() override
    {
        juce::JUCEApplication::getInstance()->systemRequestedQuit();
    }
    
    //==============================================================================
    // AudioIODeviceCallback
    void audioDeviceAboutToStart(juce::AudioIODevice* device) override
    {
        audioEngine->audioDeviceAboutToStart(device);
    }
    
    void audioDeviceStopped() override
    {
        audioEngine->audioDeviceStopped();
    }
    
    void audioDeviceIOCallback(const float** inputChannelData,
                              int numInputChannels,
                              float** outputChannelData,
                              int numOutputChannels,
                              int numSamples) override
    {
        audioEngine->audioDeviceIOCallback(inputChannelData, numInputChannels,
                                          outputChannelData, numOutputChannels,
                                          numSamples);
    }
    
private:
    //==============================================================================
    std::unique_ptr<AuroraAudioEngine> audioEngine;
    std::unique_ptr<MainContentComponent> contentComponent;
    std::unique_ptr<juce::AudioDeviceManager> audioDeviceManager;
    
    //==============================================================================
    void initializeAudio()
    {
        audioDeviceManager = std::make_unique<juce::AudioDeviceManager>();
        audioDeviceManager->initialiseWithDefaultDevices(2, 2);
        audioDeviceManager->addAudioCallback(this);
    }
    
    void shutdownAudio()
    {
        if (audioDeviceManager)
        {
            audioDeviceManager->removeAudioCallback(this);
            audioDeviceManager.reset();
        }
    }
    
    //==============================================================================
    // Main content component
    class MainContentComponent : public juce::Component
    {
    public:
        MainContentComponent(AuroraAudioEngine* engine)
            : audioEngine(engine)
        {
            // One-click professional processor (main interface)
            oneClickProcessor = std::make_unique<OneClickProfessional>();
            oneClickProcessor->onProcessingComplete = [this](juce::AudioBuffer<float>& buffer)
            {
                // Update audio buffer
                // (Will connect to audio engine)
            };
            addAndMakeVisible(oneClickProcessor.get());
            
            // Quality meters
            qualityMeters = std::make_unique<QualityMeter>();
            addAndMakeVisible(qualityMeters.get());
        }
        
        void resized() override
        {
            auto area = getLocalBounds();
            
            // One-click processor (top, large)
            oneClickProcessor->setBounds(area.removeFromTop(350));
            
            // Tabbed interface for advanced features
            auto tabsArea = area.removeFromTop(300);
            
            // Semantic timeline (if visible)
            if (semanticTimeline && semanticTimeline->isVisible())
                semanticTimeline->setBounds(tabsArea);
            
            // AI Council (if visible)
            if (aiCouncil && aiCouncil->isVisible())
                aiCouncil->setBounds(tabsArea);
            
            // Quantum Preview (if visible)
            if (quantumPreview && quantumPreview->isVisible())
                quantumPreview->setBounds(tabsArea);
            
            // Quality meters (bottom)
            qualityMeters->setBounds(area);
        }
        
        void paint(juce::Graphics& g) override
        {
            g.fillAll(juce::Colours::darkgrey);
        }
        
    private:
        AuroraAudioEngine* audioEngine;
        std::unique_ptr<OneClickProfessional> oneClickProcessor;
        std::unique_ptr<QualityMeter> qualityMeters;
        std::unique_ptr<SemanticTimelineView> semanticTimeline;
        std::unique_ptr<AICouncilDashboard> aiCouncil;
        std::unique_ptr<QuantumPreviewPanel> quantumPreview;
    };
};

