/*
  ==============================================================================
    AuroraMaximus DAW - Semantic Timeline View
    Infinite canvas with semantic blocks, emotion visualization, drag-drop concepts.
    Simple interface, maximum power.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <vector>
#include <memory>

//==============================================================================
/**
    Semantic block representation.
*/
struct SemanticBlock
{
    juce::String type; // "intro", "verse", "chorus", etc.
    double startTime;
    double duration;
    juce::Colour emotionColor;
    bool isSelected = false;
};

//==============================================================================
/**
    Semantic timeline view component.
    Simple, clean interface for semantic editing.
*/
class SemanticTimelineView : public juce::Component,
                            public juce::Timer
{
public:
    SemanticTimelineView()
    {
        startTimerHz(30); // Update 30 times per second
    }
    
    ~SemanticTimelineView()
    {
        stopTimer();
    }
    
    //==============================================================================
    void resized() override
    {
        // Layout timeline
    }
    
    void paint(juce::Graphics& g) override
    {
        g.fillAll(juce::Colours::darkgrey);
        
        // Draw timeline
        drawTimeline(g);
        
        // Draw semantic blocks
        for (const auto& block : blocks)
        {
            drawBlock(g, block);
        }
    }
    
    void timerCallback() override
    {
        repaint();
    }
    
    //==============================================================================
    // Block management
    void addBlock(const juce::String& type, double startTime, double duration)
    {
        SemanticBlock block;
        block.type = type;
        block.startTime = startTime;
        block.duration = duration;
        block.emotionColor = getEmotionColor(type);
        blocks.push_back(block);
        repaint();
    }
    
    void removeBlock(int index)
    {
        if (index >= 0 && index < blocks.size())
        {
            blocks.erase(blocks.begin() + index);
            repaint();
        }
    }
    
    //==============================================================================
    // Callbacks
    std::function<void(const SemanticBlock&)> onBlockSelected;
    std::function<void(const SemanticBlock&, double newStartTime)> onBlockMoved;
    
private:
    //==============================================================================
    std::vector<SemanticBlock> blocks;
    double timelineDuration = 180.0; // 3 minutes default
    double pixelsPerSecond = 10.0;
    
    //==============================================================================
    void drawTimeline(juce::Graphics& g)
    {
        // Draw time markers
        g.setColour(juce::Colours::white.withAlpha(0.5f));
        g.setFont(10.0f);
        
        for (int i = 0; i <= timelineDuration; i += 10)
        {
            int x = (int)(i * pixelsPerSecond);
            g.drawLine(x, 0, x, getHeight(), 1.0f);
            g.drawText(juce::String(i) + "s", x + 2, 2, 50, 15,
                      juce::Justification::left, true);
        }
    }
    
    void drawBlock(juce::Graphics& g, const SemanticBlock& block)
    {
        int x = (int)(block.startTime * pixelsPerSecond);
        int width = (int)(block.duration * pixelsPerSecond);
        int y = 30;
        int height = 40;
        
        // Block background
        juce::Colour bgColor = block.isSelected ? 
            block.emotionColor.brighter(0.3f) : 
            block.emotionColor;
        g.setColour(bgColor);
        g.fillRoundedRectangle(x, y, width, height, 5.0f);
        
        // Block border
        g.setColour(block.isSelected ? juce::Colours::white : 
                   block.emotionColor.darker(0.3f));
        g.drawRoundedRectangle(x, y, width, height, 5.0f, 2.0f);
        
        // Block label
        g.setColour(juce::Colours::white);
        g.setFont(12.0f);
        g.drawText(block.type, x + 5, y + 5, width - 10, height - 10,
                  juce::Justification::centred, true);
    }
    
    juce::Colour getEmotionColor(const juce::String& type)
    {
        // Map block type to emotion color
        if (type == "intro") return juce::Colours::blue;
        if (type == "verse") return juce::Colours::green;
        if (type == "chorus") return juce::Colours::red;
        if (type == "bridge") return juce::Colours::yellow;
        if (type == "outro") return juce::Colours::purple;
        return juce::Colours::grey;
    }
};

