/*
  ==============================================================================

    Plugin entry point for AuroraMaximus VST plugin.

  ==============================================================================
*/

#include "plugin_processor.h"
#include "plugin_editor.h"

//==============================================================================
// This creates new instances of the plugin..
juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter()
{
    return new AuroraProcessor();
}

