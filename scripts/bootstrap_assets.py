# -*- coding: utf-8 -*-
"""Bootstrap Open-Source SIL-OFL Fonts & Royalty-Free 20.000s 33-Beat Harmonic Guide Audio.

Usage:
  python scripts/bootstrap_assets.py --download-fonts --gen-guide-audio
  python scripts/bootstrap_assets.py --copy-system-fonts --gen-guide-audio
"""
from __future__ import annotations

import argparse
import shutil
import sys
import urllib.request
import wave
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine import zero_cost_media as zcm  # noqa: E402

ASSETS_FONTS_DIR = REPO_ROOT / "assets" / "fonts"
ASSETS_AUDIO_DIR = REPO_ROOT / "assets" / "audio"
DEFAULT_GUIDE_WAV = ASSETS_AUDIO_DIR / "ref_exact_20s.wav"

SHOT_STARTS = [
    0, 30, 80, 104, 127, 149, 170, 190,
    210, 222, 234, 245,
    255, 265, 274, 283,
    292, 298, 310, 316, 322, 328, 334, 340, 346,
    352, 358, 364, 369,
    374, 379,
    383, 472,
]

# Official SIL Open Font License 1.1 (Free & Open-Source) download mirrors
OFL_FONTS = {
    "NotoSerifSC-Regular.otf": "https://raw.githubusercontent.com/notofonts/noto-cjk/main/Serif/OTF/SimplifiedChinese/NotoSerifCJKsc-Regular.otf",
    "NotoSerifSC-Bold.otf": "https://raw.githubusercontent.com/notofonts/noto-cjk/main/Serif/OTF/SimplifiedChinese/NotoSerifCJKsc-Bold.otf",
    "LXGWWenKai-Regular.ttf": "https://raw.githubusercontent.com/lxgw/LxgwWenKai/main/fonts/TTF/LXGWWenKai-Regular.ttf",
    "MaShanZheng-Regular.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/mashanzheng/MaShanZheng-Regular.ttf",
}


