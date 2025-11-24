/*
  ==============================================================================
    AuroraMaximus DAW - Device Profiler
    Detects device capabilities and optimizes processing accordingly.
    Ensures smooth operation on all devices including MacBook Air M1, phones, etc.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <thread>
#include <chrono>

//==============================================================================
/**
    Device profiler.
    Detects device capabilities and provides optimization recommendations.
*/
class DeviceProfiler
{
public:
    struct DeviceCapabilities
    {
        juce::String deviceType; // "macbook_m1", "macbook_intel", "iphone", "android", "desktop", "unknown"
        int cpuCores = 0;
        int availableRAM_GB = 0;
        bool hasGPU = false;
        bool isLowPower = false;
        float performanceScore = 1.0f; // 0.0-1.0, higher is better
        int maxRecommendedThreads = 4;
        bool canUseGPU = false;
        bool shouldUseCaching = true;
        bool shouldUseParallelProcessing = true;
    };
    
    DeviceCapabilities profileDevice()
    {
        DeviceCapabilities caps;
        
        // Detect device type
        caps.deviceType = detectDeviceType();
        
        // Get CPU info
        caps.cpuCores = juce::SystemStats::getNumCpuCores();
        
        // Get RAM info
        caps.availableRAM_GB = (int)(juce::SystemStats::getMemorySizeInBytes() / (1024 * 1024 * 1024));
        
        // Detect GPU
        caps.hasGPU = detectGPU();
        caps.canUseGPU = caps.hasGPU && !caps.isLowPower;
        
        // Determine if low power device
        caps.isLowPower = isLowPowerDevice(caps);
        
        // Calculate performance score
        caps.performanceScore = calculatePerformanceScore(caps);
        
        // Determine optimal settings
        caps.maxRecommendedThreads = calculateOptimalThreads(caps);
        caps.shouldUseCaching = true; // Always use caching
        caps.shouldUseParallelProcessing = caps.cpuCores > 2 && !caps.isLowPower;
        
        return caps;
    }
    
    //==============================================================================
    // Get recommended processing mode for device
    juce::String getRecommendedProcessingMode(const DeviceCapabilities& caps)
    {
        if (caps.isLowPower || caps.performanceScore < 0.3f)
        {
            return "ultra_fast"; // Ultra-fast for low-power devices
        }
        else if (caps.performanceScore < 0.6f)
        {
            return "fast"; // Fast for mid-range devices
        }
        else if (caps.performanceScore < 0.8f)
        {
            return "balanced"; // Balanced for good devices
        }
        else
        {
            return "full"; // Full for high-end devices
        }
    }
    
    //==============================================================================
    // Get recommended block size for real-time processing
    int getRecommendedBlockSize(const DeviceCapabilities& caps)
    {
        if (caps.isLowPower)
        {
            return 256; // Smaller blocks for low-power devices
        }
        else if (caps.performanceScore < 0.5f)
        {
            return 512; // Medium blocks
        }
        else
        {
            return 1024; // Larger blocks for powerful devices
        }
    }
    
private:
    //==============================================================================
    juce::String detectDeviceType()
    {
        juce::String osType = juce::SystemStats::getOperatingSystemType();
        juce::String cpuType = juce::SystemStats::getCpuVendor();
        
        // macOS detection
        if (osType.containsIgnoreCase("Mac"))
        {
            // Check for M1/M2/M3 (Apple Silicon)
            if (cpuType.containsIgnoreCase("Apple") || 
                juce::SystemStats::getCpuModel().containsIgnoreCase("Apple"))
            {
                return "macbook_m1"; // M1/M2/M3
            }
            else
            {
                return "macbook_intel"; // Intel Mac
            }
        }
        
        // iOS detection
        if (osType.containsIgnoreCase("iOS"))
        {
            return "iphone";
        }
        
        // Android detection
        if (osType.containsIgnoreCase("Android"))
        {
            return "android";
        }
        
        // Desktop (Windows/Linux)
        return "desktop";
    }
    
    bool detectGPU()
    {
        // Simplified GPU detection
        // Full implementation would check for CUDA/OpenCL/Metal
        return true; // Assume GPU available (will be checked at runtime)
    }
    
    bool isLowPowerDevice(const DeviceCapabilities& caps)
    {
        // Low power if:
        // - Mobile device
        // - Low RAM (<4GB)
        // - Few cores (<4)
        // - Low performance score
        
        if (caps.deviceType == "iphone" || caps.deviceType == "android")
            return true;
        
        if (caps.availableRAM_GB < 4)
            return true;
        
        if (caps.cpuCores < 4)
            return true;
        
        if (caps.performanceScore < 0.3f)
            return true;
        
        return false;
    }
    
    float calculatePerformanceScore(const DeviceCapabilities& caps)
    {
        float score = 0.0f;
        
        // CPU cores contribution (0-0.4)
        score += juce::jmin(0.4f, (caps.cpuCores / 16.0f) * 0.4f);
        
        // RAM contribution (0-0.3)
        score += juce::jmin(0.3f, (caps.availableRAM_GB / 32.0f) * 0.3f);
        
        // GPU contribution (0-0.2)
        if (caps.hasGPU)
            score += 0.2f;
        
        // Device type bonus (0-0.1)
        if (caps.deviceType == "macbook_m1")
            score += 0.1f; // M1 is very efficient
        else if (caps.deviceType == "desktop")
            score += 0.05f;
        
        return juce::jlimit(0.0f, 1.0f, score);
    }
    
    int calculateOptimalThreads(const DeviceCapabilities& caps)
    {
        if (caps.isLowPower)
        {
            return 1; // Single thread for low-power devices
        }
        else if (caps.performanceScore < 0.5f)
        {
            return juce::jmin(2, caps.cpuCores);
        }
        else if (caps.performanceScore < 0.8f)
        {
            return juce::jmin(4, caps.cpuCores);
        }
        else
        {
            return juce::jmin(8, caps.cpuCores);
        }
    }
};

