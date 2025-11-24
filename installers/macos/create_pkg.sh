#!/bin/bash

# Create macOS .pkg Installer
# This script creates a .pkg installer using pkgbuild

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
BUILD_DIR="$PROJECT_ROOT/build/macos"
APP_NAME="Ultimate System"
APP_BUNDLE="$BUILD_DIR/${APP_NAME}.app"
PKG_DIR="$BUILD_DIR/pkg"
PKG_NAME="UltimateSystem-1.0.0.pkg"

echo "Creating macOS .pkg Installer..."

# Ensure app bundle exists
if [ ! -d "$APP_BUNDLE" ]; then
    echo "❌ App bundle not found. Please run build_macos.sh first."
    exit 1
fi

# Create package directory
rm -rf "$PKG_DIR"
mkdir -p "$PKG_DIR/Applications"

# Copy app bundle
cp -R "$APP_BUNDLE" "$PKG_DIR/Applications/"

# Create distribution.xml
cat > "$PKG_DIR/distribution.xml" << 'EOF'
<?xml version="1.0" encoding="utf-8"?>
<installer-gui-script minSpecVersion="1">
    <title>Ultimate System</title>
    <organization>com.ultimatesystem</organization>
    <domains enable_localSystem="true"/>
    <options customize="never" require-scripts="false" rootVolumeOnly="true"/>
    <welcome file="welcome.html"/>
    <conclusion file="conclusion.html"/>
    <pkg-ref id="com.ultimatesystem.app"/>
    <options customize="never" require-scripts="false"/>
    <choices-outline>
        <line choice="com.ultimatesystem.app"/>
    </choices-outline>
    <choice id="com.ultimatesystem.app" visible="false">
        <pkg-ref id="com.ultimatesystem.app"/>
    </choice>
    <pkg-ref id="com.ultimatesystem.app" version="1.0.0" onConclusion="none">UltimateSystem.pkg</pkg-ref>
</installer-gui-script>
EOF

# Create welcome.html
cat > "$PKG_DIR/welcome.html" << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: -apple-system, sans-serif; padding: 20px; }
        h1 { color: #667eea; }
    </style>
</head>
<body>
    <h1>Welcome to Ultimate System</h1>
    <p>This will install Ultimate System on your Mac.</p>
    <p>Click Continue to proceed with the installation.</p>
</body>
</html>
EOF

# Create conclusion.html
cat > "$PKG_DIR/conclusion.html" << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: -apple-system, sans-serif; padding: 20px; }
        h1 { color: #667eea; }
    </style>
</head>
<body>
    <h1>Installation Complete</h1>
    <p>Ultimate System has been successfully installed.</p>
    <p>You can find it in your Applications folder.</p>
</body>
</html>
EOF

# Build component package
pkgbuild --root "$PKG_DIR" \
         --identifier com.ultimatesystem.app \
         --version 1.0.0 \
         --install-location / \
         --component "$PKG_DIR/Applications/${APP_NAME}.app" \
         "$PKG_DIR/UltimateSystem.pkg"

# Build distribution package
productbuild --distribution "$PKG_DIR/distribution.xml" \
             --package-path "$PKG_DIR" \
             --resources "$PKG_DIR" \
             "$BUILD_DIR/$PKG_NAME"

echo "✅ macOS .pkg Installer created successfully!"
echo "Location: $BUILD_DIR/$PKG_NAME"

