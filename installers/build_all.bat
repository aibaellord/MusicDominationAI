@echo off
REM Build All Platforms (Windows)
REM This script builds installers for Windows platform

setlocal enabledelayedexpansion

set SCRIPT_DIR=%~dp0
set PROJECT_ROOT=%SCRIPT_DIR%..

echo ==========================================
echo Building All Platform Installers
echo ==========================================
echo.

REM Build Windows
echo Building Windows installer...
cd /d "%SCRIPT_DIR%windows"
call build_windows.bat
call build_installer.bat
echo Windows build complete
echo.

echo ==========================================
echo Build Complete!
echo ==========================================
echo.
echo Installers are located in:
echo   Windows: %PROJECT_ROOT%\build\windows\

endlocal

