# One line fits. What happens with two?

[Download the practice ZIP](https://github.com/Muzammil309/social-safe-zone-specs/releases/download/editor-kit-v1/vertical-guide-kit.zip) or use the individual files in this directory. No account or footage required.

## Exercise

1. Start with a 1080 × 1920 project and the strict universal guide. Place the caption center at 63% of frame height, measured from the top.
2. Read [practice.srt](practice.srt). The first three seconds contain a two-line cue. The next three contain one line. Predict which cue will cross the lower boundary.
3. Move the caption center to 60% and compare. Switch to the organic guide without changing the caption position.

### Premiere Pro

In the Program Monitor, enter vertical guides at 120 and 900 pixels from the left. Add horizontal guides at 250 and 1260 from the top. Use [the coordinate sheet](guide-coordinates.csv) for other sizes. The CSV is for reference. Save your lines as a guide template inside Premiere.

[Try the Premiere exercise](https://safezoneoverlay.com/premiere-pro-safe-zone-overlay/#guide-test) · [Adobe guide controls](https://helpx.adobe.com/premiere/desktop/get-started/source-and-program-monitor-adjustments/add-or-remove-guides.html)

### Final Cut Pro for Mac

Use the viewer’s View menu to add a custom overlay. Select the orange strict PNG matching your project. Pause on the first caption, then compare the mint organic PNG on the same frame. If you also placed an image on the timeline, disable that clip before sharing.

[Try the Final Cut exercise](https://safezoneoverlay.com/final-cut-pro-safe-zone-overlay/#guide-test) · [Apple viewer controls](https://support.apple.com/guide/final-cut-pro/verded6d49d7/mac)

### Browser

Open the [subtitle checker](https://safezoneoverlay.com/subtitle-safe-zone-checker/?preset=universal&spec=strict), load the SRT file, and use the Y slider. All subtitle processing stays local.

## Answer key

At 63%, the center rounds to 1210 px. We model each line as 54 px tall and allow 22 px of padding above and below. The lower boundary is at 1260 px.

| Center | Lines | Lower edge | Result |
|---|---:|---:|---|
| 63% | 1 | 1259 px | 1 px clear |
| 63% | 2 | 1286 px | 26 px overlap |
| 60% | 2 | 1228 px | 32 px clear |

These are calculated examples. Font metrics, wrapping, stickers and device crops can change the outcome. [Compare the platform estimates](https://safezoneoverlay.com/social-media-safe-zone-sizes/#caption-limits).

## Reproduce or cite

Run `python editor-kit/check.py` from the repository root with Python 3.9 or later. It checks each coordinate against the JSON presets and reconstructs the universal intersection.

Suggested citation — SafeZoneOverlay, *Vertical guide kit*, version 1, December 25, 2026. [Versioned files](https://github.com/Muzammil309/social-safe-zone-specs/tree/editor-kit-v1/editor-kit).

You may share these examples with your class or team under the [repository license](../LICENSE). To report a mismatch, include the placement, frame size, device and guide settings. Omit private footage and personal information.
