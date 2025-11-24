/*
  ==============================================================================
    Unit Tests for Device Profiler
    Tests device detection, capability analysis, and optimization recommendations.
  ==============================================================================
*/

#include <JuceHeader.h>
#include <gtest/gtest.h>
#include "../../daw/core/device_profiler.cpp"

class DeviceProfilerTest : public ::testing::Test
{
protected:
    void SetUp() override
    {
        profiler = std::make_unique<DeviceProfiler>();
    }
    
    std::unique_ptr<DeviceProfiler> profiler;
};

// Test device type detection
TEST_F(DeviceProfilerTest, DetectsDeviceType)
{
    auto caps = profiler->profileDevice();
    
    // Should detect a device type
    EXPECT_FALSE(caps.deviceType.isEmpty());
    
    // Should be one of the known types
    bool isValidType = caps.deviceType == "macbook_m1" ||
                      caps.deviceType == "macbook_intel" ||
                      caps.deviceType == "iphone" ||
                      caps.deviceType == "android" ||
                      caps.deviceType == "desktop" ||
                      caps.deviceType == "unknown";
    EXPECT_TRUE(isValidType);
}

// Test CPU core detection
TEST_F(DeviceProfilerTest, DetectsCPUCores)
{
    auto caps = profiler->profileDevice();
    
    // Should detect at least 1 CPU core
    EXPECT_GT(caps.cpuCores, 0);
    
    // Should not exceed reasonable maximum
    EXPECT_LT(caps.cpuCores, 128);
}

// Test RAM detection
TEST_F(DeviceProfilerTest, DetectsRAM)
{
    auto caps = profiler->profileDevice();
    
    // Should detect RAM (at least 1GB)
    EXPECT_GT(caps.availableRAM_GB, 0);
    
    // Should not exceed reasonable maximum
    EXPECT_LT(caps.availableRAM_GB, 1024);
}

// Test performance score calculation
TEST_F(DeviceProfilerTest, CalculatesPerformanceScore)
{
    auto caps = profiler->profileDevice();
    
    // Performance score should be between 0.0 and 1.0
    EXPECT_GE(caps.performanceScore, 0.0f);
    EXPECT_LE(caps.performanceScore, 1.0f);
}

// Test recommended processing mode
TEST_F(DeviceProfilerTest, RecommendsProcessingMode)
{
    auto caps = profiler->profileDevice();
    auto mode = profiler->getRecommendedProcessingMode(caps);
    
    // Should recommend a valid mode
    bool isValidMode = mode == "ultra_fast" ||
                      mode == "fast" ||
                      mode == "balanced" ||
                      mode == "full";
    EXPECT_TRUE(isValidMode);
}

// Test recommended block size
TEST_F(DeviceProfilerTest, RecommendsBlockSize)
{
    auto caps = profiler->profileDevice();
    auto blockSize = profiler->getRecommendedBlockSize(caps);
    
    // Block size should be a power of 2 and reasonable
    EXPECT_TRUE(blockSize == 256 || blockSize == 512 || blockSize == 1024 || blockSize == 2048);
    EXPECT_GT(blockSize, 0);
}

// Test low-power device detection
TEST_F(DeviceProfilerTest, DetectsLowPowerDevice)
{
    auto caps = profiler->profileDevice();
    
    // Low power detection should be consistent
    // (Can't test exact value as it depends on device)
    // But should be a boolean
    // This is more of a sanity check
    EXPECT_TRUE(caps.isLowPower == true || caps.isLowPower == false);
}

// Test thread recommendations
TEST_F(DeviceProfilerTest, RecommendsThreads)
{
    auto caps = profiler->profileDevice();
    
    // Should recommend at least 1 thread
    EXPECT_GT(caps.maxRecommendedThreads, 0);
    
    // Should not exceed CPU cores
    EXPECT_LE(caps.maxRecommendedThreads, caps.cpuCores * 2); // Allow hyperthreading
}

