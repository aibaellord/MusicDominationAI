#!/bin/bash

# Sign Android APK
# This script signs the APK with a keystore

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
BUILD_DIR="$PROJECT_ROOT/build/android"
KEYSTORE_PATH="$SCRIPT_DIR/ultimate_system.keystore"
KEYSTORE_ALIAS="ultimatesystem"

# Configuration (set these environment variables or modify here)
KEYSTORE_PASSWORD="${KEYSTORE_PASSWORD:-ultimatesystem123}"
KEY_PASSWORD="${KEY_PASSWORD:-ultimatesystem123}"

echo "Signing Android APK..."

# Find APK file
APK_FILE=$(find "$BUILD_DIR" -name "*.apk" | head -1)

if [ -z "$APK_FILE" ]; then
    echo "❌ APK file not found. Please run build_apk.sh first."
    exit 1
fi

echo "Found APK: $APK_FILE"

# Check if keystore exists, create if not
if [ ! -f "$KEYSTORE_PATH" ]; then
    echo "Creating keystore..."
    keytool -genkey -v \
        -keystore "$KEYSTORE_PATH" \
        -alias "$KEYSTORE_ALIAS" \
        -keyalg RSA \
        -keysize 2048 \
        -validity 10000 \
        -storepass "$KEYSTORE_PASSWORD" \
        -keypass "$KEY_PASSWORD" \
        -dname "CN=Ultimate System, OU=Development, O=Ultimate System, L=Unknown, ST=Unknown, C=US"
fi

# Sign APK
SIGNED_APK="${APK_FILE%.apk}-signed.apk"

jarsigner -verbose \
    -sigalg SHA256withRSA \
    -digestalg SHA-256 \
    -keystore "$KEYSTORE_PATH" \
    -storepass "$KEYSTORE_PASSWORD" \
    -keypass "$KEY_PASSWORD" \
    "$APK_FILE" \
    "$KEYSTORE_ALIAS"

# Verify signature
jarsigner -verify -verbose -certs "$APK_FILE"

# Align APK
zipalign -v 4 "$APK_FILE" "$SIGNED_APK"

echo "✅ Android APK signed successfully!"
echo "Signed APK: $SIGNED_APK"

