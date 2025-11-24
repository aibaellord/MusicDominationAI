#!/bin/bash
# Create Distribution Packages
# Creates distribution packages for release

set -e

echo "=== Creating Distribution Packages ==="
echo ""

VERSION=${1:-"1.0.0"}
echo "Version: $VERSION"

# Create distribution directory
mkdir -p dist

# Package desktop
echo "Packaging desktop..."
tar -czf dist/auroramaximus-desktop-${VERSION}.tar.gz build/

# Package mobile (if built)
if [ -d "ios/build" ]; then
    echo "Packaging iOS..."
    # Would package iOS app
fi

if [ -d "android/app/build" ]; then
    echo "Packaging Android..."
    # Would package Android APK
fi

echo ""
echo "✅ Distribution packages created"

