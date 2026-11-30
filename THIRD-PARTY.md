# Third-party software in GARNET

| Component | Terms and source |
| --- | --- |
| Flutter engine and Dart runtime | Flutter and Dart BSD-style licenses. Generated third-party notices ship with the app assets. [Flutter source](https://github.com/flutter/flutter/tree/ae9b586f34a8443573f82ef57c3bf914a908cbf7) · [Dart source](https://github.com/dart-lang/sdk) |
| FFmpeg 9.1 | LGPL build with the audio allowlist. The Windows ZIP includes the license, upstream source and applied vcpkg patches and configuration. The Android APK includes the LGPL license and ships alongside the upstream source. On iOS the app loads the signed or unsigned build's dynamic `GarnetAudio.framework`, containing the FFmpeg audio components and the native bridge. The iOS build script supplies the upstream source alongside the archive. The repository contains the bridge source and `tools/build-ios-audio.sh` to rebuild the framework, including with an ABI-compatible modified FFmpeg build. Device deployment of a replacement requires signing the app and its framework. [FFmpeg source](https://github.com/FFmpeg/FFmpeg/tree/n9.1) · [FFmpeg licensing](https://ffmpeg.org/legal.html) |
| SQLite and Dart sqlite3 | SQLite is provided under its public-domain dedication. The Dart sqlite3 package is MIT. [SQLite](https://www.sqlite.org/copyright.html) · [sqlite3 Dart package](https://pub.dev/packages/sqlite3/license) |
| desktop_drop, file_selector, ffi, crypto and path | Package licenses appear in Flutter’s notices. Direct and transitive versions and integrity hashes are pinned in pubspec.lock. [Dart and Flutter packages](https://pub.dev) |
| Visual C++ runtime | Microsoft redistributable runtime files are subject to the Visual Studio redistribution terms. [Microsoft Visual C++ redistribution](https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files) |

vcpkg and its build-only tooling do not run inside GARNET. GARNET ships its acquisition code as part of the app.
