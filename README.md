<div align="center">

# Xorsound Dark

**A clean, artwork-first dark skin for foobar2000 Mobile.**

Designed around iPhone 15 · Made for music lovers and large local libraries

[![Download skin](https://img.shields.io/badge/DOWNLOAD-v0.4.6-76B2D3?style=for-the-badge&logo=apple&logoColor=101114)](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Dark-v0.4.6.fbskin)
[![Source bundle](https://img.shields.io/badge/SOURCE-ZIP-86878E?style=for-the-badge&logo=github)](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Dark-v0.4.6.zip)

![Platform](https://img.shields.io/badge/platform-iOS-101114?style=flat-square&logo=apple)
![Format](https://img.shields.io/badge/skin-.fbskin-76B2D3?style=flat-square)
![Version](https://img.shields.io/badge/version-0.4.6-101114?style=flat-square)

<img src="docs/screenshots/now-playing-v0.4.2.jpg" width="270" alt="Xorsound Dark on iPhone 15, with Moods album artwork" />&nbsp;&nbsp;<img src="docs/screenshots/now-playing-v0.4.3.webp" width="270" alt="Xorsound Dark on iPhone 15 with Kraak and Smaak album artwork" />

<sub>Real iPhone 15 screenshots from development builds 0.4.2 and 0.4.3. Version 0.4.6 includes subsequent control and timer refinements.</sub>

</div>

---

## Download

| File | Description |
| :--- | :--- |
| **[Xorsound-Dark-v0.4.6.fbskin](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Dark-v0.4.6.fbskin)** | Ready-to-install skin, no extraction required |
| [Xorsound-Dark-v0.4.6.zip](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Dark-v0.4.6.zip) | Skin, editable layout files, PNG assets, SVG references and build script |
| [SHA-256 checksums](dist/SHA256SUMS.txt) | Verify the downloads |

## Xorsound Debug — developer / diagnostic skin

[![Download Debug](https://img.shields.io/badge/DOWNLOAD-DEBUG%20v0.1.3-76B2D3?style=for-the-badge&logo=apple&logoColor=101114)](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Debug-v0.1.3.fbskin)
[![Debug source bundle](https://img.shields.io/badge/DEBUG-SOURCE%20ZIP-86878E?style=for-the-badge&logo=github)](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Debug-v0.1.3.zip)

**A separate native skin for exploring the foobar2000 Mobile skin engine.** It is intentionally dense: 210 data probes, 11 action buttons, native/layered position and volume sliders, current/next artwork, and a PNG calibration image, all on one screen. Use it to inspect tag availability, audio properties, next-playing metadata, button states, rendering behaviour and slider alignment.

| File | Description |
| :--- | :--- |
| **[Xorsound-Debug-v0.1.3.fbskin](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Debug-v0.1.3.fbskin)** | Install directly alongside Xorsound Dark |
| [Xorsound-Debug-v0.1.3.zip](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Debug-v0.1.3.zip) | Editable source, reproducible packager and included skin |

**v0.1.3:** corrected stretched button text and oval slider thumbs by drawing assets for the actual element dimensions, matching slider heights to their PNG canvases and applying the measured iPhone 15 calibration. Blank fields are probes, not proof of missing features. Tested on iPhone 15; other layouts are not independently verified.

See the **[Xorsound Debug README](debug/README.md)** for all probe categories, action names, native-versus-layered geometry, build instructions and device observations. Debug can display private file paths and server addresses; redact them before posting screenshots.

## Features

- **Artwork first** — large cover artwork with rounded corners and a minimal vinyl placeholder when no cover is available.
- **Clean typography** — left-aligned text with fixed-size title and filename fallback for untagged files.
- **Audio details** — codec, bit depth or bitrate where available, and sample rate.
- **Playback control** — previous, play/pause, next, seek, volume, repeat, shuffle and menu.
- **Calibrated sliders** — aligned seek and volume tracks, circular thumbs and rounded bar ends.
- **Dark palette** — near-black background, off-white text and subdued secondary controls.
- **Native skin format** — works within the foobar2000 Mobile skin engine, with the app's original folder browsing and playback behavior.

| Background | Primary text | Secondary text | Muted controls | Accent palette |
| :---: | :---: | :---: | :---: | :---: |
| `#101114` | `#F4F4F5` | `#A6A7AE` | `#86878E` | `#76B2D3` |

## Install on iPhone

1. Install [foobar2000 Mobile from the App Store](https://apps.apple.com/app/foobar2000/id1072807669).
2. Download the [skin file](https://github.com/splastiq/xorsound-dark/raw/refs/heads/main/dist/Xorsound-Dark-v0.4.6.fbskin) and save it to **Files** on your iPhone.
3. In foobar2000, open **Choose Skin** and select **Browse for skin file…**.
4. Choose `Xorsound-Dark-v0.4.6.fbskin` and select the imported skin if prompted.

If downloading directly does not work on iOS, download the ZIP bundle, extract it in Files, and import the included `.fbskin`.

## What's new in 0.4.6

- The right-hand playback timer displays the **total track duration**.
- The inactive menu icon uses the same muted grey as the inactive repeat and shuffle icons.
- Includes earlier iterations of the aligned sliders, Figma-derived secondary icons and balanced speaker icon spacing.

## Compatibility

The primary target is **iPhone 15 in portrait orientation**. The project includes five portrait and four landscape definitions for other aspect ratios, but those configurations are not independently verified. Earlier builds were installed and visually tested on iPhone 15, as shown above. The published 0.4.6 package has been rebuilt and verified byte-for-byte against the saved build. Its latest visual refinements still need device confirmation.

## Build from source

Python 3 is all you need to package the editable skin files.

```bash
git clone https://github.com/splastiq/xorsound-dark.git
cd xorsound-dark
python3 scripts/build.py
```

This creates `dist/Xorsound-Dark-v0.4.6.fbskin` and prints its SHA-256 checksum. The build validates layout encoding, referenced assets and ZIP integrity.

```text
src/Xorsound-Dark/    Skin definitions and PNG assets
design/figma-icons/   Original SVG references for secondary icons
scripts/build.py      Reproducible .fbskin packager
docs/screenshots/    Actual iPhone screenshots
dist/                Ready-to-install build and source bundle
```

Skin definition files use **UTF-16 LE with BOM**. The PNG files in the skin source are the assets actually packaged into the skin. SVG references are preserved for design work and may differ in color from the final raster assets.

---

<div align="center">

**Xorsound Dark** · Independent fan-made skin, not affiliated with foobar2000.

[Report an issue or suggest an improvement](https://github.com/splastiq/xorsound-dark/issues)

</div>
