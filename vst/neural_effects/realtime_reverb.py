/*
 * Real-Time Neural Reverb in VST Plugin
 * Low-latency neural reverb for real-time processing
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
    Real-time neural reverb processor.
    Uses quantized ONNX model for low-latency inference.
*/
class RealtimeNeuralReverb
{
public:
    RealtimeNeuralReverb();
    ~RealtimeNeuralReverb();
    
    // Load quantized model
    bool loadModel(const juce::String& modelPath);
    
    // Process audio block (real-time safe)
    void processBlock(juce::AudioBuffer<float>& buffer);
    
    // Set parameters
    void setRoomSize(float roomSize);  // 0.0-1.0
    void setDecay(float decay);        // 0.0-2.0 seconds
    void setWetMix(float wetMix);      // 0.0-1.0
    
    // Check if model is loaded
    bool isModelLoaded() const { return modelLoaded; }
    
private:
    bool modelLoaded = false;
    float roomSize = 0.5f;
    float decay = 1.0f;
    float wetMix = 0.3f;
    
    // Audio buffer for processing
    std::vector<float> inputBuffer;
    std::vector<float> outputBuffer;
    
#ifdef ONNX_RUNTIME_AVAILABLE
    std::unique_ptr<Ort::Session> session;
    Ort::Env env;
    Ort::SessionOptions sessionOptions;
    Ort::AllocatorWithDefaultOptions allocator;
    
    std::vector<const char*> inputNames;
    std::vector<const char*> outputNames;
#endif
    
    JUCE_DECLARE_NON_COPYABLE_WITH_LEAK_DETECTOR (RealtimeNeuralReverb)
};

//==============================================================================
// Implementation

RealtimeNeuralReverb::RealtimeNeuralReverb()
#ifdef ONNX_RUNTIME_AVAILABLE
    : env(ORT_LOGGING_LEVEL_WARNING, "NeuralReverb"),
      sessionOptions()
{
    // Configure for real-time
    sessionOptions.SetIntraOpNumThreads(1);
    sessionOptions.SetGraphOptimizationLevel(GraphOptimizationLevel::ORT_ENABLE_BASIC);
    sessionOptions.EnableCpuMemArena(false);
    
    inputBuffer.resize(512);  // Buffer size
    outputBuffer.resize(512);
}
#else
{
    inputBuffer.resize(512);
    outputBuffer.resize(512);
}
#endif

RealtimeNeuralReverb::~RealtimeNeuralReverb()
{
}

bool RealtimeNeuralReverb::loadModel(const juce::String& modelPath)
{
#ifdef ONNX_RUNTIME_AVAILABLE
    try {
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
        DBG("Error loading neural reverb model: " << e.what());
        modelLoaded = false;
        return false;
    }
#else
    DBG("ONNX Runtime not available");
    return false;
#endif
}

void RealtimeNeuralReverb::processBlock(juce::AudioBuffer<float>& buffer)
{
    if (!modelLoaded) {
        return;  // Bypass if model not loaded
    }
    
    const int numSamples = buffer.getNumSamples();
    const int numChannels = buffer.getNumChannels();
    
    // Process each channel
    for (int ch = 0; ch < numChannels; ++ch) {
        float* channelData = buffer.getWritePointer(ch);
        
        // Copy input
        std::copy(channelData, channelData + numSamples, inputBuffer.begin());
        
#ifdef ONNX_RUNTIME_AVAILABLE
        try {
            // Prepare input tensor
            std::vector<int64_t> inputShape = {1, numSamples};
            Ort::Value inputTensor = Ort::Value::CreateTensor<float>(
                allocator.GetInfo(),
                inputBuffer.data(),
                numSamples,
                inputShape.data(),
                inputShape.size()
            );
            
            // Add parameter inputs (room size, decay, wet mix)
            std::vector<float> params = {roomSize, decay, wetMix};
            std::vector<int64_t> paramShape = {1, 3};
            Ort::Value paramTensor = Ort::Value::CreateTensor<float>(
                allocator.GetInfo(),
                params.data(),
                3,
                paramShape.data(),
                paramShape.size()
            );
            
            // Run inference
            std::vector<Ort::Value> inputs = {std::move(inputTensor), std::move(paramTensor)};
            auto outputTensors = session->Run(
                Ort::RunOptions{nullptr},
                inputNames.data(),
                inputs.data(),
                inputs.size(),
                outputNames.data(),
                1
            );
            
            // Extract output
            float* outputData = outputTensors[0].GetTensorMutableData<float>();
            std::copy(outputData, outputData + numSamples, outputBuffer.begin());
            
            // Mix wet/dry
            for (int i = 0; i < numSamples; ++i) {
                channelData[i] = channelData[i] * (1.0f - wetMix) + outputBuffer[i] * wetMix;
            }
        }
        catch (const std::exception& e) {
            DBG("Neural reverb inference error: " << e.what());
            // Bypass on error
        }
#endif
    }
}

void RealtimeNeuralReverb::setRoomSize(float newRoomSize)
{
    roomSize = juce::jlimit(0.0f, 1.0f, newRoomSize);
}

void RealtimeNeuralReverb::setDecay(float newDecay)
{
    decay = juce::jlimit(0.0f, 2.0f, newDecay);
}

void RealtimeNeuralReverb::setWetMix(float newWetMix)
{
    wetMix = juce::jlimit(0.0f, 1.0f, newWetMix);
}