def generate_harmonic_guide_wav(out_path: Path = DEFAULT_GUIDE_WAV, sr: int = 48000, duration_s: float = 20.0) -> Path:
    """Synthesize a royalty-free 20.000s 48kHz stereo Oriental pentatonic ambient guide track locked to SHOT_STARTS.

    Includes:
      - Warm stereo pentatonic harmonic pad progression
      - Soft bell/mallet transient accents aligned to exact 24fps SHOT_STARTS cut timestamps
      - Dramatic resolving major chord bloom right at frame 415 (17.292s) for the two-stage outro
      - Smooth cosine fade-out across frames 472..480 (19.667s..20.000s)
    """
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    n_samples = int(round(sr * duration_s))
    t = np.arange(n_samples, dtype=np.float64) / float(sr)

    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    # 4-section chord progression aligned to Act 1 (0-8.75s), Act 2 (8.75-15.96s), Breath (15.96-17.29s), Bloom (17.29-20.0s)
    sections = [
        (0.0, 8.750, [293.66, 440.00, 587.33, 659.25], 0.16),      # Dsus2 calm opening
        (8.750, 15.958, [220.00, 329.63, 440.00, 587.33, 739.99], 0.22),  # Accelerating montage energy
        (15.958, 17.292, [293.66, 440.00, 587.33], 0.11),          # "这 里 是 / THIS IS..." quiet breath
        (17.292, 20.000, [146.83, 220.00, 293.66, 369.99, 440.00, 587.33], 0.42),  # f=415 resolving D-major bloom
    ]

    for t0, t1, freqs, amp in sections:
        i0 = int(round(t0 * sr))
        i1 = min(n_samples, int(round(t1 * sr)))
        seg_t = t[i0:i1] - t0
        seg_len = i1 - i0
        env = np.ones(seg_len, dtype=np.float64)
        atk = min(seg_len // 4, int(0.06 * sr))
        rel = min(seg_len // 4, int(0.18 * sr))
        if atk > 0:
            env[:atk] = 0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, atk)))
        if rel > 0:
            env[-rel:] = 0.5 * (1.0 + np.cos(np.pi * np.linspace(0.0, 1.0, rel)))

        for idx, f0 in enumerate(freqs):
            detune = 1.0 + (idx - len(freqs) * 0.5) * 0.0012
            w_l = np.sin(2.0 * np.pi * f0 * seg_t) + 0.25 * np.sin(2.0 * np.pi * f0 * 2.0 * seg_t)
            w_r = np.sin(2.0 * np.pi * (f0 * detune) * seg_t + 0.35) + 0.25 * np.sin(2.0 * np.pi * f0 * 2.0 * seg_t + 0.2)
            left[i0:i1] += (amp / len(freqs)) * env * w_l
            right[i0:i1] += (amp / len(freqs)) * env * w_r

    # Subtle rhythmic bell/pulse markers at every SHOT_START timestamp (exact 24fps beat grid)
    pentatonic = [587.33, 659.25, 739.99, 880.00, 987.77, 1174.66]
    for idx, sf in enumerate(SHOT_STARTS[:-1]):
        ts = sf / 24.0
        i0 = int(round(ts * sr))
        dur_p = int(0.14 * sr)
        i1 = min(n_samples, i0 + dur_p)
        pt = np.arange(i1 - i0, dtype=np.float64) / float(sr)
        freq = pentatonic[idx % len(pentatonic)]
        decay = np.exp(-pt * 24.0)
        pan = 0.45 + 0.1 * ((idx % 3) - 1)
        sig = 0.12 * decay * (np.sin(2.0 * np.pi * freq * pt) + 0.4 * np.sin(2.0 * np.pi * freq * 2.0 * pt))
        left[i0:i1] += sig * pan
        right[i0:i1] += sig * (1.0 - pan)

    # Global smooth cosine fade-out on final 8 frames (19.667s -> 20.000s)
    f_start = int(round((472.0 / 24.0) * sr))
    fade_n = n_samples - f_start
    if fade_n > 0:
        fade = 0.5 * (1.0 + np.cos(np.pi * np.linspace(0.0, 1.0, fade_n)))
        left[f_start:] *= fade
        right[f_start:] *= fade

    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-6)
    scale = 0.88 / peak
    stereo = np.stack([left * scale, right * scale], axis=1)
    pcm = np.clip(np.rint(stereo * 32767.0), -32768, 32767).astype("<i2")

    with wave.open(str(out_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())

    print(f"[AUDIO] Generated royalty-free {duration_s:.3f}s 48kHz stereo guide track -> {out_path} ({out_path.stat().st_size // 1024} KB)", flush=True)
    return out_path


def download_ofl_fonts(force: bool = False) -> None:
    ASSETS_FONTS_DIR.mkdir(parents=True, exist_ok=True)
    for fname, url in OFL_FONTS.items():
        dst = ASSETS_FONTS_DIR / fname
        if dst.exists() and dst.stat().st_size > 100_000 and not force:
            print(f"[FONT] Cached: {dst.name}", flush=True)
            continue
        print(f"[FONT] Downloading SIL-OFL {fname} from {url}...", flush=True)
        urllib.request.urlretrieve(url, str(dst))
        print(f"[FONT] Saved {dst.name} ({dst.stat().st_size // 1024} KB)", flush=True)


def copy_system_fonts() -> None:
    """Fast offline alternative: locate installed CJK fonts on this OS and stage them in assets/fonts/."""
    ASSETS_FONTS_DIR.mkdir(parents=True, exist_ok=True)
    resolved = zcm.resolve_font_paths(REPO_ROOT / "assets")
    copied = set()
    for role, src in resolved.items():
        dst = ASSETS_FONTS_DIR / src.name
        if src.resolve() != dst.resolve() and not dst.exists():
            shutil.copy2(src, dst)
            copied.add(dst.name)
        print(f"[FONT] {role:8s} -> {src.name}", flush=True)
    if copied:
        print(f"[FONT] Staged {len(copied)} system font(s) into {ASSETS_FONTS_DIR}", flush=True)


def main():
    ap = argparse.ArgumentParser(description="Bootstrap open-source fonts & royalty-free 20.000s 33-beat guide audio")
    ap.add_argument("--download-fonts", action="store_true", help="Download SIL-OFL Noto Serif SC, LXGW WenKai, MaShanZheng")
    ap.add_argument("--copy-system-fonts", action="store_true", help="Stage already-installed local system CJK fonts into assets/fonts/")
    ap.add_argument("--gen-guide-audio", action="store_true", help="Synthesize royalty-free 20.000s 48kHz stereo guide WAV")
    ap.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = ap.parse_args()

    if not (args.download_fonts or args.copy_system_fonts or args.gen_guide_audio):
        ap.print_help()
        return

    if args.download_fonts:
        download_ofl_fonts(force=args.force)
    if args.copy_system_fonts:
        copy_system_fonts()
    if args.gen_guide_audio:
        generate_harmonic_guide_wav(DEFAULT_GUIDE_WAV)


if __name__ == "__main__":
    main()
