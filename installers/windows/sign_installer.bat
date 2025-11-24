@echo off
REM Sign Windows Executable and Installer
REM This script signs the executable and installer using signtool

setlocal enabledelayedexpansion

set SCRIPT_DIR=%~dp0
set BUILD_DIR=%SCRIPT_DIR%..\..\build\windows
set EXE_PATH=%BUILD_DIR%\dist\UltimateSystem\UltimateSystem.exe
set INSTALLER_PATH=%BUILD_DIR%\UltimateSystem-Setup-1.0.0.exe

REM Configuration (set these environment variables or modify here)
set SIGNING_CERT=%SIGNING_CERT%
set SIGNING_PASSWORD=%SIGNING_PASSWORD%
set TIMESTAMP_URL=http://timestamp.digicert.com

echo Signing Windows Executable and Installer...

REM Check if signtool is available
where signtool >nul 2>&1
if errorlevel 1 (
    echo Error: signtool not found. Please install Windows SDK.
    exit /b 1
)

if "%SIGNING_CERT%"=="" (
    echo Warning: SIGNING_CERT not set. Skipping code signing.
    echo To sign, set SIGNING_CERT and SIGNING_PASSWORD environment variables.
    echo Example: set SIGNING_CERT=path\to\certificate.pfx
    exit /b 0
)

REM Sign executable
if exist "%EXE_PATH%" (
    echo Signing executable...
    signtool sign /f "%SIGNING_CERT%" /p "%SIGNING_PASSWORD%" /t "%TIMESTAMP_URL%" "%EXE_PATH%"
    if errorlevel 1 (
        echo Error: Failed to sign executable
        exit /b 1
    )
    echo Executable signed successfully
)

REM Sign installer
if exist "%INSTALLER_PATH%" (
    echo Signing installer...
    signtool sign /f "%SIGNING_CERT%" /p "%SIGNING_PASSWORD%" /t "%TIMESTAMP_URL%" "%INSTALLER_PATH%"
    if errorlevel 1 (
        echo Error: Failed to sign installer
        exit /b 1
    )
    echo Installer signed successfully
)

echo.
echo Code signing completed successfully!

endlocal

