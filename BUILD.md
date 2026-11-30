# Building GARNET

## Build Windows x64

Use Flutter **3.50.1** at `ae9b586f34a8443573f82ef57c3bf914a908cbf7`, Visual Studio Build Tools 2022 **17.14.45** with **Desktop development with C++**, Windows SDK **10.0.26100**, and vcpkg commit `ba33ef1a2fb3c6519e819cd767bb8fd1677f1323`. The pinned vcpkg FFmpeg **9.1** port is restricted to audio in `tools/build-ffmpeg.ps1`.

With Flutter on the path, bootstrap the pinned vcpkg checkout with `bootstrap-vcpkg.bat -disableMetrics`, then run the following from the GARNET checkout.

```powershell
flutter doctor -v
flutter pub get --enforce-lockfile
./tools/build-ffmpeg.ps1 -VcpkgRoot 'C:/path/to/vcpkg' -BuildRoot 'C:/path/to/build-work'
flutter analyze --no-pub
flutter test --no-pub
flutter build windows --release --no-pub
```

Replace the two path arguments with your checkout and a scratch directory. Runtime files are in `build/windows/x64/runner/Release`. Use `tools/package.ps1` to create a ZIP with matching FFmpeg source and a checksum.

## Build Android

Use the Flutter pin above, JDK 21, Android SDK 36, Build Tools 36.0.0, NDK 28.2.13676358, and CMake 3.22.1. The Gradle wrapper and plugin versions are pinned in `android/`. Use unmodified FFmpeg 9.1 sources from the [FFmpeg n9.1 tag](https://github.com/FFmpeg/FFmpeg/tree/n9.1). In a POSIX shell with `make` and a host C compiler, run from the GARNET checkout.

```sh
sh tools/build-android-audio.sh /path/to/ffmpeg-9.1 /path/to/ndk/toolchains/llvm/prebuilt/linux-x86_64 /path/to/scratch "$PWD"
flutter pub get --enforce-lockfile
flutter build apk --release --target-platform=android-arm64,android-x64 --no-pub
```

On Windows, use MSYS2 for the audio build and the NDK's `windows-x86_64` host directory. With the Visual Studio x64 compiler environment active, set `GARNET_HOST_CC="sh $PWD/tools/msvc-host-cc.sh"` for the Bash build. Set `GARNET_ANDROID_KEYSTORE`, `GARNET_ANDROID_STORE_PASSWORD`, and `GARNET_ANDROID_KEY_PASSWORD` for an installable release signed with the keystore's `garnet` alias. The release APK is written to `build/app/outputs/flutter-apk/`.

Android uses the system Files picker and copies imports into the app's private storage. Rescan updates copies from folders granted through the picker. Downloads, the library, and playlist edits are local to the installation. Android's platform MediaSession and a foreground service expose background media controls. AAudio connects the shared native audio engine to the Android route. Audio Lab reports the negotiated route and any exclusive-output fallback.

## Build unsigned iOS ARM64

Run this command from the repository root on a Mac with Xcode, the iOS SDK, and the Flutter pin above.

```sh
bash tools/build-ios-unsigned.sh
```

The script verifies the FFmpeg source archive, builds the audio framework, and packages the ARM64 app under `dist/GARNET-0.1.1-iOS-unsigned.ipa` with a SHA-256 checksum and corresponding FFmpeg source. The manual **Unsigned iOS ARM64** workflow runs the same command on a macOS runner. An iPhone or iPad requires a valid signature and provisioning before it can install a device build. [Flutter iOS setup](https://docs.flutter.dev/platform-integration/ios/setup) · [Apple device builds](https://developer.apple.com/documentation/xcode/distributing-apps-to-your-development-devices)

For a simulator build, extract the same FFmpeg 9.1 source, run `bash tools/build-ios-audio.sh /path/to/ffmpeg-9.1 /path/to/scratch iphonesimulator`, then run `flutter pub get --enforce-lockfile` and `flutter run -d <simulator-id>` on that Mac.

iOS uses managed copies from Files and security-scoped folder bookmarks, AVAudioEngine playback, the system audio route picker, and Now Playing media controls. In iOS Purist Mode, GARNET requests the source sample rate and bypasses its DSP. iOS controls the route and mixer. The downloader supports the same authorized sources while GARNET is active, with validator-based transfer recovery after an interruption.

## Verify

The standard tests cover search, edit overrides, playlists, queue storage, LRC, URL safety and YouTube link classification. To run the native tests, use an FFmpeg CLI with normal audio encoders to generate fixture tones.

```powershell
./tools/make-fixtures.ps1 -Ffmpeg 'C:/path/to/ffmpeg.exe' -Output 'C:/path/to/fixtures'
$env:GARNET_NATIVE_DLL = (Resolve-Path './build/windows/x64/runner/Release/garnet_native.dll').Path
$env:Path = (Split-Path -Parent $env:GARNET_NATIVE_DLL) + ';' + $env:Path
$env:GARNET_CODEC_FIXTURES = 'C:/path/to/fixtures'
$env:GARNET_TEST_AUDIO = '1'
flutter test --no-pub
```

Use `GARNET_TEST_AUDIO=1` on a host with an active audio endpoint. Set `GARNET_TEST_DIRECT_URL` to an authorized public audio fixture URL to include the transfer test. Tests and development may use `GARNET_DATA_DIR` to isolate app state.

See [platform validation](VALIDATION.md) for the results and coverage limits, and [third-party notices](THIRD-PARTY.md) for runtime dependencies and corresponding source.
