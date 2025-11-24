# Building Installers - Developer Guide

This guide explains how to build installers for macOS, Windows, and Android.

## Prerequisites

### All Platforms
- Python 3.11 or later
- Git
- Project source code

### macOS
- macOS 10.15 or later
- Xcode Command Line Tools
- PyInstaller: `pip install pyinstaller`
- create-dmg: `brew install create-dmg`
- Code signing certificate (optional, for distribution)

### Windows
- Windows 10 or later
- Visual Studio Build Tools or Visual Studio
- PyInstaller: `pip install pyinstaller`
- Inno Setup 6 (download from https://jrsoftware.org/isdl.php)
- Code signing certificate (optional, for distribution)

### Android
- Linux or macOS (recommended for building)
- Python 3.11
- Buildozer: `pip install buildozer`
- Android SDK and NDK
- Java JDK 11 or later

## Building macOS Installer

### Step 1: Build Application Bundle

```bash
cd installers/macos
bash build_macos.sh
```

This creates a `.app` bundle in `build/macos/Ultimate System.app`

### Step 2: Create PKG Installer

```bash
bash create_pkg.sh
```

This creates `UltimateSystem-1.0.0.pkg` in `build/macos/`

### Step 3: Create DMG Installer

```bash
bash create_dmg.sh
```

This creates `UltimateSystem-1.0.0.dmg` in `build/macos/`

### Step 4: Code Signing (Optional)

To sign and notarize:

```bash
export SIGNING_IDENTITY="Developer ID Application: Your Name"
export APPLE_ID="your@email.com"
export APPLE_ID_PASSWORD="app-specific-password"
export TEAM_ID="YOUR_TEAM_ID"
bash sign_and_notarize.sh
```

## Building Windows Installer

### Step 1: Build Executable

```cmd
cd installers\windows
build_windows.bat
```

This creates the executable in `build/windows/dist/UltimateSystem/`

### Step 2: Create Installer

```cmd
build_installer.bat
```

This creates `UltimateSystem-Setup-1.0.0.exe` in `build/windows/`

### Step 3: Code Signing (Optional)

To sign the installer:

```cmd
set SIGNING_CERT=path\to\certificate.pfx
set SIGNING_PASSWORD=your_password
sign_installer.bat
```

## Building Android APK

### Step 1: Setup Buildozer

```bash
cd installers/android
# Edit buildozer.spec if needed
```

### Step 2: Build APK

```bash
bash build_apk.sh
```

This creates the APK in `build/android/`

### Step 3: Sign APK (Optional)

```bash
export KEYSTORE_PASSWORD=your_password
export KEY_PASSWORD=your_password
bash sign_apk.sh
```

## Building All Platforms

### macOS/Linux

```bash
cd installers
bash build_all.sh
```

### Windows

```cmd
cd installers
build_all.bat
```

## CI/CD Automated Builds

The project includes GitHub Actions workflows for automated builds.

### Setup

1. Push code to GitHub
2. Create a tag: `git tag v1.0.0 && git push --tags`
3. GitHub Actions will automatically build installers

### Secrets Required

For full functionality, set these GitHub secrets:

**macOS:**
- `SIGNING_IDENTITY`: Code signing identity
- `APPLE_ID`: Apple Developer account email
- `APPLE_ID_PASSWORD`: App-specific password
- `TEAM_ID`: Apple Developer team ID

**Windows:**
- `SIGNING_CERT`: Base64 encoded certificate
- `SIGNING_PASSWORD`: Certificate password

**Android:**
- `KEYSTORE_PASSWORD`: Keystore password
- `KEY_PASSWORD`: Key password

## Code Signing Setup

### macOS

1. Get Apple Developer account
2. Create code signing certificate
3. Set environment variables (see above)

### Windows

1. Obtain code signing certificate
2. Export as .pfx file
3. Set environment variables (see above)

### Android

1. Generate keystore:
```bash
keytool -genkey -v -keystore ultimate_system.keystore -alias ultimatesystem -keyalg RSA -keysize 2048 -validity 10000
```

2. Set environment variables (see above)

## Troubleshooting

### PyInstaller Issues

**Missing modules:**
- Add to `hiddenimports` in spec file
- Or use `--hidden-import` flag

**Large file size:**
- Use `--exclude-module` to exclude unused modules
- Enable UPX compression

### macOS Issues

**Code signing errors:**
- Ensure certificate is valid
- Check entitlements.plist
- Verify Info.plist is correct

**Notarization failures:**
- Check Apple ID credentials
- Verify team ID is correct
- Check app bundle structure

### Windows Issues

**Inno Setup not found:**
- Install Inno Setup
- Update path in build_installer.bat

**Missing DLLs:**
- Install Visual C++ Redistributable
- Check PyInstaller includes all dependencies

### Android Issues

**Buildozer errors:**
- Install Android SDK and NDK
- Set ANDROID_HOME environment variable
- Check buildozer.spec configuration

**APK too large:**
- Exclude unused Python modules
- Use ProGuard for code shrinking
- Enable compression

## Best Practices

1. **Test on clean systems**: Always test installers on fresh installations
2. **Version numbers**: Update version numbers in all relevant files
3. **Code signing**: Always sign installers for distribution
4. **Checksums**: Generate and verify checksums for all installers
5. **Documentation**: Keep installation guides up to date

## File Locations

### Build Outputs

- macOS: `build/macos/`
- Windows: `build/windows/`
- Android: `build/android/`

### Configuration Files

- macOS: `installers/macos/Info.plist`, `entitlements.plist`
- Windows: `installers/windows/installer.iss`, `version_info.py`
- Android: `installers/android/buildozer.spec`

## Support

For build issues:
- Check troubleshooting section
- Review platform-specific documentation
- Check CI/CD logs for automated builds

