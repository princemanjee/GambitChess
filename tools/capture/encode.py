#!/usr/bin/env python3
"""Turn raw captures (PNG shots and PNG frame folders) into web media plus a manifest.

  encode.py --raw <dir of <scene>/...> --catalog catalog.json --out site/media --game-version 0.1.0 [--partial]

Shots become WebP (full and thumbnail); clips (a folder of f0000.png ...) become H.264 MP4 with a WebP poster.
--partial keeps media of scenes that are not in --raw; otherwise the output folders are rebuilt from scratch.
"""
import argparse, json, shutil, struct, subprocess, sys
from pathlib import Path

SHOT_W, THUMB_W, CLIP_W, FPS = 1600, 480, 1280, 60


def png_size(p):
    with open(p, "rb") as f:
        h = f.read(24)
    return struct.unpack(">II", h[16:24])


def delogo(w, h):
    """ffmpeg filter that paints out the game's debug fps counter (bottom-right of its 1280x720 layout).
    The game has no switch to hide it, so promo media is cleaned here."""
    s = w / 1280
    x, y, bw, bh = round(1128 * s), round(640 * s), round(146 * s), round(26 * s)
    return f"delogo=x={x}:y={y}:w={bw}:h={bh}"


def clean_png(src, tmp):
    w, h = png_size(src)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", delogo(w, h), str(tmp)], check=True)
    return tmp


def webp(src, dst, width, q):
    w, h = png_size(src)
    src = clean_png(src, dst.parent / ".clean.png")
    width = min(width, w)
    height = round(h * width / w)
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["cwebp", "-quiet", "-q", str(q), "-m", "6", "-resize", str(width), str(height), str(src), "-o", str(dst)], check=True)
    src.unlink()
    return width, height


def meta_for(catalog, name, scene):
    if name not in catalog:
        sys.exit(f"no catalog entry for '{name}' (scene {scene}); add it to catalog.json")
    return catalog[name]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--catalog", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--game-version", default="unknown")
    ap.add_argument("--partial", action="store_true")
    a = ap.parse_args()
    raw, out = Path(a.raw), Path(a.out)
    catalog = json.load(open(a.catalog))
    scenes = sorted(d.name for d in raw.iterdir() if d.is_dir())
    old = []
    mf = out / "manifest.json"
    if a.partial and mf.exists():
        old = [i for i in json.load(open(mf))["items"] if i["scene"] not in scenes]
        # a re-captured scene replaces its media: drop the old files of those scenes
        for i in json.load(open(mf))["items"]:
            if i["scene"] in scenes:
                for k in ("file", "thumb"):
                    (out / i[k]).unlink(missing_ok=True)
    for sub in ("shots", "thumbs", "clips"):
        if not a.partial:
            shutil.rmtree(out / sub, ignore_errors=True)
        (out / sub).mkdir(parents=True, exist_ok=True)
    items = []
    for scene in scenes:
        sd = raw / scene
        for png in sorted(sd.glob("*.png")):
            name = png.stem
            meta = meta_for(catalog, name, scene)
            f, t = out / "shots" / f"{name}.webp", out / "thumbs" / f"{name}.webp"
            w, h = webp(png, f, SHOT_W, 82)
            webp(png, t, THUMB_W, 75)
            items.append({"id": name, "kind": "shot", "scene": scene, **meta, "file": f"shots/{name}.webp",
                          "thumb": f"thumbs/{name}.webp", "width": w, "height": h, "bytes": f.stat().st_size})
        for cd in sorted(p for p in sd.iterdir() if p.is_dir()):
            name = cd.name
            meta = meta_for(catalog, name, scene)
            frames = sorted(cd.glob("f*.png"))
            if len(frames) < 2:
                continue
            f = out / "clips" / f"{name}.mp4"
            w, h = png_size(frames[0])
            cw = min(CLIP_W, w)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(cd / "f%04d.png"),
                            "-vf", f"{delogo(w, h)},scale={cw}:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "27",
                            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", str(f)], check=True)
            webp(frames[len(frames) // 2], out / "thumbs" / f"{name}.webp", THUMB_W, 75)
            items.append({"id": name, "kind": "clip", "scene": scene, **meta, "file": f"clips/{name}.mp4",
                          "thumb": f"thumbs/{name}.webp", "width": cw, "height": round(h * cw / w),
                          "bytes": f.stat().st_size, "duration": round(len(frames) / FPS, 2), "fps": FPS})
    items = sorted(old + items, key=lambda i: (i["category"], i["id"]))
    json.dump({"game": "Gambit Fighters", "game_version": a.game_version, "count": len(items), "items": items},
              open(mf, "w"), indent=1)
    print(f"{len(items)} items, {sum(i['bytes'] for i in items) / 1e6:.1f} MB -> {out}")


if __name__ == "__main__":
    main()
