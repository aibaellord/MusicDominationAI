#!/bin/bash
# Build Script for Mobile (iOS, Android)
# Builds AuroraMaximus Mobile DAW

set -e

echo "=== Building AuroraMaximus Mobile ==="
echo ""

PLATFORM=$1

if [ -z "$PLATFORM" ]; then
    echo "Usage: ./build_mobile.sh [ios|android]"
    exit 1
fi

if [ "$PLATFORM" == "ios" ]; then
    echo "Building for iOS..."
    cd ios
    xcodebuild -workspace AuroraMaximus.xcworkspace -scheme AuroraMaximus -configuration Release
    echo "✅ iOS build complete"
elif [ "$PLATFORM" == "android" ]; then
    echo "Building for Android..."
    cd android
    ./gradlew assembleRelease
    echo "✅ Android build complete"
else
    echo "Unknown platform: $PLATFORM"
    exit 1
fi

