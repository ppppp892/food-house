[app]

title = FOOD HOUSE
package.name = foodhouse
package.domain = org.foodhouse

source.dir = .
source.include_exts = py,kv,png,jpg,ttf,atlas
source.exclude_dirs = .github,.buildozer,bin

version = 1.0

requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0,arabic-reshaper,python-bidi==0.4.2

orientation = portrait
fullscreen = 0

android.permissions = INTERNET

android.api = 34
android.minapi = 24
android.ndk = 25b
android.ndk_api = 24
android.accept_sdk_license = True

android.archs = arm64-v8a

[buildozer]

log_level = 2
