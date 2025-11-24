/**
 * Maximum Quality Integration for DAW
 * Integrates all 23 maximum enhancements into the DAW processing pipeline.
 */

#include "maximum_quality_integration.h"
#include "complete_automation_engine.h"
#include "../core/sound_quality_bridge.h"
#include <pybind11/embed.h>
#include <pybind11/numpy.h>
#include <memory>
#include <vector>

namespace py = pybind11;

class MaximumQualityProcessor {
public:
    MaximumQualityProcessor() {
        // Initialize Python interpreter if not already
        if (!Py_IsInitialized()) {
            py::initialize_interpreter();
        }
        
        // Import maximum enhancement engine
        py::module_ max_engine = py::module_::import("dsp.sound_quality.maximum_enhancement_engine");
        max_engine_class = max_engine.attr("MaximumEnhancementEngine");
        
        // Create engine instance
        engine = max_engine_class(44100, true);  // sr=44100, enable_all=True
    }
    
    ~MaximumQualityProcessor() {
        engine = py::object();
    }
    
    std::vector<float> process(
        const std::vector<float>& audio,
        const std::string& mode = "maximum"
    ) {
        // Convert to numpy array
        py::array_t<float> audio_array(audio.size());
        auto audio_buffer = audio_array.mutable_unchecked<1>();
        for (size_t i = 0; i < audio.size(); ++i) {
            audio_buffer(i) = audio[i];
        }
        
        // Process with maximum enhancement engine
        py::tuple result = engine.attr("process_maximum_quality")(
            audio_array,
            py::arg("mode") = mode
        );
        
        // Extract processed audio
        py::array_t<float> processed = result[0].cast<py::array_t<float>>();
        
        // Convert back to vector
        std::vector<float> output(processed.size());
        auto processed_buffer = processed.unchecked<1>();
        for (size_t i = 0; i < processed.size(); ++i) {
            output[i] = processed_buffer(i);
        }
        
        return output;
    }
    
    std::map<std::string, float> getQualityMetrics(
        const std::vector<float>& original,
        const std::vector<float>& processed
    ) {
        // Convert to numpy arrays
        py::array_t<float> orig_array(original.size());
        py::array_t<float> proc_array(processed.size());
        
        auto orig_buffer = orig_array.mutable_unchecked<1>();
        auto proc_buffer = proc_array.mutable_unchecked<1>();
        
        for (size_t i = 0; i < original.size(); ++i) {
            orig_buffer(i) = original[i];
        }
        for (size_t i = 0; i < processed.size(); ++i) {
            proc_buffer(i) = processed[i];
        }
        
        // Get metrics from engine
        py::dict metrics = engine.attr("_calculate_final_metrics")(
            orig_array, proc_array
        ).cast<py::dict>();
        
        // Convert to map
        std::map<std::string, float> result;
        for (auto item : metrics) {
            std::string key = item.first.cast<std::string>();
            float value = item.second.cast<float>();
            result[key] = value;
        }
        
        return result;
    }

private:
    py::object max_engine_class;
    py::object engine;
};

// Integration with Complete Automation Engine
void integrateMaximumQuality(CompleteAutomationEngine& automation_engine) {
    static MaximumQualityProcessor max_processor;
    
    // Add maximum quality processing step
    automation_engine.addProcessingStep(
        "maximum_quality",
        [&max_processor](const std::vector<float>& audio) {
            return max_processor.process(audio, "maximum");
        }
    );
}

// Standalone maximum quality processing
std::vector<float> processWithMaximumQuality(
    const std::vector<float>& audio,
    const std::string& mode
) {
    static MaximumQualityProcessor processor;
    return processor.process(audio, mode);
}

// Get quality metrics
std::map<std::string, float> getMaximumQualityMetrics(
    const std::vector<float>& original,
    const std::vector<float>& processed
) {
    static MaximumQualityProcessor processor;
    return processor.getQualityMetrics(original, processed);
}








