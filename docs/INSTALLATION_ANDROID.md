# Android Installation Guide

## System Requirements

- Android 5.0 (API level 21) or later
- 100 MB free storage space
- Internet connection (for client mode)
- ARM64 or ARMv7 processor

## Installation

### Method 1: Direct APK Installation

1. Download the `ultimatesystem-1.0.0-arm64-v8a-debug.apk` file to your Android device
2. Open the file manager and locate the APK file
3. Tap the APK file
4. If prompted, allow installation from unknown sources:
   - Go to Settings > Security
   - Enable "Unknown sources" or "Install unknown apps"
5. Tap "Install"
6. Wait for installation to complete
7. Tap "Open" to launch the app

### Method 2: Using ADB (Advanced)

1. Connect your Android device to your computer via USB
2. Enable USB debugging on your device
3. Open a terminal/command prompt
4. Run: `adb install ultimatesystem-1.0.0-arm64-v8a-debug.apk`

## First Launch

### Mode Selection

On first launch, you'll be prompted to select an operation mode:

#### Standalone Mode
- Runs locally with bundled backend
- No internet connection required
- Larger app size
- Limited features compared to full backend

#### Client Mode
- Connects to API server
- Requires internet connection or local network
- Full feature access
- Smaller app size

### Setting Up Client Mode

1. Select "Client Mode"
2. Enter API URL (default: `http://127.0.0.1:8000`)
3. For local network, use your computer's IP address
4. Tap "Connect"

## Using the App

### Dashboard

The main dashboard shows:
- System status
- Total systems count
- Total use cases
- Synergy amplification

### Executing Commands

1. Enter a command in the command field
2. Enter parameters as JSON (optional)
3. Tap "Execute"
4. View results in the result display

### Example Commands

**Control Reality:**
```json
Command: control_reality
Parameters: {"target": "market", "action": "engineer"}
```

**Get Status:**
- Status is automatically loaded on app start
- Tap refresh to reload

## Troubleshooting

### App Won't Install

**Unknown Sources:**
1. Go to Settings > Security
2. Enable "Unknown sources" or "Install unknown apps"
3. Try installing again

**Storage Space:**
1. Free up storage space
2. Delete unused apps or files
3. Try installing again

### Client Mode Connection Issues

**Cannot Connect to Server:**
1. Check that the API server is running
2. Verify the API URL is correct
3. Check network connectivity
4. Ensure firewall isn't blocking the connection

**Local Network Connection:**
1. Ensure device and server are on the same network
2. Use the server's local IP address (not 127.0.0.1)
3. Check that the server allows connections from your network

### App Crashes

1. Clear app data:
   - Settings > Apps > Ultimate System > Storage > Clear Data
2. Reinstall the app
3. Check device compatibility

### Performance Issues

1. Close other apps to free memory
2. Restart the device
3. Use client mode instead of standalone for better performance

## Switching Modes

To switch between modes:

1. Uninstall the app
2. Reinstall
3. Select the desired mode on first launch

Or:

1. Clear app data
2. Restart the app
3. Select the desired mode

## Uninstallation

1. Go to Settings > Apps
2. Find "Ultimate System"
3. Tap "Uninstall"
4. Confirm uninstallation

## Permissions

The app requires the following permissions:

- **Internet**: For client mode and API connections
- **Network State**: To check network connectivity
- **Storage**: To save configuration and data

These permissions are requested automatically when needed.

## Support

For issues or questions:
- Check the troubleshooting section above
- Review the developer guide
- Contact support

