"""Verify coordinate sheet against the source presets without third-party modules."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent
specs = json.loads((root.parent / "specs/2026-safe-zones.json").read_text(encoding="utf8"))["verticalPlatforms"]
names = {"universal": "universal-3in1", "reels": "instagram-reels", "shorts": "youtube-shorts", "tiktok": "tiktok"}
seen = set()
with (root / "guide-coordinates.csv").open(newline="", encoding="utf8") as data:
    rows = csv.reader(data)
    next(rows)
    for name, mode, width, height, *coords in rows:
        w, h = int(width), int(height)
        assert (w, h) in [(1080, 1920), (2160, 3840)]
        assert mode in ("strict", "organic")
        box = specs[names[name]][mode]
        if name == "universal":
            for edge in ("left", "right", "top", "bottom"):
                assert box[edge] == max(specs[key][mode][edge] for label, key in names.items() if label != name)
        scale = w // 1080
        expected = [scale * box["left"], w - scale * box["right"], scale * box["top"], h - scale * box["bottom"]]
        assert list(map(int, coords)) == expected, (name, mode, width)
        assert (name, mode, w) not in seen
        seen.add((name, mode, w))
assert len(seen) == 16
print("All 16 coordinate sets match the JSON presets and both universal intersections.")
