# GARNET build validation

## iOS 0.1.1

The unsigned device build targets ARM64 on iOS and iPadOS 17 and later. GitHub Actions compiled the IPA with Xcode 26.6, then verified the archive, SHA-256 checksum, bundle metadata, and ARM64 executables before attaching it to the preview release. [iOS build](https://github.com/sifat1725/GARNET/actions/runs/46420785157) · [Artifact verification](https://github.com/sifat1725/GARNET/actions/runs/46422099925) · [Preview release](https://github.com/sifat1725/GARNET/releases/tag/v0.1.1)

| Check | Evidence |
| --- | --- |
| Shared-code regression | Dart analysis passed, along with all 16 existing tests covering library operations, download validation and recovery, codecs, and Windows playback. The ARM64 and x86-64 Android release also compiled. |
| Native audio buffer | A C++ fixture checked stereo conversion, wraparound, pause reset, underflow padding, and ordering over one million frames transferred between threads. Apple audio APIs were outside the fixture. |
| Build setup | Parsed the Swift source, Xcode project, and property lists. Shell syntax checks passed, and the FFmpeg download matched the expected SHA-256. The unsigned build script reported the macOS and Xcode requirement on Windows. |

Simulator and physical device checks still need to cover Files import and folder rescan, offline playback and queue restore, background controls, route changes, Audio Lab, and a live download. AltStore Classic or another Apple provisioning setup can sign the device archive before installation.

## Android 0.1.1

The locally signed test APK targets Android 11 and later on ARM64 and x86-64. Android build tools verified the package signature, native library entries, and 16 KiB APK alignment. The APK installed on a fresh Android 16 x86-64 emulator. A subsequent installation using the same signing key retained the catalog.

| Check | Evidence |
| --- | --- |
| Offline library and queue | Imported a FLAC using the Files picker with Wi-Fi and mobile data disabled. Folder import indexed Opus and WMA files. After a force-stop and offline relaunch, the persisted folder grant picked up a newly added AIFF file. |
| Playback and background controls | The FLAC advanced while the player was open and while the launcher was in front. Android's media session dispatched pause and play. The app reopened paused around 0:10 with the title and queue restored. |
| Downloads | The live Internet Archive review offered original WAV, FLAC and MP3 variants. The selected 7.5 MiB MP3 completed and played from Transfers. The separate interrupted WAV transfer reopened in the paused state with 29.1 MiB recorded. [DIPWALTZ by JP Nyman](https://archive.org/details/clockwise-works-dipwaltz) |
| Shared-code regression | All 16 Windows tests passed after the Android port, including codec fixtures, WASAPI playback, crossfade, Purist negotiation, live authorized downloads, resumable transfers, and catalog features. |

Physical ARM64 devices, exclusive routes, Bluetooth and USB behavior, and bit-perfect output need hardware validation. The package is signed with a local test key for sideloading. YouTube playback and audio saving require separate service integration.

## Windows 0.1.1

The Windows x64 release built successfully, Dart analysis passed, and all 16 tests passed. In the live Internet Archive test, GARNET read the license and file list for DIPWALTZ, selected the hosted MP3, downloaded it over HTTPS, indexed it with its source page, and started playback through Windows audio. Additional fixtures verified album track grouping, original-first format ordering, file-specific links, and handling of private files, restricted items, and unsupported licenses. [DIPWALTZ by JP Nyman](https://archive.org/details/clockwise-works-dipwaltz)

## Windows 0.1.0

The 0.1.0 x64 release was built with Flutter 3.50.1, Visual Studio Build Tools 2022 17.14.45, Windows SDK 10.0.26100, and the isolated audio-only FFmpeg 9.1 build. All 12 Dart and Windows integration tests passed on the Windows 11 x64 test PC.

| Check | Evidence |
| --- | --- |
| Release build | Dart analysis passed. The Windows release linked and a fresh copy of the ZIP opened on the test PC with the application-local runtime files and a fresh catalog. |
| Playback and codec fixtures | WAV, AIFF, FLAC, ALAC, MP3, ADTS AAC, M4A AAC, Ogg Opus, Ogg Vorbis, and WMA v2 were recognized. Windows shared playback advanced, paused, sought and continued to the next track. A crossfade started the following track before the boundary. Video with audio and invalid files were rejected. |
| Lossless and ReplayGain fixtures | WAV, AIFF, FLAC and ALAC decoded to the same 352,800 reference PCM samples per file. Track gain, album gain and peak-based clipping prevention matched the fixture expectations. |
| Output routing | Shared WASAPI loopback measured a zero-frame gap at one same-rate transition at 192 kHz. Purist negotiated exclusive 44.1 kHz on the PC’s speakers. These tests cover the Windows output path. Physical DAC sample equality needs separate measurement. |
| Windows media controls | The extracted app published its track through Windows' media session API and responded to pause and play commands. |
| Downloader | A public-domain HTTPS audio fixture downloaded, decoded and appeared in the library. A controlled connection test exercised cancellation, strong-validator range resume, duplicate content, and rejection of invalid audio. [Public-domain fixture](https://github.com/mshark1/audio-mcp-assets) |
| Catalog and UI | Tests covered search, reversible edits, favorites, playlists and LRC parsing. The app imported a local WAV through the Windows picker and played it. The final ZIP reopened the saved track and queue paused at the saved position. A fresh-profile app window appeared in 1.14 seconds in one launch observation on this PC. |
| Search spot check | A synthetic catalog of 50,000 tracks and 30 measured queries with 50 matches each gave a packaged SQLite query p95 of 0.26 ms. This measures database query time on the test PC. |

Windows Sandbox failed before the application ran because the host Sandbox component could not load WinRT.Runtime. The clean-machine network-disabled check, physical device unplug check and full PRD performance and soak measurements remain open. The official YouTube metadata integration needs a configured API key for a live check. ReplayGain uses embedded gain tags in this build. Local gain analysis for untagged music remains open.

The GitHub Actions workflow is included for later publication. Build and validation took place locally.
