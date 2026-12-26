# Xorsound Debug

[![Download Debug](https://img.shields.io/badge/DOWNLOAD-DEBUG%20v0.1.3-76B2D3?style=for-the-badge&logo=apple&logoColor=101114)](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Debug-v0.1.3.fbskin)
[![Source bundle](https://img.shields.io/badge/SOURCE-ZIP-86878E?style=for-the-badge&logo=github)](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Debug-v0.1.3.zip)

A separate diagnostic skin for **foobar2000 Mobile**. Unlike Xorsound Dark, this is a dense test screen intended for skin developers, not everyday listening. It is a real native format-2 skin, not a mockup, plugin or replacement for the music player.

## Download and install

| File | Description |
| --- | --- |
| [Xorsound-Debug-v0.1.3.fbskin](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Debug-v0.1.3.fbskin) | Install directly |
| [Xorsound-Debug-v0.1.3.zip](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Debug-v0.1.3.zip) | Editable layouts, PNG assets and packager; also contains the installable skin |
| [SHA-256 checksums](../dist/SHA256SUMS.txt) | Verify downloads |

Save the .fbskin to Files on iPhone, then select **Choose Skin → Browse for skin file…** in foobar2000 Mobile. To return to the everyday skin, choose Xorsound Dark or a built-in skin. If direct download fails, extract the ZIP in Files and import the included .fbskin instead.

## What it tests

| Area | Coverage |
| --- | --- |
| Playback actions | playnpause, play, pause, stop, skipnext, skipback, menu, repeat, shuffle, onetrack, stopaftercurrent |
| Button states | normal, hot, alternate, alt-hot |
| Sliders | native and layered seek; native and layered volume |
| Artwork | current (`main`) and next (`next`) |
| Static image | PNG calibration square and circle, for asset dimensions, scaling and transparency |
| Metadata | title, artist, album, album artist, year, genre, label, track/disc numbers, common and optional raw tags, multi-value tags |
| Audio and file properties | codec, bitrate, sample rate, bit depth, channel count, size, duration, path, filename, encoder/tool, MD5, cue information and more |
| ReplayGain | album/track gain and peak probes |
| Live data | current position, total and remaining time, volume percentage and system clock |
| Context probes | playlist, queue, playback state and component/statistics fields |
| Other info sources | next-playing metadata, static now-playing metadata and current metadata |

The screen includes **210 information probes** (including four summary lines), 11 action buttons, four slider configurations and nine layout definitions. The probes include speculative desktop-style or optional metadata fields; this is **not** a guarantee that every listed field is supported on Mobile. The skin engine cannot enumerate arbitrary tag names. A blank or a dash means a value was unavailable in the current playback context, not necessarily that the tag or feature is unsupported.

### Native versus layered sliders

- **Native:** one position or volume element draws the bar, fill and thumb. The engine can use different travel ranges for fill and thumb.
- **Layered:** two synchronized elements overlap. One draws the fill/bar with a transparent thumb; the other draws the thumb with transparent bars. Insetting the fill track by half the thumb canvas helps align its boundary with the thumb centre at both ends.
- The layered approach is a layout technique, not an additional built-in foobar2000 action.

### What changed in v0.1.3

- Button PNGs are drawn for each actual button rectangle rather than scaling a shared 480×180 bitmap into different aspect ratios.
- Slider thumb canvases and widget height use matching 54-unit geometry.
- The iPhone 15 `portrait-short` layout includes a small pre-compensation for the measured difference between horizontal and vertical screen scaling.
- All existing information probes and controls are retained.

### Device observations

The split Controls/Data builds (0.1.1) and the combined build (0.1.2) were successfully loaded on iPhone 15. The corrected 0.1.3 geometry was then tested and accepted by the project owner. The active layout on that device is `portrait-short` (1125×2250). Other defined aspect ratios are not independently verified.

Observed with a FLAC track over SMB: current and next cover artwork, title/artist, codec, sample rate, bit depth, file size, duration, system clock, volume percentage and the next track's title, artist, bitrate and other properties. The standard desktop-style playlist/statistics fields and the tested ReplayGain fields returned empty values in that playback context. Try several files and formats before interpreting results.

**Privacy:** the diagnostic screen can show full file paths, server names/addresses and tags. Redact those details before sharing screenshots or issue reports publicly.

## Build from source

Extract the source ZIP. Run `python3 build.py` in the extracted folder. It packs the editable `src/Xorsound-Debug-013/` layout files and PNGs into the native .fbskin, retaining UTF-16 LE with BOM, validating asset references and ZIP integrity. The supplied source reproduces the tested package byte-for-byte.

See the [main Xorsound Dark README](../README.md) for the everyday skin. Debug releases do not change the standard skin.
