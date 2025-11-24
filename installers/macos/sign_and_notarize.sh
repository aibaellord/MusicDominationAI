#!/bin/bash

# Sign and Notarize macOS Application
# This script signs the app bundle and optionally notarizes it with Apple

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
BUILD_DIR="$PROJECT_ROOT/build/macos"
APP_NAME="Ultimate System"
APP_BUNDLE="$BUILD_DIR/${APP_NAME}.app"
ENTITLEMENTS="$SCRIPT_DIR/entitlements.plist"

# Configuration (set these environment variables or modify here)
SIGNING_IDENTITY="${SIGNING_IDENTITY:-}"
APPLE_ID="${APPLE_ID:-}"
APPLE_ID_PASSWORD="${APPLE_ID_PASSWORD:-}"
TEAM_ID="${TEAM_ID:-}"

echo "Signing and Notarizing macOS Application..."

# Check if app bundle exists
if [ ! -d "$APP_BUNDLE" ]; then
    echo "❌ App bundle not found. Please run build_macos.sh first."
    exit 1
fi

# Sign the app bundle
if [ -z "$SIGNING_IDENTITY" ]; then
    echo "⚠️  SIGNING_IDENTITY not set. Skipping code signing."
    echo "   To sign, set SIGNING_IDENTITY environment variable."
    echo "   Example: export SIGNING_IDENTITY='Developer ID Application: Your Name'"
else
    echo "Signing app bundle with identity: $SIGNING_IDENTITY"
    
    # Sign all binaries and libraries
    find "$APP_BUNDLE" -type f -perm +111 -exec codesign --force --deep --sign "$SIGNING_IDENTITY" {} \;
    
    # Sign the app bundle itself
    if [ -f "$ENTITLEMENTS" ]; then
        codesign --force --deep --sign "$SIGNING_IDENTITY" --entitlements "$ENTITLEMENTS" "$APP_BUNDLE"
    else
        codesign --force --deep --sign "$SIGNING_IDENTITY" "$APP_BUNDLE"
    fi
    
    # Verify signature
    codesign --verify --verbose "$APP_BUNDLE"
    echo "✅ Code signing completed"
fi

# Notarize (requires Apple Developer account)
if [ -z "$APPLE_ID" ] || [ -z "$APPLE_ID_PASSWORD" ] || [ -z "$TEAM_ID" ]; then
    echo "⚠️  Notarization credentials not set. Skipping notarization."
    echo "   To notarize, set: APPLE_ID, APPLE_ID_PASSWORD, and TEAM_ID"
else
    echo "Notarizing app bundle..."
    
    # Create zip for notarization
    ZIP_PATH="$BUILD_DIR/${APP_NAME}.zip"
    ditto -c -k --keepParent "$APP_BUNDLE" "$ZIP_PATH"
    
    # Submit for notarization
    xcrun notarytool submit "$ZIP_PATH" \
        --apple-id "$APPLE_ID" \
        --password "$APPLE_ID_PASSWORD" \
        --team-id "$TEAM_ID" \
        --wait
    
    # Staple the notarization ticket
    xcrun stapler staple "$APP_BUNDLE"
    
    echo "✅ Notarization completed"
fi

echo "✅ Signing and notarization process completed!"

