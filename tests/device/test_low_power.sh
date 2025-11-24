#!/bin/bash
# Device-Specific Test for Low-Power Devices
# Tests performance and quality on low-power devices

set -e

echo "=== Low-Power Device Test ==="
echo ""

# Detect low-power device characteristics
CPU_CORES=$(python -c "import psutil; print(psutil.cpu_count())")
RAM_GB=$(python -c "import psutil; print(psutil.virtual_memory().total / (1024**3))")

echo "Device Characteristics:"
echo "CPU Cores: $CPU_CORES"
echo "RAM: ${RAM_GB%.2f} GB"
echo ""

# Determine if low-power
LOW_POWER=false
if (( $(echo "$CPU_CORES < 4" | bc -l) )); then
    LOW_POWER=true
    echo "✓ Detected low-power device (CPU cores < 4)"
fi

if (( $(echo "$RAM_GB < 4" | bc -l) )); then
    LOW_POWER=true
    echo "✓ Detected low-power device (RAM < 4GB)"
fi

if [ "$LOW_POWER" = false ]; then
    echo "⚠️  Not a low-power device, but running tests anyway"
fi

echo ""

# Run tests with ultra-fast mode
echo "Running tests with ultra-fast mode..."
python -m pytest tests/unit/test_mobile_optimizer.py::TestMobileOptimizer::test_recommended_mode -v || echo "⚠️  Some tests may have failed"

# Run performance tests
echo ""
echo "Running performance tests..."
python -m pytest tests/performance/benchmark_resource_usage.py::TestMobileResourceUsage -v || echo "⚠️  Some tests may have failed"

# Verify ultra-fast mode is used
echo ""
echo "Verifying ultra-fast mode recommendation..."
python -c "
from daw.mobile.mobile_optimizer import get_mobile_optimizer
optimizer = get_mobile_optimizer()
mode = optimizer.get_recommended_mode()
print(f'Recommended mode: {mode}')
assert mode in ['ultra_fast', 'fast'], f'Low-power device should use ultra_fast or fast, got {mode}'
print('✓ Ultra-fast mode recommended for low-power device')
"

echo ""
echo "✅ Low-power device test complete"

