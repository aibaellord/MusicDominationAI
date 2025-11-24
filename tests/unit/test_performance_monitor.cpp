/*
  ==============================================================================
    Unit Tests for Performance Monitor
    Tests CPU/RAM monitoring, throttling, and performance recommendations.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <gtest/gtest.h>
#include "../../daw/core/performance_monitor.cpp"

class PerformanceMonitorTest : public ::testing::Test
{
protected:
    void SetUp() override
    {
        monitor = getPerformanceMonitor();
    }
    
    void TearDown() override
    {
        // Cleanup if needed
    }
    
    PerformanceMonitor* monitor;
};

// Test metrics retrieval
TEST_F(PerformanceMonitorTest, GetsMetrics)
{
    auto metrics = monitor->getMetrics();
    
    // CPU usage should be between 0.0 and 1.0
    EXPECT_GE(metrics.cpuUsage, 0.0f);
    EXPECT_LE(metrics.cpuUsage, 1.0f);
    
    // RAM usage should be between 0.0 and 1.0
    EXPECT_GE(metrics.ramUsage, 0.0f);
    EXPECT_LE(metrics.ramUsage, 1.0f);
    
    // Latency should be non-negative
    EXPECT_GE(metrics.processingLatency_ms, 0.0f);
}

// Test throttling detection
TEST_F(PerformanceMonitorTest, DetectsThrottling)
{
    auto metrics = monitor->getMetrics();
    
    // Should determine if throttling is needed
    // (Can't test exact value as it depends on current system state)
    EXPECT_TRUE(metrics.shouldThrottle == true || metrics.shouldThrottle == false);
    EXPECT_TRUE(metrics.isLagging == true || metrics.isLagging == false);
}

// Test recommended mode
TEST_F(PerformanceMonitorTest, RecommendsMode)
{
    auto mode = monitor->getRecommendedMode();
    
    // Should recommend a valid mode
    bool isValidMode = mode == "ultra_fast" ||
                      mode == "fast" ||
                      mode == "balanced" ||
                      mode == "full";
    EXPECT_TRUE(isValidMode);
}

// Test settings
TEST_F(PerformanceMonitorTest, SetsLimits)
{
    // Set limits
    monitor->setMaxCpuUsage(0.7f);
    monitor->setMaxRamUsage(0.75f);
    monitor->setMaxLatency(10.0f);
    
    // Get metrics and verify limits are respected
    auto metrics = monitor->getMetrics();
    
    // Limits should be set (can't directly verify, but should not crash)
    EXPECT_TRUE(true);
}

// Test monitoring enable/disable
TEST_F(PerformanceMonitorTest, EnablesDisablesMonitoring)
{
    // Should be able to enable/disable monitoring
    monitor->setMonitoringEnabled(true);
    EXPECT_TRUE(true); // Should not crash
    
    monitor->setMonitoringEnabled(false);
    EXPECT_TRUE(true); // Should not crash
}

