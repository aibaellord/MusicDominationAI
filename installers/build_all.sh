#!/bin/bash

# Build All Platforms
# This script builds installers for all platforms (macOS, Windows, Android)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "=========================================="
echo "Building All Platform Installers"
echo "=========================================="
echo ""

# Detect platform
PLATFORM=$(uname -s)

# Build macOS
if [ "$PLATFORM" = "Darwin" ]; then
    echo "Building macOS installer..."
    cd "$SCRIPT_DIR/macos"
    bash build_macos.sh
    bash create_pkg.sh
    bash create_dmg.sh
    echo "✅ macOS build complete"
    echo ""
fi

# Build Android (works on Linux/macOS)
if [ "$PLATFORM" = "Linux" ] || [ "$PLATFORM" = "Darwin" ]; then
    echo "Building Android APK..."
    cd "$SCRIPT_DIR/android"
    bash build_apk.sh
    echo "✅ Android build complete"
    echo ""
fi

# Note: Windows build must be done on Windows
if [ "$PLATFORM" = "MINGW" ] || [ "$PLATFORM" = "MSYS" ]; then
    echo "Building Windows installer..."
    cd "$SCRIPT_DIR/windows"
    bash build_windows.bat
    bash build_installer.bat
    echo "✅ Windows build complete"
    echo ""
else
    echo "⚠️  Windows build skipped (requires Windows OS)"
    echo ""
fi

# Generate checksums
echo "Generating checksums..."
cd "$PROJECT_ROOT/build"

if [ -f "macos/UltimateSystem-1.0.0.dmg" ]; then
    shasum -a 256 "macos/UltimateSystem-1.0.0.dmg" > "macos/UltimateSystem-1.0.0.dmg.sha256"
fi

if [ -f "macos/UltimateSystem-1.0.0.pkg" ]; then
    shasum -a 256 "macos/UltimateSystem-1.0.0.pkg" > "macos/UltimateSystem-1.0.0.pkg.sha256"
fi

if [ -f "android/ultimatesystem-1.0.0-arm64-v8a-debug.apk" ]; then
    shasum -a 256 "android/ultimatesystem-1.0.0-arm64-v8a-debug.apk" > "android/ultimatesystem-1.0.0-arm64-v8a-debug.apk.sha256"
fi

echo "✅ Checksums generated"
echo ""

echo "=========================================="
echo "Build Complete!"
echo "=========================================="
echo ""
echo "Installers are located in:"
echo "  macOS: $PROJECT_ROOT/build/macos/"
echo "  Windows: $PROJECT_ROOT/build/windows/"
echo "  Android: $PROJECT_ROOT/build/android/"

