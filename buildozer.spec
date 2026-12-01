
[app]

title = My Word Reader

package.name = mywordreader
package.domain = org.mustapha

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas

version = 0.1

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.archs = arm64-v8a, armeabi-v7a
android.api = 35
android.minapi = 23

android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1

