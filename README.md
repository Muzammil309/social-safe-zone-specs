# 2026 Social Media Safe-Zone Specs (Open Dataset & SVG Templates)

Machine-readable JSON specifications and transparent SVG safe-zone guides for **TikTok**, **TikTok Ads / Shop Anchor**, **Instagram Reels (2026 3:4 profile grid crop)**, **Instagram Stories**, **YouTube Shorts**, **Meta Ads**, **LinkedIn Video**, **Snapchat**, **Spotify Canvas**, and **YouTube 16:9 Thumbnails & Banners**.

Maintained by **[SafeZoneOverlay](https://safezoneoverlay.com/)** — a free, 100% client-side safe-zone monitor, `.SRT` subtitle collision checker, NLE template exporter, and image/carousel splitter with zero server uploads.

## Try a six-second caption exercise

Can a second line cover text that was clear on the first line? Test the same two captions against a vertical guide in Premiere Pro, Final Cut Pro or a browser.

**[Download the vertical guide kit](https://github.com/Muzammil309/social-safe-zone-specs/releases/download/editor-kit-v1/vertical-guide-kit.zip)** · [Read the lesson](editor-kit/README.md) · [Inspect all 16 coordinate sets](editor-kit/guide-coordinates.csv)

The kit includes four transparent PNGs, a subtitle file and reproducible guide coordinates. The margins are our planning estimates. Check the actual app preview for your placement, caption length and device.

## Interactive Tools (Zero Uploads, Browser-Local)

- **[Universal 9:16 Safe-Zone Monitor & NLE Exporter](https://safezoneoverlay.com/)** — Drop local MP4/MOV/PNG files + `.SRT` captions, preview all 11 platforms, and export 4K PNGs, layered SVGs, and Video QA Contact Sheets.
- **[2026 Social Media Safe-Zone Sizes Cheat Sheet](https://safezoneoverlay.com/social-media-safe-zone-sizes/)** — Complete pixel dimensions & strict vs. organic margin breakdown.
- **[DaVinci Resolve `.drfx` / `.setting` Macro Generator](https://safezoneoverlay.com/davinci-resolve-safe-zone-macro/)** — Free double-click Fusion macro for Resolve Free & Studio (1080p & 4K).
- **[YouTube Thumbnail & Banner Safe-Zone Previewers](https://safezoneoverlay.com/youtube-thumbnail-safe-zone/)** — 150px squint test, 2MB cap validation, and `2560x1440` TV/Desktop/Tablet/Mobile auto-pad fixer.
- **[Instagram Carousel Splitter](https://safezoneoverlay.com/instagram-carousel-splitter/) & [Image Splitter](https://safezoneoverlay.com/image-splitter/)** — Slice seamless 2–10 slide panoramas (4:5, 2026 3:4, 1:1, 9:16) or `R x C` grids locally with forward-order `.ZIP` export.

---

## 2026 Vertical 9:16 Margin Matrix (`1080 × 1920 px` — ×2 for 4K)

| Platform | Organic Safe Margins (`T / B / L / R`) | Strict Ads Margins (`T / B / L / R`) | Strict Safe Box |
|---|---:|---:|---:|
| **TikTok** | `150 / 420 / 40 / 140` | `240 / 660 / 120 / 180` | `780 × 1020 px` |
| **TikTok Ads + Shop Anchor** | `150 / 620 / 40 / 140` | `240 / 780 / 120 / 180` | `780 × 900 px` |
| **Instagram Reels** | `220 / 440 / 40 / 140` | `250 / 620 / 108 / 180` | `792 × 1050 px` |
| **Instagram Stories** | `250 / 250 / 40 / 40` | `270 / 380 / 65 / 65` | `950 × 1270 px` |
| **YouTube Shorts** | `140 / 380 / 40 / 140` | `220 / 560 / 90 / 180` | `810 × 1140 px` |
| **Facebook Reels** | `220 / 480 / 40 / 140` | `270 / 672 / 108 / 180` | `792 × 978 px` |
| **Universal 3-in-1** | `220 / 440 / 40 / 140` | `250 / 660 / 120 / 180` | `780 × 1010 px` |
| **Meta Ads (IG + FB)** | `269 / 384 / 65 / 65` | `269 / 672 / 65 / 180` | `835 × 979 px` |
| **LinkedIn Vertical Video** | `160 / 440 / 48 / 140` | `200 / 580 / 65 / 165` | `850 × 1140 px` |
| **Snapchat Spotlight & Ads** | `180 / 340 / 48 / 135` | `220 / 480 / 65 / 165` | `850 × 1220 px` |
| **Spotify Canvas** | `170 / 520 / 60 / 60` | `210 / 620 / 110 / 110` | `860 × 1090 px` |

- **Instagram 2026 3:4 Profile Grid Crop:** `1080 × 1440 px` centered at `y = 240..1680`.
- **Tall 20:9 Phone Side Crop:** `108 px` trimmed per side on `1080 × 1920`.

## Files Included

- `specs/2026-safe-zones.json` — Clean JSON dataset for automation scripts, FFmpeg drawbox filters, Figma plugins, or Canvas renderers.
- `templates/universal-3in1-strict-1080x1920.svg` — Ready-to-import layered SVG guide with `#danger-zones`, `#ig-3x4-profile-crop`, and `#safe-boundary` groups.

## License

MIT — free for personal, commercial, and agency workflows.
