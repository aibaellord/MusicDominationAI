/*
  ==============================================================================

    This file contains the basic framework code for a JUCE plugin editor.

  ==============================================================================
*/

#include "plugin_processor.h"
#include "plugin_editor.h"

//==============================================================================
AuroraEditor::AuroraEditor (AuroraProcessor& p)
    : AudioProcessorEditor (&p), audioProcessor (p), m_spectrogram (audioProcessor)
{
    // Set plugin window size
    setSize (600, 420);
    
    // Mix Gain
    m_mixGainSlider.setSliderStyle (juce::Slider::RotaryVerticalDrag);
    m_mixGainSlider.setTextBoxStyle (juce::Slider::TextBoxBelow, false, 80, 20);
    m_mixGainSlider.setRange (-3.0, 3.0, 0.1);
    m_mixGainSlider.setValue (0.0);
    addAndMakeVisible (m_mixGainSlider);
    m_mixGainSlider.onValueChange = [this] {
        *audioProcessor.m_mixGainParam = (float) m_mixGainSlider.getValue();
    };
    
    m_mixGainLabel.setText ("Mix Gain", juce::dontSendNotification);
    m_mixGainLabel.attachToComponent (&m_mixGainSlider, false);
    addAndMakeVisible (m_mixGainLabel);
    
    // Compression Ratio
    m_compRatioSlider.setSliderStyle (juce::Slider::RotaryVerticalDrag);
    m_compRatioSlider.setTextBoxStyle (juce::Slider::TextBoxBelow, false, 80, 20);
    m_compRatioSlider.setRange (1.0, 10.0, 0.1);
    m_compRatioSlider.setValue (2.0);
    addAndMakeVisible (m_compRatioSlider);
    m_compRatioSlider.onValueChange = [this] {
        *audioProcessor.m_compRatioParam = (float) m_compRatioSlider.getValue();
    };
    
    m_compRatioLabel.setText ("Comp Ratio", juce::dontSendNotification);
    m_compRatioLabel.attachToComponent (&m_compRatioSlider, false);
    addAndMakeVisible (m_compRatioLabel);
    
    // Compression Threshold
    m_compThresholdSlider.setSliderStyle (juce::Slider::RotaryVerticalDrag);
    m_compThresholdSlider.setTextBoxStyle (juce::Slider::TextBoxBelow, false, 80, 20);
    m_compThresholdSlider.setRange (-24.0, 0.0, 0.1);
    m_compThresholdSlider.setValue (-12.0);
    addAndMakeVisible (m_compThresholdSlider);
    m_compThresholdSlider.onValueChange = [this] {
        *audioProcessor.m_compThresholdParam = (float) m_compThresholdSlider.getValue();
    };
    
    m_compThresholdLabel.setText ("Comp Threshold", juce::dontSendNotification);
    m_compThresholdLabel.attachToComponent (&m_compThresholdSlider, false);
    addAndMakeVisible (m_compThresholdLabel);
    
    // Process Button
    m_processButton.setButtonText ("Process with AI");
    m_processButton.onClick = [this] {
        audioProcessor.triggerProcessing();
        m_statusLabel.setText ("Processing...", juce::dontSendNotification);
    };
    addAndMakeVisible (m_processButton);
    
    // Status Label
    m_statusLabel.setText ("Ready", juce::dontSendNotification);
    m_statusLabel.setJustificationType (juce::Justification::centred);
    addAndMakeVisible (m_statusLabel);

    // Meters
    m_peakMeterLabel.setText ("Peak: 0.000", juce::dontSendNotification);
    m_peakMeterLabel.setJustificationType (juce::Justification::centred);
    addAndMakeVisible (m_peakMeterLabel);
    m_rmsMeterLabel.setText ("RMS: 0.000", juce::dontSendNotification);
    m_rmsMeterLabel.setJustificationType (juce::Justification::centred);
    addAndMakeVisible (m_rmsMeterLabel);
    m_grMeterLabel.setText ("GR dB: 0.00", juce::dontSendNotification);
    m_grMeterLabel.setJustificationType (juce::Justification::centred);
    addAndMakeVisible (m_grMeterLabel);

    // AB/X controls
    addAndMakeVisible (m_captureA);
    m_captureA.onClick = [this] {
        audioProcessor.captureSnapshotA();
    };
    addAndMakeVisible (m_captureB);
    m_captureB.onClick = [this] {
        audioProcessor.captureSnapshotB();
    };
    addAndMakeVisible (m_applyA);
    m_applyA.onClick = [this] {
        audioProcessor.applySnapshotA();
    };
    addAndMakeVisible (m_applyB);
    m_applyB.onClick = [this] {
        audioProcessor.applySnapshotB();
    };
    addAndMakeVisible (m_randomX);
    m_randomX.onClick = [this] {
        (void) audioProcessor.randomizeX();
    };
    addAndMakeVisible (m_exportAbx);
    m_exportAbx.onClick = [this] {
        juce::FileChooser chooser ("Save ABX CSV", juce::File::getSpecialLocation (juce::File::userDocumentsDirectory), "*.csv");
        if (chooser.browseForFileToSave (true))
        {
            auto file = chooser.getResult();
            const bool needHeader = (! file.existsAsFile()) || file.getSize() == 0;
            auto now = juce::Time::getCurrentTime().toISO8601 (true);
            const int isXA = audioProcessor.getLastXIsA() ? 1 : 0;
            auto preset = m_presetCombo.getText();
            auto device = m_deviceCombo.getText();
            auto line = juce::String::formatted ("%s,%d,%s,%s,%.3f,%.3f,%.2f\n",
                                                 now.toRawUTF8(), isXA,
                                                 preset.toRawUTF8(), device.toRawUTF8(),
                                                 (double) audioProcessor.getPeakLevel(),
                                                 (double) audioProcessor.getRmsLevel(),
                                                 (double) audioProcessor.getGrDb());
            if (needHeader)
                file.appendText ("timestamp,is_x_a,preset,device,peak,rms,gr_db\n");
            file.appendText (line);
        }
    };
    // Initialize Explain Panel
    m_explainPanel = std::make_unique<ExplainPanel>();
    m_explainPanel->setVisible(false);
    addChildComponent(m_explainPanel.get());
    
    addAndMakeVisible (m_explain);
    m_explain.onClick = [this] {
        // Toggle explain panel visibility
        m_explainPanelVisible = !m_explainPanelVisible;
        m_explainPanel->setVisible(m_explainPanelVisible);
        
        if (m_explainPanelVisible)
        {
            // Try to load decision trace from processor
            auto traceData = audioProcessor.getDecisionTrace();
            if (traceData.isObject())
            {
                m_explainPanel->loadDecisionTrace(traceData);
            }
            else
            {
                // Fallback to file chooser
                juce::FileChooser chooser ("Open Explain Trace (JSON)", juce::File(), "*.json");
                if (chooser.browseForFileToOpen())
                {
                    auto file = chooser.getResult();
                    auto text = file.loadFileAsString();
                    juce::var root = juce::JSON::parse (text);
                    m_explainPanel->loadDecisionTrace(root);
                }
            }
        }
        resized(); // Update layout
    };
    addAndMakeVisible (m_saveState);
    m_saveState.onClick = [this] {
        m_undoStack.add (getCurrentState());
        m_redoStack.clearQuick();
    };
    addAndMakeVisible (m_undo);
    m_undo.onClick = [this] {
        if (m_undoStack.isEmpty()) return;
        auto current = getCurrentState();
        auto last = m_undoStack.removeAndReturn (m_undoStack.size() - 1);
        m_redoStack.add (current);
        applyState (last);
    };
    addAndMakeVisible (m_redo);
    m_redo.onClick = [this] {
        if (m_redoStack.isEmpty()) return;
        auto current = getCurrentState();
        auto next = m_redoStack.removeAndReturn (m_redoStack.size() - 1);
        m_undoStack.add (current);
        applyState (next);
    };

    // Preset and device selectors
    m_presetCombo.setTextWhenNothingSelected ("Preset");
    addAndMakeVisible (m_presetCombo);
    m_deviceCombo.setTextWhenNothingSelected ("Device");
    addAndMakeVisible (m_deviceCombo);

    // Populate presets (best-effort; UI-thread only)
    {
        juce::File presetsFile ("/Volumes/SSD320/MusicDominationAI/configs/presets_bank.json");
        if (presetsFile.existsAsFile())
        {
            auto jsonText = presetsFile.loadFileAsString();
            juce::var root = juce::JSON::parse (jsonText);
            if (root.isObject())
            {
                auto* presets = root.getProperty ("presets", juce::var()).getArray();
                if (presets != nullptr)
                {
                    int itemId = 1;
                    for (const auto& p : *presets)
                    {
                        auto name = p.getProperty ("name", juce::String());
                        if (name.isString())
                            m_presetCombo.addItem (name.toString(), itemId++);
                    }
                    m_presetCombo.onChange = [this, presets] {
                        const int sel = m_presetCombo.getSelectedItemIndex();
                        if (sel >= 0 && sel < presets->size())
                        {
                            const auto& p = presets->getReference (sel);
                            auto cfg = p.getProperty ("config", juce::var());
                            if (cfg.isObject())
                            {
                                auto setParam = [this](const char* id, float v) {
                                    if (juce::String (id) == "mixGain") {
                                        m_mixGainSlider.setValue (v, juce::sendNotification);
                                    } else if (juce::String (id) == "compRatio") {
                                        m_compRatioSlider.setValue (v, juce::sendNotification);
                                    } else if (juce::String (id) == "compThreshold") {
                                        m_compThresholdSlider.setValue (v, juce::sendNotification);
                                    }
                                };
                                if (cfg.hasProperty ("mix_gain"))      setParam ("mixGain", (float) cfg.getProperty ("mix_gain", 0.0));
                                if (cfg.hasProperty ("comp_ratio"))    setParam ("compRatio", (float) cfg.getProperty ("comp_ratio", 2.0));
                                if (cfg.hasProperty ("comp_threshold"))setParam ("compThreshold", (float) cfg.getProperty ("comp_threshold", -12.0));
                            }
                        }
                    };
                }
            }
        }
    }

    // Populate device profiles
    {
        juce::File devicesFile ("/Volumes/SSD320/MusicDominationAI/configs/device_profiles.json");
        if (devicesFile.existsAsFile())
        {
            auto jsonText = devicesFile.loadFileAsString();
            juce::var root = juce::JSON::parse (jsonText);
            if (root.isObject())
            {
                auto profiles = root.getProperty ("profiles", juce::var());
                if (profiles.isObject())
                {
                    int itemId = 1;
                    for (auto& key : profiles.getDynamicObject()->getProperties().getAllKeys())
                    {
                        m_deviceCombo.addItem (key, itemId++);
                    }
                }
            }
        }
    }

    // UI refresh for meters
    m_meterTimer.startTimerHz (30);
    // Spectrogram
    addAndMakeVisible (m_spectrogram);
}

