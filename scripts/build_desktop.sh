#!/bin/bash
# Build Script for Desktop (macOS, Windows, Linux)
# Builds AuroraMaximus DAW for all desktop platforms

set -e

echo "=== Building AuroraMaximus DAW Desktop ==="
echo ""

# Detect platform
PLATFORM=$(uname -s)
echo "Platform: $PLATFORM"

# Create build directory
mkdir -p build
cd build

# Configure based on platform
if [[ "$PLATFORM" == "Darwin" ]]; then
    echo "Configuring for macOS..."
    cmake .. -DCMAKE_BUILD_TYPE=Release
elif [[ "$PLATFORM" == "Linux" ]]; then
    echo "Configuring for Linux..."
    cmake .. -DCMAKE_BUILD_TYPE=Release
else
    echo "Windows build - use Visual Studio or run: cmake .. -G \"Visual Studio 16 2019\""
    exit 1
fi

# Build
echo ""
echo "Building..."
make -j$(nproc) || cmake --build . --config Release

echo ""
echo "✅ Desktop build complete"

