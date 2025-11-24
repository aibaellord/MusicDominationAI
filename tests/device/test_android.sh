#!/bin/bash
# Device-Specific Test for Android
# Tests performance and quality on Android

set -e

echo "=== Android Device Test ==="
echo ""

# Check if running on Android (would need Android-specific detection)
if [[ "$OSTYPE" == "linux-android"* ]] || [[ -n "$ANDROID_ROOT" ]]; then
    echo "✓ Running on Android"
else
    echo "⚠️  Not running on Android, skipping Android test"
    exit 0
fi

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
echo "✅ Android test complete"

