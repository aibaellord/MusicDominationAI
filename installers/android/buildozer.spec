[app]

# Application title
title = Ultimate System

# Package name
package.name = ultimatesystem

# Package domain
package.domain = com.ultimatesystem

# Source directory
source.dir = .

# Source to include
source.include_exts = py,png,jpg,kv,atlas,json

# Application version
version = 1.0.0

# Application requirements
requirements = python3,kivy,requests,pyjnius

# Presplash
presplash.filename = %(source.dir)s/presplash.png

# Icon
icon.filename = %(source.dir)s/icon.png

# Orientation
orientation = portrait

# Fullscreen
fullscreen = 0

# Android API level
android.api = 30

# Minimum Android API level
android.minapi = 21

# Android SDK version
android.sdk = 30

# Android NDK version
android.ndk = 23b

# Android permissions
android.permissions = INTERNET,ACCESS_NETWORK_STATE,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# Android arch
android.archs = arm64-v8a, armeabi-v7a

# Python version
python.version = 3

# Python main entry point
python.main = ultimate_system/mobile/android/main.py

# Log level
log_level = 2

