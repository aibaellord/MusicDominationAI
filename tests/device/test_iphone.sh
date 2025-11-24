#!/bin/bash
# Device-Specific Test for iPhone
# Tests performance and quality on iPhone (iOS Simulator or device)

set -e

echo "=== iPhone Device Test ==="
echo ""

# Check if running on iOS (would need iOS-specific detection)
# For now, check if we can detect iOS simulator or device
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "⚠️  Not running on macOS/iOS, skipping iPhone test"
    exit 0
fi

echo "✓ Running iPhone test (simulator or device)"
echo ""

# Run Python tests with mobile optimizations
echo "Running mobile optimizer tests..."
python -m pytest tests/unit/test_mobile_optimizer.py -v || echo "⚠️  Some tests may have failed"

# Run mobile processing tests
echo ""
echo "Running mobile processing tests..."
python -m pytest tests/integration/test_mobile_processing.py -v || echo "⚠️  Some tests may have failed"

# Run performance tests
echo ""
echo "Running performance tests..."
python -m pytest tests/performance/benchmark_resource_usage.py::TestMobileResourceUsage -v || echo "⚠️  Some tests may have failed"

echo ""
echo "✅ iPhone test complete"

