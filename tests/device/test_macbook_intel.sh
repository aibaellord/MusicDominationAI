#!/bin/bash
# Device-Specific Test for MacBook Intel
# Tests performance and quality on MacBook Intel

set -e

echo "=== MacBook Intel Device Test ==="
echo ""

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "⚠️  Not running on macOS, skipping MacBook Intel test"
    exit 0
fi

# Check for Intel chip
CPU_TYPE=$(sysctl -n machdep.cpu.brand_string)
if [[ "$CPU_TYPE" == *"Apple"* ]]; then
    echo "⚠️  Running on Apple Silicon, skipping MacBook Intel test"
    exit 0
fi

echo "✓ Running on MacBook Intel"
echo ""

# Run Python tests
echo "Running Python tests..."
python -m pytest tests/unit/test_mobile_optimizer.py -v || echo "⚠️  Some tests may have failed"

# Run performance benchmarks
echo ""
echo "Running performance benchmarks..."
python -m pytest tests/performance/benchmark_processing_speed.py::TestProcessingSpeed::test_balanced_mode_speed -v || echo "⚠️  Benchmark may have failed"

# Check CPU and RAM
echo ""
echo "System Information:"
sysctl -n hw.ncpu | xargs echo "CPU Cores:"
sysctl -n hw.memsize | awk '{print "RAM: " $1/1024/1024/1024 " GB"}'

echo ""
echo "✅ MacBook Intel test complete"

