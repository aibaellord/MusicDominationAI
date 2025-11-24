@echo off
REM Build Windows Executable
REM This script builds the Ultimate System as a Windows executable

setlocal enabledelayedexpansion

set SCRIPT_DIR=%~dp0
set PROJECT_ROOT=%SCRIPT_DIR%..\..
set BUILD_DIR=%PROJECT_ROOT%\build\windows
set APP_NAME=UltimateSystem

echo Building Windows Executable...
echo Project Root: %PROJECT_ROOT%
echo Build Dir: %BUILD_DIR%

REM Clean build directory
if exist "%BUILD_DIR%" rmdir /s /q "%BUILD_DIR%"
mkdir "%BUILD_DIR%"

REM Check if PyInstaller is installed
python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    python -m pip install pyinstaller
)

REM Create PyInstaller spec file
(
echo # -*- mode: python ; coding: utf-8 -*-
echo.
echo block_cipher = None
echo.
echo a = Analysis(
echo     ['ultimate_system/gui/main.py'],
echo     pathex=[],
echo     binaries=[],
echo     datas=[],
echo     hiddenimports=[
echo         'ultimate_system',
echo         'fastapi',
echo         'uvicorn',
echo         'pydantic',
echo         'PyQt6',
echo         'PyQt6.QtWebEngineWidgets',
echo         'PyQt6.QtCore',
echo         'PyQt6.QtGui',
echo         'PyQt6.QtWidgets',
echo     ],
echo     hookspath=[],
echo     hooksconfig={},
echo     runtime_hooks=[],
echo     excludes=[],
echo     win_no_prefer_redirects=False,
echo     win_private_assemblies=False,
echo     cipher=block_cipher,
echo     noarchive=False,
echo ^)
echo.
echo pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher^)
echo.
echo exe = EXE(
echo     pyz,
echo     a.scripts,
echo     a.binaries,
echo     a.zipfiles,
echo     a.datas,
echo     [],
echo     name='%APP_NAME%',
echo     debug=False,
echo     bootloader_ignore_signals=False,
echo     strip=False,
echo     upx=True,
echo     upx_exclude=[],
echo     runtime_tmpdir=None,
echo     console=False,
echo     icon=None,
echo     version='%SCRIPT_DIR%version_info.py'
echo ^)
) > "%BUILD_DIR%\ultimate_system.spec"

REM Build with PyInstaller
cd /d "%PROJECT_ROOT%"
pyinstaller --clean --noconfirm "%BUILD_DIR%\ultimate_system.spec"

echo.
echo Windows Executable built successfully!
echo Location: %BUILD_DIR%\dist\%APP_NAME%.exe

endlocal

