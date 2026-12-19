
[app]

title = FOOD HOUSE
package.name = foodhouse
package.domain = org.foodhouse

source.dir = .
source.include_exts = py,kv,png,jpg,ttf,atlas

version = 1.0

requirements = python3,kivy,arabic-reshaper,python-bidi==0.4.2

orientation = portrait
fullscreen = 0

android.permissions = INTERNET

android.api = 35
android.minapi = 23

android.archs = arm64-v8a

[buildozer]

log_level = 2
