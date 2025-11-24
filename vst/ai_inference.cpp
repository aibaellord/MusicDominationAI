/*
 * Real-Time AI Inference in VST Plugin
 * ONNX Runtime integration for low-latency model inference
 */

#pragma once

#include <JuceHeader.h>
#include <vector>
#include <memory>

#ifdef ONNX_RUNTIME_AVAILABLE
#include <onnxruntime_cxx_api.h>
#endif

//==============================================================================
/**
    Real-time AI inference engine for VST plugin.
    Uses ONNX Runtime for cross-platform inference.
*/
class AIInferenceEngine
{
public:
    AIInferenceEngine();
    ~AIInferenceEngine();
    
    // Load ONNX model
    bool loadModel(const juce::String& modelPath);
    
    // Run inference (real-time safe)
    bool infer(const float* input, int inputSize, float* output, int outputSize);
    
    // Get latency statistics
    struct LatencyStats {
        double avgLatencyMs = 0.0;
        double p95LatencyMs = 0.0;
        double p99LatencyMs = 0.0;
    };
    LatencyStats getLatencyStats() const { return latencyStats; }
    
    // Check if model is loaded
    bool isModelLoaded() const { return modelLoaded; }
    
private:
    bool modelLoaded = false;
    LatencyStats latencyStats;
    
#ifdef ONNX_RUNTIME_AVAILABLE
    std::unique_ptr<Ort::Session> session;
    Ort::Env env;
    Ort::SessionOptions sessionOptions;
    Ort::AllocatorWithDefaultOptions allocator;
    
    std::vector<const char*> inputNames;
    std::vector<const char*> outputNames;
    std::vector<Ort::Value> inputTensors;
    std::vector<Ort::Value> outputTensors;
#endif
    
    JUCE_DECLARE_NON_COPYABLE_WITH_LEAK_DETECTOR (AIInferenceEngine)
};

//==============================================================================
// Implementation

AIInferenceEngine::AIInferenceEngine()
#ifdef ONNX_RUNTIME_AVAILABLE
    : env(ORT_LOGGING_LEVEL_WARNING, "AuroraMaximus"),
      sessionOptions()
{
    // Configure session options for real-time use
    sessionOptions.SetIntraOpNumThreads(1);  // Single thread for RT safety
    sessionOptions.SetGraphOptimizationLevel(GraphOptimizationLevel::ORT_ENABLE_BASIC);
    sessionOptions.EnableCpuMemArena(false);  // Disable for RT safety
}
#else
{
}
#endif

AIInferenceEngine::~AIInferenceEngine()
{
}

bool AIInferenceEngine::loadModel(const juce::String& modelPath)
{
#ifdef ONNX_RUNTIME_AVAILABLE
    try {
        // Load ONNX model
        session = std::make_unique<Ort::Session>(
            env,
            modelPath.toRawUTF8(),
            sessionOptions
        );
        
        // Get input/output names
        Ort::AllocatorWithDefaultOptions allocator;
        size_t numInputNodes = session->GetInputCount();
        size_t numOutputNodes = session->GetOutputCount();
        
        inputNames.clear();
        outputNames.clear();
        
        for (size_t i = 0; i < numInputNodes; i++) {
            char* inputName = session->GetInputName(i, allocator);
            inputNames.push_back(inputName);
        }
        
        for (size_t i = 0; i < numOutputNodes; i++) {
            char* outputName = session->GetOutputName(i, allocator);
            outputNames.push_back(outputName);
        }
        
        modelLoaded = true;
        return true;
    }
    catch (const std::exception& e) {
        DBG("Error loading ONNX model: " << e.what());
        modelLoaded = false;
        return false;
    }
#else
    DBG("ONNX Runtime not available");
    return false;
#endif
}

bool AIInferenceEngine::infer(const float* input, int inputSize, float* output, int outputSize)
{
#ifdef ONNX_RUNTIME_AVAILABLE
    if (!modelLoaded || !session) {
        return false;
    }
    
    try {
        // Create input tensor
        std::vector<int64_t> inputShape = {1, inputSize};  // Batch size 1
        Ort::Value inputTensor = Ort::Value::CreateTensor<float>(
            allocator.GetInfo(),
            const_cast<float*>(input),
            inputSize,
            inputShape.data(),
            inputShape.size()
        );
        
        // Run inference
        auto startTime = std::chrono::high_resolution_clock::now();
        
        auto outputTensors = session->Run(
            Ort::RunOptions{nullptr},
            inputNames.data(),
            &inputTensor,
            1,
            outputNames.data(),
            1
        );
        
        auto endTime = std::chrono::high_resolution_clock::now();
        auto latency = std::chrono::duration_cast<std::chrono::microseconds>(
            endTime - startTime
        ).count() / 1000.0;  // Convert to milliseconds
        
        // Update latency stats (simplified - would use proper statistics in production)
        latencyStats.avgLatencyMs = 0.9 * latencyStats.avgLatencyMs + 0.1 * latency;
        
        // Extract output
        float* outputData = outputTensors[0].GetTensorMutableData<float>();
        std::memcpy(output, outputData, outputSize * sizeof(float));
        
        return true;
    }
    catch (const std::exception& e) {
        DBG("Inference error: " << e.what());
        return false;
    }
#else
    return false;
#endif
}
