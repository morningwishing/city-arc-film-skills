# -*- coding: utf-8 -*-
"""Offline End-to-End 6-Gate Smoke Test for City Arc Film V5 (No GPU / No ComfyUI Required).

Synthesizes 32 valid 1920x1080 convex-arc blank-sky test plates (28 bright daytime + 4 midnight)
and 13 smooth 24fps moving test clips inside a temporary directory, then executes the REAL:
  cmd_init -> cmd_lock -> cmd_render -> cmd_audit (ALL 6 HARD QA GATES) -> cmd_douyin
and asserts `all_pass == True` plus all MP4/cover deliverables exist, then cleans up temp files.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import cv2 as cv
import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine import series_batch_engine as eng  # noqa: E402
from scripts.bootstrap_assets import generate_harmonic_guide_wav  # noqa: E402

W, H = 1920, 1080


def make_synthetic_arc_frame(
    idx: int,
    is_bright: bool,
    phase: float = 0.0,
) -> np.ndarray:
    """Create a crisp 1920x1080 frame with pure blank upper sky (Y=0..48%) & convex parabolic lower landmark."""
    # Compute smooth synthetic gradient & wave at 640x360 then upscale cleanly to 1920x1080 (~9x faster)
    sw, sh = 640, 360
    yy = np.linspace(0.0, 1.0, sh, dtype=np.float32)[:, None]
    xx = np.linspace(-1.0, 1.0, sw, dtype=np.float32)[None, :]

    if is_bright:
        sky_palettes = [
            (np.array([0.92, 0.96, 0.99], dtype=np.float32), np.array([0.82, 0.91, 0.97], dtype=np.float32)),
            (np.array([0.97, 0.94, 0.89], dtype=np.float32), np.array([0.93, 0.88, 0.80], dtype=np.float32)),
            (np.array([0.90, 0.95, 0.94], dtype=np.float32), np.array([0.78, 0.89, 0.88], dtype=np.float32)),
            (np.array([0.96, 0.92, 0.93], dtype=np.float32), np.array([0.88, 0.85, 0.92], dtype=np.float32)),
        ]
        top_c, hor_c = sky_palettes[idx % len(sky_palettes)]
        sky = top_c[None, None, :] * (1.0 - yy[:, :, None] * 0.5) + hor_c[None, None, :] * (yy[:, :, None] * 0.5)
        land_palettes = [
            np.array([0.16, 0.42, 0.34], dtype=np.float32),
            np.array([0.52, 0.24, 0.18], dtype=np.float32),
            np.array([0.14, 0.34, 0.52], dtype=np.float32),
            np.array([0.48, 0.36, 0.16], dtype=np.float32),
            np.array([0.28, 0.38, 0.22], dtype=np.float32),
            np.array([0.36, 0.26, 0.44], dtype=np.float32),
        ]
        base_land = land_palettes[idx % len(land_palettes)]
    else:
        sky = np.full((sh, sw, 3), np.array([0.035, 0.045, 0.085], dtype=np.float32))
        base_land = np.array([0.78, 0.52, 0.18], dtype=np.float32) if (idx % 2 == 0) else np.array([0.72, 0.30, 0.16], dtype=np.float32)

    crest_y = 0.535
    sag = 0.15
    arc_y = crest_y + sag * (xx ** 2)
    mask = (yy >= arc_y).astype(np.float32)

    depth = np.clip((yy - arc_y) / 0.46, 0.0, 1.0)
    wave = 0.18 * np.sin(18.0 * xx + phase * 2.4 + idx) + 0.16 * np.cos(24.0 * depth - phase * 3.0)
    land = np.clip(base_land[None, None, :] * (0.75 + 0.45 * (1.0 - depth[:, :, None])) + wave[:, :, None] * 0.22, 0.02, 0.96)

    ridge = np.exp(-((yy - arc_y) / 0.008) ** 2) * 0.22
    img = sky * (1.0 - mask[:, :, None]) + land * mask[:, :, None]
    img = np.clip(img + ridge[:, :, None] * (0.25 if not is_bright else -0.15), 0.0, 1.0)
    u8_small = np.clip(np.rint(img * 255.0), 0, 255).astype(np.uint8)
    return cv.resize(u8_small, (W, H), interpolation=cv.INTER_LINEAR)


def write_synthetic_video(dst_mp4: Path, idx: int, is_bright: bool, n_frames: int) -> None:
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24",
        "-i", "pipe:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-an",
        str(dst_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(n_frames):
        frame = make_synthetic_arc_frame(idx, is_bright=is_bright, phase=f * 0.18)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    assert proc.wait() == 0, f"FFmpeg failed writing {dst_mp4}"


def run_smoke_test() -> None:
    t0 = time.time()
    spec = eng.load_spec("ep07")

    with tempfile.TemporaryDirectory(prefix="city_arc_smoke_") as td:
        tmp_out = Path(td) / "output"
        tmp_wav = Path(td) / "ref_exact_20s.wav"
        generate_harmonic_guide_wav(tmp_wav)

        eng.cmd_init(spec, output_root=tmp_out, audio_override=tmp_wav)
        p = eng.project_paths(spec, output_root=tmp_out, audio_override=tmp_wav)

        print("[SMOKE] Generating 32 synthetic convex-arc blank-sky plates & 13 smooth 24fps clips...", flush=True)
        for idx, sh in enumerate(spec.SHOTS[:32], start=1):
            sid = sh["id"]
            is_bright = bool(sh.get("dark_text", True))
            plate_rgb = make_synthetic_arc_frame(idx, is_bright=is_bright, phase=0.0)
            cv.imwrite(str(p["plates"] / f"{sid}.png"), cv.cvtColor(plate_rgb, cv.COLOR_RGB2BGR))
            if sh["kind"] == "video":
                nf = 115 if sid == "s32" else 64
                write_synthetic_video(p["videos"] / f"{sid}.mp4", idx, is_bright=is_bright, n_frames=nf)

        eng.build_plates_contact_sheet(spec, output_root=tmp_out)
        eng.cmd_lock(spec, output_root=tmp_out)
        eng.cmd_render(spec, output_root=tmp_out)
        qa = eng.cmd_audit(spec, output_root=tmp_out)
        eng.cmd_douyin(spec, output_root=tmp_out)

        assert qa["all_pass"] is True, f"Smoke test QA failed: {json.dumps(qa, ensure_ascii=False)}"
        assert p["master_mp4"].exists() and p["master_mp4"].stat().st_size > 200_000
        covers = list(p["douyin"].glob("cover_*.jpg"))
        assert len(covers) == 5, f"Expected 5 covers, got {len(covers)}"
        mp4s = list(p["douyin"].glob("*.mp4"))
        assert len(mp4s) == 2, f"Expected 2 Douyin MP4s (16:9 + 9:16), got {len(mp4s)}"

        dt = time.time() - t0
        print(
            f"\nALL 6 HARD QA GATES PASSED (all_pass=True) in {dt:.1f}s! "
            f"min_wcag={qa['gate5_typography_wcag']['min_wcag']}, "
            f"max_p95_edge={qa['gate6_zero_subtitle_overlap']['max_p95_edge']}",
            flush=True,
        )


if __name__ == "__main__":
    run_smoke_test()
