# Windows Installation Guide

## System Requirements

- Windows 10 or later (64-bit)
- 4 GB RAM minimum (8 GB recommended)
- 500 MB free disk space
- Internet connection (for initial setup)

## Installation

### Step 1: Download Installer

1. Download the `UltimateSystem-Setup-1.0.0.exe` file
2. Save it to a location you can easily find (e.g., Downloads folder)

### Step 2: Run Installer

1. Double-click the installer file
2. If Windows shows a security warning, click "More info" then "Run anyway"
3. The installation wizard will start

### Step 3: Follow Installation Wizard

1. Click "Next" on the welcome screen
2. Review the license agreement and click "I Agree"
3. Choose installation location (default is recommended)
4. Select additional tasks:
   - Create desktop shortcut (recommended)
   - Create start menu entry (recommended)
5. Click "Install"
6. Wait for installation to complete
7. Click "Finish"

## First Launch

1. Launch "Ultimate System" from Start Menu or Desktop shortcut
2. The application will start the web dashboard
3. A browser window will open automatically
4. If it doesn't open, navigate to `http://127.0.0.1:8080`

## Troubleshooting

### Windows Defender SmartScreen Warning

If Windows shows a SmartScreen warning:

1. Click "More info"
2. Click "Run anyway"
3. This is normal for unsigned applications

### Port Already in Use

If port 8080 is already in use:

1. Close the application
2. Check for other applications using port 8080
3. Restart the application

### Firewall Blocking

If the application can't start:

1. Windows Defender Firewall may be blocking it
2. Allow the application through the firewall when prompted
3. Or manually add an exception in Windows Defender

### Missing DLL Errors

If you see DLL errors:

1. Install Microsoft Visual C++ Redistributable
2. Download from Microsoft's website
3. Install both x64 and x86 versions

## Uninstallation

### Remove Application

1. Open Settings > Apps
2. Find "Ultimate System"
3. Click "Uninstall"
4. Follow the uninstall wizard

Or:

1. Open Control Panel > Programs and Features
2. Find "Ultimate System"
3. Click "Uninstall"

### Remove Configuration Files

Configuration files are stored in:
- `%APPDATA%\UltimateSystem\`
- `%LOCALAPPDATA%\UltimateSystem\`

To completely remove:
1. Delete the folders above
2. Remove registry entries (if any)

## System Tray

The application runs in the system tray. To access:

1. Click the system tray icon (may be hidden, click the up arrow)
2. Right-click the icon
3. Select "Show" to open the window
4. Select "Quit" to exit

## Auto-Start on Boot

To enable auto-start:

1. Press Win+R
2. Type `shell:startup` and press Enter
3. Create a shortcut to "Ultimate System" in this folder

Or:

1. Open Task Manager (Ctrl+Shift+Esc)
2. Go to "Startup" tab
3. Find "Ultimate System"
4. Enable it

## Support

For issues or questions:
- Check the troubleshooting section above
- Review the developer guide
- Contact support

