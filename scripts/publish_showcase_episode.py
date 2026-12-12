# -*- coding: utf-8 -*-
"""Incremental Showcase Publisher for City Arc Film (Add New Episodes After Douyin Premiere).

Converts a finalized episode's 16:9 Douyin master into a web-streaming 1080p MP4 (`docs/videos/`),
renders a 960x540 play-badge poster card (`docs/assets/`), and optionally uploads the lossless
16:9 + 9:16 master MP4s to a GitHub Release (`gh release upload`).

Example:
  python scripts/publish_showcase_episode.py ^
    --ep-id EP05 --slug zibo_qingzhou ^
    --src-dir "path/to/zibo-opus55/douyin_publish" ^
    --upload-release v1.0.0
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent


def find_single(directory: Path, pattern: str) -> Path:
    hits = sorted(directory.glob(pattern))
    if not hits:
        raise FileNotFoundError(f"No file matching '{pattern}' in {directory}")
    return hits[0]


def transcode_web_1080p(src_mp4: Path, dst_mp4: Path) -> None:
    dst_mp4.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(src_mp4),
        "-c:v", "libx264", "-crf", "22", "-preset", "slow",
        "-maxrate", "3400k", "-bufsize", "6800k",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart",
        str(dst_mp4),
    ], check=True)


def render_play_card(cover_16x9: Path, dst_jpg: Path) -> None:
    dst_jpg.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(cover_16x9).convert("RGBA").resize((960, 540), Image.Resampling.LANCZOS)
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(overlay)
    bx0, by0, bx1, by1 = 696, 466, 932, 518
    dr.rounded_rectangle([bx0, by0, bx1, by1], radius=26, fill=(14, 20, 28, 208), outline=(232, 186, 98, 220), width=2)
    cx, cy, r = bx0 + 28, (by0 + by1) // 2, 16
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 164, 62, 245))
    dr.polygon([(cx - 4, cy - 8), (cx - 4, cy + 8), (cx + 9, cy)], fill=(18, 22, 30, 255))
    try:
        font = ImageFont.truetype("segoeui.ttf", 22)
    except Exception:
        font = ImageFont.load_default()
    dr.text((bx0 + 54, by0 + 12), "PLAY 1080p · 20s", font=font, fill=(250, 246, 236, 252))
    Image.alpha_composite(im, overlay).convert("RGB").save(dst_jpg, format="JPEG", quality=88, optimize=True)


def main():
    ap = argparse.ArgumentParser(description="Publish a newly released episode to GitHub Pages showcase & GitHub Release")
    ap.add_argument("--ep-id", required=True, help="Episode ID, e.g. EP05")
    ap.add_argument("--slug", required=True, help="ASCII slug, e.g. zibo_qingzhou")
    ap.add_argument("--src-dir", required=True, help="Path to episode douyin_publish directory")
    ap.add_argument("--upload-release", help="Optional GitHub Release tag (e.g. v1.0.0) to attach lossless 16:9 & 9:16 MP4s")
    ap.add_argument("--repo", default="morningwishing/city-arc-film-skills", help="Target owner/repo for gh release upload")
    args = ap.parse_args()

    ep_low = args.ep_id.lower()
    ep_up = args.ep_id.upper()
    slug_title = "_".join(w.capitalize() for w in args.slug.split("_"))
    src_dir = Path(args.src_dir).expanduser().resolve()

    mp4_16x9 = find_single(src_dir, "01_*16x9*.mp4")
    mp4_9x16 = find_single(src_dir, "02_*9x16*.mp4")
    cover_16x9 = find_single(src_dir, "cover_01_*.jpg")

    web_mp4 = REPO_ROOT / "docs" / "videos" / f"{ep_low}_{args.slug}_1080p.mp4"
    card_jpg = REPO_ROOT / "docs" / "assets" / f"video_card_{ep_low}.jpg"

    print(f"[1/3] Transcoding web-streaming 1080p MP4 -> {web_mp4}", flush=True)
    transcode_web_1080p(mp4_16x9, web_mp4)
    print(f"      Done: {web_mp4.stat().st_size / (1024 * 1024):.2f} MB", flush=True)

    print(f"[2/3] Rendering clickable poster card -> {card_jpg}", flush=True)
    render_play_card(cover_16x9, card_jpg)
    print(f"      Done: {card_jpg.stat().st_size / 1024:.1f} KB", flush=True)

    if args.upload_release:
        print(f"[3/3] Uploading lossless 16:9 & 9:16 masters to GitHub Release {args.upload_release}...", flush=True)
        with tempfile.TemporaryDirectory() as td:
            f16 = Path(td) / f"{ep_up}_{slug_title}_20s33shots_16x9_Master.mp4"
            f9 = Path(td) / f"{ep_up}_{slug_title}_20s33shots_9x16_Vertical.mp4"
            shutil.copy2(mp4_16x9, f16)
            shutil.copy2(mp4_9x16, f9)
            subprocess.run([
                "gh", "release", "upload", args.upload_release, str(f16), str(f9),
                "--repo", args.repo, "--clobber",
            ], check=True)
        print("      Release assets uploaded successfully!", flush=True)
    else:
        print("[3/3] Skipped GitHub Release upload (pass --upload-release v1.0.0 to attach).", flush=True)


if __name__ == "__main__":
    main()
