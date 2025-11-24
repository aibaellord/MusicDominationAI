#!/bin/bash

# Build macOS Application Bundle
# This script builds the Ultimate System as a macOS .app bundle

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
BUILD_DIR="$PROJECT_ROOT/build/macos"
APP_NAME="Ultimate System"
APP_BUNDLE="$BUILD_DIR/${APP_NAME}.app"
CONTENTS_DIR="$APP_BUNDLE/Contents"
MACOS_DIR="$CONTENTS_DIR/MacOS"
RESOURCES_DIR="$CONTENTS_DIR/Resources"

echo "Building macOS Application Bundle..."
echo "Project Root: $PROJECT_ROOT"
echo "Build Dir: $BUILD_DIR"

# Clean build directory
rm -rf "$BUILD_DIR"
mkdir -p "$MACOS_DIR" "$RESOURCES_DIR"

# Install PyInstaller if not available
if ! command -v pyinstaller &> /dev/null; then
    echo "Installing PyInstaller..."
    pip install pyinstaller
fi

# Create PyInstaller spec file
cat > "$BUILD_DIR/ultimate_system.spec" << 'EOF'
# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['ultimate_system/gui/main.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[
        'ultimate_system',
        'fastapi',
        'uvicorn',
        'pydantic',
        'PyQt6',
        'PyQt6.QtWebEngineWidgets',
        'PyQt6.QtCore',
        'PyQt6.QtGui',
        'PyQt6.QtWidgets',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='UltimateSystem',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

app = BUNDLE(
    exe,
    name='Ultimate System.app',
    icon=None,
    bundle_identifier='com.ultimatesystem.app',
    info_plist={
        'NSHighResolutionCapable': 'True',
        'LSMinimumSystemVersion': '10.15',
    },
)
EOF

# Build with PyInstaller
cd "$PROJECT_ROOT"
pyinstaller --clean --noconfirm "$BUILD_DIR/ultimate_system.spec"

# Copy Info.plist if it exists
if [ -f "$SCRIPT_DIR/Info.plist" ]; then
    cp "$SCRIPT_DIR/Info.plist" "$CONTENTS_DIR/"
fi

# Copy entitlements if it exists
if [ -f "$SCRIPT_DIR/entitlements.plist" ]; then
    cp "$SCRIPT_DIR/entitlements.plist" "$RESOURCES_DIR/"
fi

echo "✅ macOS Application Bundle built successfully!"
echo "Location: $APP_BUNDLE"

