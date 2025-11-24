/*
  ==============================================================================
    AuroraMaximus DAW - Adaptive Processor
    Adapts processing based on device capabilities and real-time performance.
    Ensures smooth operation on all devices without lag.
  ==============================================================================
*/

#include <JuceHeader.h>
#include "device_profiler.h"
#include "performance_monitor.h"
#include "../processing/intelligent_mode_selector.h"
#include "../core/optimized_sound_quality_bridge.h"
#include <atomic>
#include <memory>

//==============================================================================
/**
    Adaptive processor.
    Adapts processing to device capabilities and performance.
*/
class AdaptiveProcessor
{
public:
    AdaptiveProcessor()
    {
        profiler = std::make_unique<DeviceProfiler>();
        performanceMonitor = getPerformanceMonitor();
        modeSelector = std::make_unique<IntelligentModeSelector>();
        optimizedBridge = getOptimizedSoundQualityBridge();
        
        // Profile device on initialization
        deviceCaps = profiler->profileDevice();
        
        // Configure based on device
        configureForDevice();
    }
    
    //==============================================================================
    // Process audio with adaptive optimization
    bool processAdaptive(juce::AudioBuffer<float>& buffer,
                         double sampleRate,
                         bool forceMode = false,
                         const juce::String& requestedMode = "")
    {
        // Check performance and adapt if needed
        if (performanceMonitor->shouldThrottleProcessing())
        {
            // Throttle processing
            return processThrottled(buffer, sampleRate);
        }
        
        // Get recommended mode
        juce::String mode = forceMode ? requestedMode : getAdaptiveMode();
        
        // Process with optimized bridge
        if (optimizedBridge)
        {
            return optimizedBridge->processAudioOptimized(buffer, sampleRate, mode);
        }
        
        return false;
    }
    
    //==============================================================================
    // Get adaptive processing mode
    juce::String getAdaptiveMode()
    {
        // Check performance first
        if (performanceMonitor->shouldThrottleProcessing())
        {
            return "ultra_fast";
        }
        
        // Get performance-based recommendation
        juce::String perfMode = performanceMonitor->getRecommendedMode();
        
        // Get device-based recommendation
        juce::String deviceMode = profiler->getRecommendedProcessingMode(deviceCaps);
        
        // Use more conservative mode
        if (perfMode == "ultra_fast" || deviceMode == "ultra_fast")
            return "ultra_fast";
        else if (perfMode == "fast" || deviceMode == "fast")
            return "fast";
        else if (perfMode == "balanced" || deviceMode == "balanced")
            return "balanced";
        else
            return "full";
    }
    
    //==============================================================================
    // Get device capabilities
    DeviceProfiler::DeviceCapabilities getDeviceCapabilities() const
    {
        return deviceCaps;
    }
    
    //==============================================================================
    // Re-profile device (useful if device capabilities change)
    void reProfileDevice()
    {
        deviceCaps = profiler->profileDevice();
        configureForDevice();
    }
    
private:
    //==============================================================================
    std::unique_ptr<DeviceProfiler> profiler;
    PerformanceMonitor* performanceMonitor;
    std::unique_ptr<IntelligentModeSelector> modeSelector;
    OptimizedSoundQualityBridge* optimizedBridge;
    
    DeviceProfiler::DeviceCapabilities deviceCaps;
    
    //==============================================================================
    void configureForDevice()
    {
        // Configure optimized bridge based on device
        if (optimizedBridge)
        {
            // Enable/disable features based on device
            optimizedBridge->setCacheEnabled(deviceCaps.shouldUseCaching);
            optimizedBridge->setGpuAccelerationEnabled(deviceCaps.canUseGPU);
            optimizedBridge->setParallelProcessingEnabled(deviceCaps.shouldUseParallelProcessing);
        }
        
        // Configure performance monitor based on device
        if (performanceMonitor)
        {
            if (deviceCaps.isLowPower)
            {
                // Stricter limits for low-power devices
                performanceMonitor->setMaxCpuUsage(0.6f); // 60% max
                performanceMonitor->setMaxRamUsage(0.7f); // 70% max
                performanceMonitor->setMaxLatency(8.0f); // 8ms max (120fps)
            }
            else
            {
                // Standard limits
                performanceMonitor->setMaxCpuUsage(0.8f); // 80% max
                performanceMonitor->setMaxRamUsage(0.85f); // 85% max
                performanceMonitor->setMaxLatency(16.0f); // 16ms max (60fps)
            }
        }
    }
    
    bool processThrottled(juce::AudioBuffer<float>& buffer, double sampleRate)
    {
        // Process with ultra-fast mode to prevent lag
        if (optimizedBridge)
        {
            return optimizedBridge->processAudioOptimized(buffer, sampleRate, "ultra_fast");
        }
        return false;
    }
};

// Global adaptive processor instance
static std::unique_ptr<AdaptiveProcessor> g_adaptiveProcessor;

AdaptiveProcessor* getAdaptiveProcessor()
{
    if (g_adaptiveProcessor == nullptr)
        g_adaptiveProcessor = std::make_unique<AdaptiveProcessor>();
    return g_adaptiveProcessor.get();
}

