# macOS Installation Guide

## System Requirements

- macOS 10.15 (Catalina) or later
- 4 GB RAM minimum (8 GB recommended)
- 500 MB free disk space
- Internet connection (for initial setup)

## Installation Methods

### Method 1: DMG Installer (Recommended)

1. Download the `UltimateSystem-1.0.0.dmg` file
2. Double-click the DMG file to open it
3. Drag the "Ultimate System" application to your Applications folder
4. Eject the DMG
5. Open Applications and launch "Ultimate System"

### Method 2: PKG Installer

1. Download the `UltimateSystem-1.0.0.pkg` file
2. Double-click the PKG file
3. Follow the installation wizard
4. Click "Install" when prompted
5. Enter your administrator password if required
6. Launch from Applications folder

## First Launch

1. Open "Ultimate System" from Applications
2. The application will start the web dashboard
3. A browser window will open automatically
4. If it doesn't open, navigate to `http://127.0.0.1:8080`

## Troubleshooting

### Application Won't Open

If macOS shows a security warning:

1. Go to System Preferences > Security & Privacy
2. Click "Open Anyway" next to the security message
3. Or right-click the app and select "Open"

### Port Already in Use

If port 8080 is already in use:

1. Quit the application
2. Check for other applications using port 8080
3. Restart the application

### Code Signature Issues

If you see code signature warnings:

1. The application may need to be notarized
2. Contact support for a properly signed version
3. Or build from source with your own signing certificate

## Uninstallation

### Remove Application

1. Open Applications folder
2. Drag "Ultimate System" to Trash
3. Empty Trash

### Remove Configuration Files

Configuration files are stored in:
- `~/Library/Application Support/UltimateSystem/`
- `~/Library/Preferences/com.ultimatesystem.app.plist`

To completely remove:
```bash
rm -rf ~/Library/Application\ Support/UltimateSystem/
rm ~/Library/Preferences/com.ultimatesystem.app.plist
```

## System Tray

The application runs in the system tray. To access:

1. Click the system tray icon
2. Select "Show" to open the window
3. Select "Quit" to exit

## Auto-Start on Boot

To enable auto-start:

1. System Preferences > Users & Groups
2. Select your user
3. Click "Login Items"
4. Add "Ultimate System"

## Support

For issues or questions:
- Check the troubleshooting section above
- Review the developer guide
- Contact support

