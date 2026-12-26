# Codex guidance – Xorsound Dark

Maintain a real, installable foobar2000 Mobile `.fbskin`, **not** a static design mockup.

- Source of truth is `src/Xorsound-Dark/`. The build contains a single versioned top-level directory (e.g. `Xorsound-Dark-046/` for version 0.4.6).
- Preserve UTF-16 LE with BOM for every `.txt` layout and `skindef.txt`; do not silently convert to UTF-8.
- Build with `python3 scripts/build.py`, test ZIP integrity and inspect its internal paths.
- Target iPhone 15 portrait, maintain additional layouts, and do not assert compatibility without actual app testing.
- Palette: `#101114` background; muted blue `#76B2D3`; light primary text and subdued grey.
- Preserve filename fallback and existing folder browsing; skin cannot be assumed to modify the app's browser behavior.
- Show bitrate for lossy codecs, bit depth when available for lossless audio, and sample rate.
- Preserve the calibrated layered seek and volume bars, equal speaker spacing and Figma-derived secondary icons unless explicitly requested.
- Check foobar2000 Mobile skin syntax before introducing new widget types or layout properties.
- Keep screenshots labeled with the version captured, and update download links when publishing builds.

## Xorsound Debug

- Debug is a separate native diagnostic skin. Keep its artifacts and version separate from Xorsound Dark.
- The editable Debug source and its standalone packager are in the versioned `dist/Xorsound-Debug-*.zip` bundle. See `debug/README.md` for the tested controls and data probes; preserve the calibrated `portrait-short` geometry.
- Never treat empty probe values as proof that an API field is unsupported, and redact private paths or server addresses from public diagnostics.
