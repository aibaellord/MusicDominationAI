#!/bin/bash

# Create macOS .dmg Disk Image
# This script creates a .dmg disk image for distribution

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
BUILD_DIR="$PROJECT_ROOT/build/macos"
APP_NAME="Ultimate System"
APP_BUNDLE="$BUILD_DIR/${APP_NAME}.app"
DMG_NAME="UltimateSystem-1.0.0.dmg"
DMG_PATH="$BUILD_DIR/$DMG_NAME"
DMG_TEMP="$BUILD_DIR/dmg_temp"

echo "Creating macOS .dmg Disk Image..."

# Ensure app bundle exists
if [ ! -d "$APP_BUNDLE" ]; then
    echo "❌ App bundle not found. Please run build_macos.sh first."
    exit 1
fi

# Install create-dmg if not available
if ! command -v create-dmg &> /dev/null; then
    echo "Installing create-dmg..."
    if command -v brew &> /dev/null; then
        brew install create-dmg
    else
        echo "❌ create-dmg not available. Please install via: brew install create-dmg"
        exit 1
    fi
fi

# Clean temp directory
rm -rf "$DMG_TEMP"
mkdir -p "$DMG_TEMP"

# Copy app bundle
cp -R "$APP_BUNDLE" "$DMG_TEMP/"

# Create Applications symlink
ln -s /Applications "$DMG_TEMP/Applications"

# Create .DS_Store for better appearance
cat > "$DMG_TEMP/.DS_Store" << 'EOF'
# This is a placeholder. In production, use a proper .DS_Store file
# or let create-dmg generate it automatically
EOF

# Create DMG using create-dmg
create-dmg \
    --volname "Ultimate System" \
    --volicon "$SCRIPT_DIR/icon.icns" 2>/dev/null || true \
    --window-pos 200 120 \
    --window-size 800 400 \
    --icon-size 100 \
    --icon "${APP_NAME}.app" 200 190 \
    --hide-extension "${APP_NAME}.app" \
    --app-drop-link 600 185 \
    "$DMG_PATH" \
    "$DMG_TEMP"

# Clean up
rm -rf "$DMG_TEMP"

echo "✅ macOS .dmg Disk Image created successfully!"
echo "Location: $DMG_PATH"

