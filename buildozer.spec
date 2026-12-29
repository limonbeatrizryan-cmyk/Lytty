[app]
title = Lytty
package.name = lytty
package.domain = org.lytty
source.dir = .
source.include_exts = py
version = 0.1
requirements = python3,kivy==2.3.0,pyjnius
orientation = landscape
fullscreen = 1
android.permissions = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.ndk = 25b
[buildozer]
log_level = 2