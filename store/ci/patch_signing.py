#!/usr/bin/env python3
"""Patch android/app/build.gradle: add release signingConfig from env vars and
turn off R8 minify (keeps memory low on small runners).

Usage: python3 patch_signing.py <android_dir>
Env: KEYSTORE_FILE, ANDROID_KEYSTORE_PASSWORD, KEY_ALIAS (default upload)
"""
import os
import sys

android_dir = sys.argv[1]
path = os.path.join(android_dir, "app", "build.gradle")
s = open(path).read()

if "signingConfigs" not in s:
    s = s.replace(
        """    buildTypes {
        release {
            minifyEnabled true
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
        }
    }""",
        """    signingConfigs {
        release {
            storeFile file(System.getenv("KEYSTORE_FILE") ?: "upload-keystore.jks")
            storePassword System.getenv("ANDROID_KEYSTORE_PASSWORD")
            keyAlias System.getenv("KEY_ALIAS") ?: "upload"
            keyPassword System.getenv("ANDROID_KEY_PASSWORD") ?: System.getenv("ANDROID_KEYSTORE_PASSWORD")
        }
    }
    buildTypes {
        release {
            signingConfig signingConfigs.release
            minifyEnabled false
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
        }
    }""",
    )
    s = s.replace("minifyEnabled true", "minifyEnabled false")
    open(path, "w").write(s)
print("patched:", "signingConfigs" in s)
