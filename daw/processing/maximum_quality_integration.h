/**
 * Maximum Quality Integration Header
 * Integrates maximum enhancement engine into DAW.
 */

#ifndef MAXIMUM_QUALITY_INTEGRATION_H
#define MAXIMUM_QUALITY_INTEGRATION_H

#include <vector>
#include <string>
#include <map>

class CompleteAutomationEngine;

/**
 * Integrate maximum quality processing into automation engine.
 */
void integrateMaximumQuality(CompleteAutomationEngine& automation_engine);

/**
 * Process audio with maximum quality enhancements.
 * 
 * @param audio Input audio samples
 * @param mode Processing mode: "fast", "balanced", "maximum"
 * @return Processed audio
 */
std::vector<float> processWithMaximumQuality(
    const std::vector<float>& audio,
    const std::string& mode = "maximum"
);

/**
 * Get quality metrics for processed audio.
 * 
 * @param original Original audio
 * @param processed Processed audio
 * @return Quality metrics map
 */
std::map<std::string, float> getMaximumQualityMetrics(
    const std::vector<float>& original,
    const std::vector<float>& processed
);

#endif // MAXIMUM_QUALITY_INTEGRATION_H








