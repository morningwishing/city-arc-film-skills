# -*- coding: utf-8 -*-
"""1-Command Standardized End-to-End Pipeline Runner for City Arc Film V5.

Examples:
  # Run full zero-cost ComfyUI pipeline for built-in EP07 Xi'an:
  python scripts/run_city_pipeline.py --ep ep07 --mode full

  # Run custom city spec after generating Tier-1 plates via subscription tools:
  python scripts/run_city_pipeline.py --spec examples/specs/ep08_suzhou.py --mode from-plates --map-json plates.json

  # Re-lock, re-render, re-audit & re-package Douyin outputs (CPU only, ~40s):
  python scripts/run_city_pipeline.py --ep ep07 --mode render-only
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine import series_batch_engine as eng  # noqa: E402
from templates.city_config_template import validate_v5_spec  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description="1-Command City Arc Film V5 Standardized Pipeline Runner")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--ep", choices=list(eng.EPISODE_MODULES.keys()), help="Built-in example episode (ep07..ep18)")
    group.add_argument("--spec", help="Path to a custom V5 city spec Python file")
    ap.add_argument(
        "--mode",
        choices=["check", "init", "plates-only", "from-plates", "render-only", "full"],
        default="full",
        help="Execution stage preset (default: full)",
    )
    ap.add_argument("--map-json", help="Plate mapping JSON for --mode from-plates")
    ap.add_argument("--output-dir", help="Override root output directory (default: ./output)")
    ap.add_argument("--audio", help="Override 20.000s master WAV path")
    ap.add_argument("--comfy-url", help="Override ComfyUI server URL")
    ap.add_argument("--force", action="store_true", help="Force regenerate cached plates/videos")
    ap.add_argument("--seed-offset", type=int, default=0)
    args = ap.parse_args()

    spec = eng.load_spec(args.ep) if args.ep else eng.load_spec_from_file(args.spec)

    print(f"=== [Stage 1/8] V5 Spec Validation: {spec.META['ep_id']} {spec.META['city_display']} ===", flush=True)
    summary = validate_v5_spec(spec.META, spec.SHOTS)
    print(f"OK: {summary['bright_daytime_shots']} bright | {summary['bilingual_curved_captions']}", flush=True)
    if args.mode == "check":
        return

    print("=== [Stage 2/8] Workspace & Assets Init ===", flush=True)
    eng.cmd_init(spec, output_root=args.output_dir, audio_override=args.audio)
    if args.mode == "init":
        return

    if args.mode in ("plates-only", "full"):
        print("=== [Stage 3/8] Generating 32 Blank-Sky Plates (Local ComfyUI Qwen-Image 2.1) ===", flush=True)
        eng.cmd_gen_plates_comfy(spec, [], force=args.force, seed_offset=args.seed_offset, output_root=args.output_dir, comfy_url=args.comfy_url)
        if args.mode == "plates-only":
            return
    elif args.mode == "from-plates":
        print("=== [Stage 3/8] Conforming Tier-1 Plates to 1920x1080 ===", flush=True)
        eng.cmd_conform_plates(spec, args.map_json, output_root=args.output_dir)

    if args.mode in ("from-plates", "full"):
        print("=== [Stage 4/8] Generating 13 Dynamic Video Clips (Local ComfyUI Wan 2.2 14B) ===", flush=True)
        eng.cmd_gen_videos(spec, [], force=args.force, seed_offset=args.seed_offset, output_root=args.output_dir, comfy_url=args.comfy_url)

    print("=== [Stage 5/8] CIE-Lab Parabolic Arc Lock (Y = 50.50%) ===", flush=True)
    eng.cmd_lock(spec, output_root=args.output_dir)

    print("=== [Stage 6/8] V5 480f Master Render (44pt/17.5pt Curved Subtitles + 2-Stage Outro) ===", flush=True)
    eng.cmd_render(spec, output_root=args.output_dir)

    print("=== [Stage 7/8] 6-Gate Hard QA Audit ===", flush=True)
    qa = eng.cmd_audit(spec, output_root=args.output_dir)

    print("=== [Stage 8/8] Douyin Dual-Ratio + Unified Bright Poetic Covers + Copy Guide ===", flush=True)
    eng.cmd_douyin(spec, output_root=args.output_dir)
    print(f"=== PIPELINE COMPLETE: {spec.META['ep_id']} {spec.META['city_display']} | all_pass={qa['all_pass']} ===", flush=True)


if __name__ == "__main__":
    main()
