@echo off
REM Build Windows Installer using Inno Setup
REM This script compiles the Inno Setup installer

setlocal enabledelayedexpansion

set SCRIPT_DIR=%~dp0
set PROJECT_ROOT=%SCRIPT_DIR%..\..
set BUILD_DIR=%PROJECT_ROOT%\build\windows
set INNO_SETUP_DIR=C:\Program Files (x86)\Inno Setup 6

echo Building Windows Installer...

REM Check if executable exists
if not exist "%BUILD_DIR%\dist\UltimateSystem\UltimateSystem.exe" (
    echo Error: Executable not found. Please run build_windows.bat first.
    exit /b 1
)

REM Check if Inno Setup is installed
if not exist "%INNO_SETUP_DIR%\ISCC.exe" (
    echo Error: Inno Setup not found at %INNO_SETUP_DIR%
    echo Please install Inno Setup from https://jrsoftware.org/isdl.php
    exit /b 1
)

REM Compile installer
"%INNO_SETUP_DIR%\ISCC.exe" "%SCRIPT_DIR%installer.iss"

if errorlevel 1 (
    echo Error: Installer compilation failed
    exit /b 1
)

echo.
echo Windows Installer built successfully!
echo Location: %BUILD_DIR%\UltimateSystem-Setup-1.0.0.exe

endlocal