AuroraEditor::~AuroraEditor()
{
}

//==============================================================================
void AuroraEditor::paint (juce::Graphics& g)
{
    g.fillAll (juce::Colours::darkgrey);
    
    g.setColour (juce::Colours::white);
    g.setFont (20.0f);
    g.drawFittedText ("AuroraMaximus", getLocalBounds().removeFromTop (30),
                      juce::Justification::centred, 1);
}

void AuroraEditor::resized()
{
    auto area = getLocalBounds().reduced (10);
    area.removeFromTop (40);  // Title area
    
    // Arrange sliders in a row
    auto sliderArea = area.removeFromTop (120);
    m_mixGainSlider.setBounds (sliderArea.removeFromLeft (120));
    m_compRatioSlider.setBounds (sliderArea.removeFromLeft (120));
    m_compThresholdSlider.setBounds (sliderArea.removeFromLeft (120));
    
    // Process button and status
    auto buttonArea = area.removeFromTop (50);
    m_processButton.setBounds (buttonArea.removeFromLeft (150));
    m_statusLabel.setBounds (buttonArea);

    // Meter area
    auto meterArea = area.removeFromTop (40);
    m_peakMeterLabel.setBounds (meterArea.removeFromLeft (120));
    m_rmsMeterLabel.setBounds (meterArea.removeFromLeft (120));
    m_grMeterLabel.setBounds (meterArea.removeFromLeft (120));

    // Preset / Device selectors
    auto selectorArea = area.removeFromTop (30);
    m_presetCombo.setBounds (selectorArea.removeFromLeft (200));
    m_deviceCombo.setBounds (selectorArea.removeFromLeft (200));

    // AB/X buttons
    auto abxArea = area.removeFromTop (30);
    m_captureA.setBounds (abxArea.removeFromLeft (100));
    m_captureB.setBounds (abxArea.removeFromLeft (100));
    m_applyA.setBounds (abxArea.removeFromLeft (100));
    m_applyB.setBounds (abxArea.removeFromLeft (100));
    m_randomX.setBounds (abxArea.removeFromLeft (120));
    m_exportAbx.setBounds (abxArea.removeFromLeft (140));
    m_explain.setBounds (abxArea.removeFromLeft (120));
    auto undoArea = area.removeFromTop (30);
    m_saveState.setBounds (undoArea.removeFromLeft (120));
    m_undo.setBounds (undoArea.removeFromLeft (100));
    m_redo.setBounds (undoArea.removeFromLeft (100));

    // Explain panel (overlay when visible)
    if (m_explainPanelVisible && m_explainPanel != nullptr)
    {
        m_explainPanel->setBounds(getLocalBounds());
        m_explainPanel->toFront(false);
    }
    
    // Spectrogram occupies remaining area (if explain panel not visible)
    if (!m_explainPanelVisible)
    {
        m_spectrogram.setBounds (area);
    }
}

