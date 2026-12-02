# GARNET

GARNET is an offline-first music player and library for Windows, Android, iPhone, and iPad. Import your collection, organize it with playlists and filters, and listen without creating an account.

## Why I made it

GARNET brings the idea behind [Aurora Play](https://github.com/sifat1725/Aurora-Play) to music. Both are DIY media players built around local files, a playback queue, and a simple interface. GARNET adds a searchable music catalog, audio controls, and an optional downloader for authorized sources.

## Downloads

Find the installation files and SHA-256 checksums on the [Releases page](https://github.com/sifat1725/GARNET/releases).

| Platform | File | Install |
| --- | --- | --- |
| Windows 11 x64 | [GARNET-1.0.2-Windows-x64.zip](https://github.com/sifat1725/GARNET/releases/tag/v1.0.2) | Extract the entire ZIP, then open `GARNET.exe`. |
| Android 11 or later | [GARNET-1.0.2-Android.apk](https://github.com/sifat1725/GARNET/releases/tag/v1.0.2) | Open the signed APK on an ARM64 or x86-64 device. |
| iOS and iPadOS 17 or later | [GARNET-1.0.2-iOS-unsigned.ipa](https://github.com/sifat1725/GARNET/releases/tag/v1.0.2) | Import the device IPA in AltStore Classic or sign it with your own provisioning setup. |

These are preview builds. Windows uses an unsigned executable, Android uses a local test key, and iOS uses an unsigned ARM64 package. See [validation](VALIDATION.md) for tested behavior and hardware checks still pending.

## What it does

- **Library.** Import files or folders, search by title or artist, review duplicates, edit tags in the catalog, replace artwork, and view local or embedded lyrics. Create manual or smart playlists and import or export M3U.
- **Playback.** Resume with your saved queue and position. Use shuffle, repeat, media controls, a sleep timer, gapless playback, and crossfade.
- **Audio Lab.** Inspect source and output formats separately. Adjust parametric EQ and ReplayGain or bypass app DSP in Audio Purist Mode. Output options depend on the platform and the connected audio route.
- **Downloader.** Inspect YouTube Music, authorized direct HTTPS audio, or openly licensed Internet Archive links. Choose source audio, compatible AAC/M4A, 256 or 320 kbps MP3, 368 kbps target AAC/M4A, FLAC, or WAV. GARNET saves completed tracks to the local library. On iPhone the exported files also appear in Files.
- **YouTube Music.** Browse the embedded site in GARNET on Windows, Android, and iPhone. You can also jump to it from a link review.

Try the downloader with [DIPWALTZ by JP Nyman](https://archive.org/details/clockwise-works-dipwaltz).

## Source and build notes

The GitHub repository ships the project as a [source archive](https://github.com/sifat1725/GARNET/releases/download/v1.0.2/GARNET-1.0.2-mobile-source.zip). Extract it before following the build instructions.

- [Build on Windows, Android, and iOS](BUILD.md)
- [Validation and test coverage](VALIDATION.md)
- [Third-party notices and corresponding source](THIRD-PARTY.md)

GARNET’s own code is licensed under the [GNU General Public License v3.0](LICENSE) (`GPL-3.0-only`). Bundled dependencies retain their respective licenses.
