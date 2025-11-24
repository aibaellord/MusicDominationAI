#!/bin/bash

# Build Android APK
# This script builds the Android APK using Buildozer

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
BUILD_DIR="$PROJECT_ROOT/build/android"

echo "Building Android APK..."
echo "Project Root: $PROJECT_ROOT"
echo "Build Dir: $BUILD_DIR"

# Check if buildozer is installed
if ! command -v buildozer &> /dev/null; then
    echo "Installing Buildozer..."
    pip install buildozer
fi

# Create build directory
mkdir -p "$BUILD_DIR"

# Copy buildozer.spec to project root
cp "$SCRIPT_DIR/buildozer.spec" "$PROJECT_ROOT/"

# Build APK
cd "$PROJECT_ROOT"
buildozer android debug

# Move APK to build directory
if [ -f "$PROJECT_ROOT/bin/ultimatesystem-1.0.0-arm64-v8a-debug.apk" ]; then
    mv "$PROJECT_ROOT/bin/ultimatesystem-1.0.0-arm64-v8a-debug.apk" "$BUILD_DIR/"
    echo "✅ Android APK built successfully!"
    echo "Location: $BUILD_DIR/ultimatesystem-1.0.0-arm64-v8a-debug.apk"
elif [ -f "$PROJECT_ROOT/bin/ultimatesystem-1.0.0-armeabi-v7a-debug.apk" ]; then
    mv "$PROJECT_ROOT/bin/ultimatesystem-1.0.0-armeabi-v7a-debug.apk" "$BUILD_DIR/"
    echo "✅ Android APK built successfully!"
    echo "Location: $BUILD_DIR/ultimatesystem-1.0.0-armeabi-v7a-debug.apk"
else
    echo "⚠️  APK file not found in expected location"
    echo "Check $PROJECT_ROOT/bin/ for APK files"
fi

