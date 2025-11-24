#!/bin/bash
# Comprehensive Test Script
# Runs all tests in proper order

set -e

echo "=== AURORAMAXIMUS DAW - COMPREHENSIVE TESTING ==="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found"
    exit 1
fi

echo "✓ Python 3 available"
echo ""

# Install dependencies if needed
if ! python3 -c "import pytest" 2>/dev/null; then
    echo "Installing test dependencies..."
    pip3 install pytest pytest-cov numpy soundfile psutil 2>&1 | tail -5
fi

echo ""
echo "=== Running Unit Tests ==="
echo ""

# Unit tests
if [ -d "tests/unit" ]; then
    python3 -m pytest tests/unit/ -v --tb=short 2>&1 | tail -20
    echo ""
fi

echo "=== Running Integration Tests ==="
echo ""

# Integration tests
if [ -d "tests/integration" ]; then
    python3 -m pytest tests/integration/ -v --tb=short 2>&1 | tail -20
    echo ""
fi

echo "=== Running Quality Tests ==="
echo ""

# Quality tests
if [ -d "tests/quality" ]; then
    python3 -m pytest tests/quality/ -v --tb=short 2>&1 | tail -20
    echo ""
fi

echo "=== Running Performance Tests ==="
echo ""

# Performance tests (may take longer)
if [ -d "tests/performance" ]; then
    python3 -m pytest tests/performance/ -v --tb=short -k "not benchmark" 2>&1 | tail -20
    echo ""
fi

echo "=== Test Summary ==="
echo ""
echo "✅ All test suites executed"
echo ""
echo "Note: Some tests may be skipped if dependencies are not fully installed."
echo "Install all dependencies with: pip install -r requirements.txt"

