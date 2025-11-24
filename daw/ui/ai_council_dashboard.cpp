/*
  ==============================================================================
    AuroraMaximus DAW - AI Council Dashboard
    Multi-agent visualization, debate display, voting system, explainable decisions.
    Simple interface showing AI recommendations.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <vector>
#include <memory>

//==============================================================================
/**
    AI agent vote representation.
*/
struct AgentVote
{
    juce::String agentName;
    juce::String decision; // "approve", "reject", "modify"
    float confidence;
    juce::String reasoning;
    float weight;
};

//==============================================================================
/**
    AI Council Dashboard component.
    Simple visualization of AI agent recommendations.
*/
class AICouncilDashboard : public juce::Component,
                           public juce::Timer
{
public:
    AICouncilDashboard()
    {
        startTimerHz(10); // Update 10 times per second
    }
    
    ~AICouncilDashboard()
    {
        stopTimer();
    }
    
    //==============================================================================
    void resized() override
    {
        // Layout agents
    }
    
    void paint(juce::Graphics& g) override
    {
        g.fillAll(juce::Colours::darkgrey);
        
        // Draw agent votes
        int y = 10;
        for (const auto& vote : votes)
        {
            drawAgentVote(g, vote, y);
            y += 60;
        }
        
        // Draw consensus
        drawConsensus(g, y);
    }
    
    void timerCallback() override
    {
        repaint();
    }
    
    //==============================================================================
    // Vote management
    void addVote(const AgentVote& vote)
    {
        votes.push_back(vote);
        repaint();
    }
    
    void clearVotes()
    {
        votes.clear();
        repaint();
    }
    
    //==============================================================================
    // Callbacks
    std::function<void(const juce::String& recommendation)> onRecommendationSelected;
    
private:
    //==============================================================================
    std::vector<AgentVote> votes;
    juce::String consensusRecommendation;
    
    //==============================================================================
    void drawAgentVote(juce::Graphics& g, const AgentVote& vote, int y)
    {
        // Agent name
        g.setColour(juce::Colours::white);
        g.setFont(14.0f);
        g.drawText(vote.agentName, 10, y, 150, 20,
                  juce::Justification::left, true);
        
        // Decision
        juce::Colour decisionColor = vote.decision == "approve" ? juce::Colours::green :
                                     vote.decision == "reject" ? juce::Colours::red :
                                     juce::Colours::yellow;
        g.setColour(decisionColor);
        g.fillRoundedRectangle(170, y, 100, 20, 5.0f);
        g.setColour(juce::Colours::white);
        g.drawText(vote.decision, 170, y, 100, 20,
                  juce::Justification::centred, true);
        
        // Confidence bar
        g.setColour(juce::Colours::white.withAlpha(0.3f));
        g.fillRect(280, y, 200, 20);
        g.setColour(decisionColor);
        g.fillRect(280, y, (int)(200 * vote.confidence), 20);
        
        // Reasoning
        g.setColour(juce::Colours::white.withAlpha(0.7f));
        g.setFont(11.0f);
        g.drawText(vote.reasoning, 10, y + 25, getWidth() - 20, 30,
                  juce::Justification::left, true);
    }
    
    void drawConsensus(juce::Graphics& g, int y)
    {
        // Consensus recommendation
        g.setColour(juce::Colours::cyan);
        g.setFont(16.0f);
        g.drawText("Consensus: " + consensusRecommendation, 10, y, getWidth() - 20, 30,
                  juce::Justification::centred, true);
    }
};

