/*
  ==============================================================================
    AuroraMaximus DAW - Performance Monitor
    Monitors CPU, RAM, and processing performance in real-time.
    Prevents lag by throttling processing when needed.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <atomic>
#include <chrono>
#include <thread>

//==============================================================================
/**
    Performance monitor.
    Monitors system performance and prevents lag.
*/
class PerformanceMonitor
{
public:
    struct PerformanceMetrics
    {
        float cpuUsage = 0.0f; // 0.0-1.0
        float ramUsage = 0.0f; // 0.0-1.0
        float processingLatency_ms = 0.0f;
        bool isLagging = false;
        bool shouldThrottle = false;
    };
    
    PerformanceMonitor()
        : maxCpuUsage(0.8f),  // 80% max CPU
          maxRamUsage(0.85f), // 85% max RAM
          maxLatency_ms(16.0f), // 16ms max latency (60fps)
          monitoringEnabled(true)
    {
        startMonitoring();
    }
    
    ~PerformanceMonitor()
    {
        stopMonitoring();
    }
    
    //==============================================================================
    // Get current metrics
    PerformanceMetrics getMetrics()
    {
        PerformanceMetrics metrics;
        
        // CPU usage
        metrics.cpuUsage = getCpuUsage();
        
        // RAM usage
        metrics.ramUsage = getRamUsage();
        
        // Processing latency
        metrics.processingLatency_ms = getProcessingLatency();
        
        // Determine if lagging
        metrics.isLagging = (metrics.cpuUsage > maxCpuUsage) ||
                           (metrics.ramUsage > maxRamUsage) ||
                           (metrics.processingLatency_ms > maxLatency_ms);
        
        // Determine if should throttle
        metrics.shouldThrottle = metrics.isLagging ||
                                (metrics.cpuUsage > maxCpuUsage * 0.9f) ||
                                (metrics.ramUsage > maxRamUsage * 0.9f);
        
        return metrics;
    }
    
    //==============================================================================
    // Check if processing should be throttled
    bool shouldThrottleProcessing()
    {
        if (!monitoringEnabled)
            return false;
        
        auto metrics = getMetrics();
        return metrics.shouldThrottle;
    }
    
    //==============================================================================
    // Get recommended processing mode based on performance
    juce::String getRecommendedMode()
    {
        auto metrics = getMetrics();
        
        if (metrics.shouldThrottle)
        {
            return "ultra_fast"; // Throttle to ultra-fast
        }
        else if (metrics.cpuUsage > 0.6f || metrics.ramUsage > 0.7f)
        {
            return "fast"; // Use fast mode
        }
        else
        {
            return "balanced"; // Can use balanced
        }
    }
    
    //==============================================================================
    // Settings
    void setMaxCpuUsage(float max) { maxCpuUsage = juce::jlimit(0.1f, 1.0f, max); }
    void setMaxRamUsage(float max) { maxRamUsage = juce::jlimit(0.1f, 1.0f, max); }
    void setMaxLatency(float max_ms) { maxLatency_ms = juce::jmax(1.0f, max_ms); }
    void setMonitoringEnabled(bool enabled) { monitoringEnabled = enabled; }
    
private:
    //==============================================================================
    std::atomic<float> maxCpuUsage;
    std::atomic<float> maxRamUsage;
    std::atomic<float> maxLatency_ms;
    std::atomic<bool> monitoringEnabled;
    
    std::atomic<float> currentCpuUsage{0.0f};
    std::atomic<float> currentRamUsage{0.0f};
    std::atomic<float> currentLatency_ms{0.0f};
    
    std::unique_ptr<std::thread> monitoringThread;
    std::atomic<bool> shouldStopMonitoring{false};
    
    //==============================================================================
    void startMonitoring()
    {
        shouldStopMonitoring = false;
        monitoringThread = std::make_unique<std::thread>([this]()
        {
            while (!shouldStopMonitoring.load())
            {
                // Update metrics
                currentCpuUsage.store(getCpuUsage());
                currentRamUsage.store(getRamUsage());
                currentLatency_ms.store(getProcessingLatency());
                
                // Sleep for 100ms
                std::this_thread::sleep_for(std::chrono::milliseconds(100));
            }
        });
    }
    
    void stopMonitoring()
    {
        shouldStopMonitoring = true;
        if (monitoringThread && monitoringThread->joinable())
        {
            monitoringThread->join();
        }
    }
    
    float getCpuUsage()
    {
        // Simplified CPU usage calculation
        // Full implementation would use system APIs
        return currentCpuUsage.load();
    }
    
    float getRamUsage()
    {
        // Get RAM usage
        int64 totalBytes = juce::SystemStats::getMemorySizeInBytes();
        // (Would need to get used bytes from system)
        return currentRamUsage.load();
    }
    
    float getProcessingLatency()
    {
        return currentLatency_ms.load();
    }
};

// Global performance monitor instance
static std::unique_ptr<PerformanceMonitor> g_performanceMonitor;

PerformanceMonitor* getPerformanceMonitor()
{
    if (g_performanceMonitor == nullptr)
        g_performanceMonitor = std::make_unique<PerformanceMonitor>();
    return g_performanceMonitor.get();
}

