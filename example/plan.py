"""Find compact plant rows that fit Blender row.py at original scale."""
import argparse
import json
from itertools import combinations
from math import ceil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def plans(models, count, gap):
    for group in combinations(models, count):
        parts = [m["compact"] for m in group]
        # row.py shifts X only. Depth includes asymmetric foliage around Y=0.
        width = sum(round(p["maxMm"][0]*1000) - round(p["minMm"][0]*1000)
                    for p in parts) + gap*1000*(count-1)
        depth = max(round(p["maxMm"][1]*1000) for p in parts) - min(
            round(p["minMm"][1]*1000) for p in parts)
        yield dict(plants=[m["slug"] for m in group],
                   width_mm=ceil(width/1000), depth_mm=ceil(depth/1000),
                   gap_mm=gap, triangles=sum(p["triangles"] for p in parts),
                   bytes=sum(p["bytes"] for p in parts),
                   pages=[m["page"] for m in group])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, choices=range(1, 6), default=3)
    parser.add_argument("--gap-mm", type=int, default=100)
    parser.add_argument("--width-mm", type=int, default=1800)
    parser.add_argument("--depth-mm", type=int, default=600)
    parser.add_argument("--triangles", type=int, default=200000)
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()
    if not 0 <= args.gap_mm <= 100000 or min(
            args.width_mm, args.depth_mm, args.triangles, args.limit) <= 0:
        parser.error("Use positive limits and a gap of 0 to 100000 mm")
    models = json.loads((ROOT / "garden.json").read_text(encoding="utf-8"))["models"]
    matches = [p for p in plans(models, args.count, args.gap_mm)
               if p["width_mm"] <= args.width_mm and p["depth_mm"] <= args.depth_mm
               and p["triangles"] <= args.triangles]
    matches.sort(key=lambda p: (p["triangles"], p["bytes"]))
    print(json.dumps({"matches": len(matches), "rows": matches[:args.limit]}, indent=2))


if __name__ == "__main__":
    main()
