/*
  ==============================================================================
    AuroraMaximus DAW - Quantum Preview Panel
    Generate 100+ variations instantly, visual comparison, AI ranking, one-click apply.
    Simple grid interface for maximum speed.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <vector>
#include <memory>

//==============================================================================
/**
    Preview variation representation.
*/
struct PreviewVariation
{
    juce::String id;
    juce::AudioBuffer<float> audio;
    float qualityScore;
    int rank;
    bool isSelected = false;
};

//==============================================================================
/**
    Quantum Preview Panel component.
    Simple grid showing variations with quality scores.
*/
class QuantumPreviewPanel : public juce::Component,
                           public juce::Button::Listener
{
public:
    QuantumPreviewPanel()
    {
        // Generate button
        generateButton.setButtonText("Generate Variations");
        generateButton.addListener(this);
        generateButton.setColour(juce::TextButton::buttonColourId, juce::Colours::green);
        addAndMakeVisible(&generateButton);
        
        // Apply best button
        applyBestButton.setButtonText("Apply Best");
        applyBestButton.addListener(this);
        applyBestButton.setColour(juce::TextButton::buttonColourId, juce::Colours::blue);
        addAndMakeVisible(&applyBestButton);
    }
    
    //==============================================================================
    void resized() override
    {
        auto area = getLocalBounds();
        
        // Buttons
        generateButton.setBounds(area.removeFromTop(40).reduced(10));
        applyBestButton.setBounds(area.removeFromTop(40).reduced(10));
        
        // Grid area
        gridArea = area.reduced(10);
    }
    
    void paint(juce::Graphics& g) override
    {
        g.fillAll(juce::Colours::darkgrey);
        
        // Draw variation grid
        drawVariationGrid(g);
    }
    
    //==============================================================================
    void buttonClicked(juce::Button* button) override
    {
        if (button == &generateButton)
        {
            generateVariations();
        }
        else if (button == &applyBestButton)
        {
            applyBestVariation();
        }
    }
    
    //==============================================================================
    // Variation management
    void generateVariations()
    {
        // Generate 100+ variations
        // (Will connect to Python backend)
        
        variations.clear();
        
        // Create placeholder variations
        for (int i = 0; i < 12; ++i) // Show 12 in grid
        {
            PreviewVariation var;
            var.id = "variation_" + juce::String(i);
            var.qualityScore = 0.5f + (i * 0.04f); // Simulated scores
            var.rank = i + 1;
            variations.push_back(var);
        }
        
        // Sort by quality
        std::sort(variations.begin(), variations.end(),
                 [](const PreviewVariation& a, const PreviewVariation& b)
                 {
                     return a.qualityScore > b.qualityScore;
                 });
        
        repaint();
    }
    
    void applyBestVariation()
    {
        if (!variations.empty())
        {
            if (onVariationSelected)
                onVariationSelected(variations[0]);
        }
    }
    
    //==============================================================================
    // Callbacks
    std::function<void(const PreviewVariation&)> onVariationSelected;
    
    void setAudioBuffer(juce::AudioBuffer<float>* buffer) { audioBuffer = buffer; }
    
private:
    //==============================================================================
    std::vector<PreviewVariation> variations;
    juce::Rectangle<int> gridArea;
    juce::AudioBuffer<float>* audioBuffer = nullptr;
    
    juce::TextButton generateButton;
    juce::TextButton applyBestButton;
    
    //==============================================================================
    void drawVariationGrid(juce::Graphics& g)
    {
        if (variations.empty())
            return;
        
        // Calculate grid layout (3x4)
        int cols = 3;
        int rows = 4;
        int cellWidth = gridArea.getWidth() / cols;
        int cellHeight = gridArea.getHeight() / rows;
        
        for (size_t i = 0; i < variations.size() && i < 12; ++i)
        {
            int col = i % cols;
            int row = i / cols;
            int x = gridArea.getX() + col * cellWidth;
            int y = gridArea.getY() + row * cellHeight;
            
            drawVariationCell(g, variations[i], x, y, cellWidth - 5, cellHeight - 5);
        }
    }
    
    void drawVariationCell(juce::Graphics& g, const PreviewVariation& var,
                          int x, int y, int w, int h)
    {
        // Background
        juce::Colour bgColor = var.isSelected ? juce::Colours::cyan :
                              var.rank <= 3 ? juce::Colours::green.withAlpha(0.3f) :
                              juce::Colours::darkgrey;
        g.setColour(bgColor);
        g.fillRoundedRectangle(x, y, w, h, 5.0f);
        
        // Border
        g.setColour(var.isSelected ? juce::Colours::white :
                   juce::Colours::white.withAlpha(0.5f));
        g.drawRoundedRectangle(x, y, w, h, 5.0f, 2.0f);
        
        // Rank
        g.setColour(juce::Colours::white);
        g.setFont(14.0f);
        g.drawText("#" + juce::String(var.rank), x + 5, y + 5, w - 10, 20,
                  juce::Justification::left, true);
        
        // Quality score
        g.setFont(12.0f);
        g.drawText(juce::String(var.qualityScore * 100.0f, 1) + "%", x + 5, y + 25, w - 10, 20,
                  juce::Justification::left, true);
    }
};

