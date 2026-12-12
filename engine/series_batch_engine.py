# -*- coding: utf-8 -*-
"""Portable Zero-Cost V5 Batch Production Engine for City Arc Film (20s / 33 Shots).

Full end-to-end zero-marginal-cost production per city episode:
  --init             Scaffold directory tree, resolve open-source fonts + 20.000s master audio + preview HTML
  --conform-plates   Conform 32 generated raw images via --map-json -> 1920x1080 PNG + 4x8 contact sheet
  --gen-plates-comfy Tier-2 local ComfyUI Qwen-Image 2.1 T2I generator (1344x768 -> 1920x1080)
  --gen-videos       Local ComfyUI Wan 2.2 14B Q8_0 (4-step lightx2v) I2V for 13 living clips + 24fps 1080p
  --lock             zahT3/china 97-col CIE-Lab parabolic arc detector & framing solver -> lock_v4.json + study sheet
  --render           480f @ 24fps exact renderer + grade_zaht3 + V5 44pt/17.5pt curved bilingual captions + 2-stage outro
  --audit            6-Gate Hard QA Audit (exits non-zero if all_pass != True)
  --douyin           16:9 + 9:16 cinema-frame vertical + 4 bright poetic covers + copy guide + 6-gate QA report
"""
from __future__ import annotations

import argparse
import importlib
import importlib.util
import json
import math
import os
import shutil
import subprocess
import sys
from functools import lru_cache
from pathlib import Path
from types import ModuleType

import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine import zero_cost_media as zcm  # noqa: E402

W, H = 1920, 1080
LINE = 0.505
CX, CY = 960.0, LINE * H  # 545.4px
FPS = 24
START, END = 0, 480
AW, AH = 960, 540
U = np.linspace(-0.97, 0.97, 97)
COLS = np.rint((U + 1.0) / 2.0 * (AW - 1)).astype(int)

WAN_W, WAN_H, WAN_FPS = 960, 544, 16
WAN_NEG = (
    "低分辨率，模糊，畸变，画面闪烁，剧烈抖动，文字，汉字，字母，水印，招牌字，"
    "多余建筑，奇怪黑团，天空异物，构图剧烈漂移，过度锐化，镜头突变"
)
QWEN_NEG = (
    "文字，汉字，字母，数字，印章，落款，水印，招牌字，标牌，logo，抽象图案，"
    "模糊，畸变，低分辨率，杂乱天空，过曝，过度锐化，拼接感"
)

EPISODE_MODULES = {
    "ep07": "examples.specs.ep07_xian",
    "ep08": "examples.specs.ep08_suzhou",
    "ep09": "examples.specs.ep09_beijing",
    "ep10": "examples.specs.ep10_chongqing",
    "ep11": "examples.specs.ep11_hangzhou",
    "ep12": "examples.specs.ep12_shanghai",
    "ep13": "examples.specs.ep13_nanjing",
    "ep14": "examples.specs.ep14_chengdu",
    "ep15": "examples.specs.ep15_wuhan",
    "ep16": "examples.specs.ep16_luoyang",
    "ep17": "examples.specs.ep17_quanzhou",
    "ep18": "examples.specs.ep18_dunhuang",
}

SHOT_STARTS = [
    0, 30, 80, 104, 127, 149, 170, 190,
    210, 222, 234, 245,
    255, 265, 274, 283,
    292, 298, 310, 316, 322, 328, 334, 340, 346,
    352, 358, 364, 369,
    374, 379,
    383, 472,
]


def comfy_free_vram(comfy_url: str | None = None):
    zcm.comfy_free_vram(comfy_url=comfy_url)


def load_spec(ep_key: str) -> ModuleType:
    mod_name = EPISODE_MODULES[ep_key.lower()]
    return importlib.import_module(mod_name)


def load_spec_from_file(spec_path: str | Path) -> ModuleType:
    p = Path(spec_path).resolve()
    if not p.exists():
        raise FileNotFoundError(f"Spec file not found: {p}")
    mod_name = f"custom_city_spec_{p.stem}"
    spec_obj = importlib.util.spec_from_file_location(mod_name, str(p))
    if spec_obj is None or spec_obj.loader is None:
        raise RuntimeError(f"Unable to load Python module from: {p}")
    mod = importlib.util.module_from_spec(spec_obj)
    spec_obj.loader.exec_module(mod)
    return mod


def build_schedule(spec) -> list[dict]:
    shots = spec.SHOTS
    assert len(shots) == 33, f"{spec.META['ep_id']}: expected 33 shots, got {len(shots)}"
    rows = []
    for i, s in enumerate(shots):
        start_f = SHOT_STARTS[i]
        end_f = SHOT_STARTS[i + 1] if i + 1 < 33 else END
        rows.append(dict(
            s,
            shot=i + 1,
            start=start_f,
            end=end_f,
            frames=end_f - start_f,
            in_seconds=round(start_f / FPS, 3),
            out_seconds=round(end_f / FPS, 3),
        ))
    assert rows[0]["start"] == 0 and rows[-1]["end"] == END
    assert sum(r["frames"] for r in rows) == END
    return rows


def project_paths(
    spec,
    output_root: str | Path | None = None,
    audio_override: str | Path | None = None,
) -> dict[str, Path]:
    env_out = os.environ.get("CITY_ARC_OUTPUT_DIR", "").strip()
    if output_root:
        proj = Path(output_root).expanduser().resolve() / spec.META["slug"]
    elif env_out:
        proj = Path(env_out).expanduser().resolve() / spec.META["slug"]
    else:
        raw_pd = spec.META.get("project_dir", f"output/{spec.META['slug']}")
        pd_p = Path(raw_pd)
        proj = pd_p if pd_p.is_absolute() else (REPO_ROOT / pd_p)

    v4 = proj / "work" / "v4_lock"
    audio_dst = proj / "assets" / "audio" / "ref_exact_20s.wav"
    if audio_override:
        audio_src = Path(audio_override).expanduser().resolve()
    else:
        audio_src = REPO_ROOT / "assets" / "audio" / "ref_exact_20s.wav"

    return {
        "proj": proj,
        "audio_dir": proj / "assets" / "audio",
        "fonts_dir": proj / "assets" / "fonts",
        "audio_src": audio_src,
        "audio_wav": audio_dst,
        "v4": v4,
        "plates": v4 / "plates",
        "videos": v4 / "videos",
        "videos_raw": v4 / "videos_raw",
        "renders": proj / "renders",
        "master_mp4": proj / "renders" / f"{spec.META['file_prefix']}_20s_33shots.mp4",
        "douyin": proj / "douyin_publish",
    }


def resolve_project_fonts(p: dict[str, Path]) -> dict[str, Path]:
    """Resolve regular/bold/kai/light/brush fonts from project assets first, then repo/system fonts."""
    proj_fonts_dir = p["fonts_dir"]
    global_fonts = zcm.resolve_font_paths(REPO_ROOT / "assets")
    out = dict(global_fonts)
    for role in ("regular", "bold"):
        cand = proj_fonts_dir / global_fonts[role].name
        if cand.exists():
            out[role] = cand
    return out


def ensure_default_audio(audio_src: Path) -> Path:
    """Ensure a valid 20.000s 48kHz stereo reference WAV exists (auto-generates royalty-free guide track if absent)."""
    if audio_src.exists() and audio_src.stat().st_size > 100_000:
        return audio_src
    from scripts.bootstrap_assets import generate_harmonic_guide_wav
    generate_harmonic_guide_wav(audio_src)
    return audio_src


def cmd_init(spec, output_root: str | Path | None = None, audio_override: str | Path | None = None):
    p = project_paths(spec, output_root=output_root, audio_override=audio_override)
    for k in ("audio_dir", "fonts_dir", "plates", "videos", "videos_raw", "renders", "douyin"):
        p[k].mkdir(parents=True, exist_ok=True)

    fonts = zcm.resolve_font_paths(REPO_ROOT / "assets")
    for role in ("regular", "bold"):
        src_f = fonts[role]
        dst_f = p["fonts_dir"] / src_f.name
        if not dst_f.exists():
            shutil.copy2(src_f, dst_f)

    audio_src = ensure_default_audio(p["audio_src"])
    if not p["audio_wav"].exists() or audio_override:
        shutil.copy2(audio_src, p["audio_wav"])

    rows = build_schedule(spec)
    meta = spec.META
    html = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>《一眼故乡 · 20秒33镜》{meta['ep_id']} {meta['city_display']}</title>
<style>body{{margin:0;background:#0a0d14;color:#f3efe6;font-family:"Noto Serif SC",serif;display:flex;flex-direction:column;align-items:center;padding:32px;}}
video{{max-width:960px;width:100%;border-radius:10px;box-shadow:0 24px 64px rgba(0,0,0,.6);}}</style></head>
<body><h1>《一眼故乡 · 20秒33镜》{meta['ep_id']} · {meta['city_display']}</h1>
<p>20.000s · 24fps · 480帧 · 33镜自动锁弧 · Zero-Cost V5 Pipeline</p>
<video controls playsinline src="renders/{p['master_mp4'].name}"></video></body></html>
"""
    (p["proj"] / "index.html").write_text(html, encoding="utf-8")
    v_cnt = sum(1 for r in rows if r["kind"] == "video")
    print(f"[INIT] {meta['ep_id']} {meta['city_display']} -> {p['proj']} | 33 shots / 480f / {v_cnt} video slots OK", flush=True)


def build_plates_contact_sheet(spec, output_root: str | Path | None = None):
    p = project_paths(spec, output_root=output_root)
    thumbs = []
    missing = []
    for i in range(1, 33):
        sid = f"s{i:02d}"
        fp = p["plates"] / f"{sid}.png"
        if not fp.exists():
            missing.append(sid)
            continue
        im = Image.open(fp).convert("RGB")
        assert im.size == (W, H), f"{sid} wrong size {im.size}"
        th = im.resize((480, 270), Image.Resampling.LANCZOS)
        dr = ImageDraw.Draw(th)
        y_line = int(round(270 * LINE))
        dr.line([(0, y_line), (480, y_line)], fill=(0, 235, 255), width=2)
        dr.rectangle([0, 0, 128, 24], fill=(12, 16, 24))
        dr.text((8, 5), f"{sid} 1920x1080", fill=(255, 230, 145))
        thumbs.append(th)
    if missing:
        raise RuntimeError(f"[{spec.META['ep_id']}] Missing plates: {missing}")
    sheet = Image.new("RGB", (4 * 480, 8 * 270), (12, 14, 18))
    for idx, th in enumerate(thumbs):
        sheet.paste(th, ((idx % 4) * 480, (idx // 4) * 270))
    out_sheet = p["v4"] / "plates_contact_sheet.jpg"
    sheet.save(out_sheet, quality=92)
    print(f"[PLATES] {spec.META['ep_id']} ALL 32 plates verified 1920x1080 -> {out_sheet}", flush=True)


def cmd_conform_plates(spec, map_json: str | None, output_root: str | Path | None = None):
    p = project_paths(spec, output_root=output_root)
    if map_json:
        mapping = json.loads(Path(map_json).read_text(encoding="utf-8-sig"))
        for sid, src_str in sorted(mapping.items()):
            src = Path(src_str)
            assert src.exists(), f"Missing source image for {sid}: {src}"
            zcm.conform_aspect_image(src, p["plates"] / f"{sid}.png", W, H)
            (p["v4"] / f"_rep_{sid}.png").unlink(missing_ok=True)
        print(f"[CONFORM] {spec.META['ep_id']} conformed {len(mapping)} plates from {map_json}", flush=True)
    build_plates_contact_sheet(spec, output_root=output_root)


def build_qwen21_t2i_graph(prompt: str, seed: int, prefix: str, comfy_url: str | None = None) -> dict:
    """Standard local ComfyUI Qwen-Image 2.1 pure T2I workflow (1344x768, zero-cost)."""
    unet_name = zcm.resolve_comfy_model_input(
        "UNETLoader", "unet_name", "qwen_image_2.1_int8_convrot.safetensors", "qwen_image_2.1", comfy_url
    )
    clip_name = zcm.resolve_comfy_model_input(
        "CLIPLoader", "clip_name", "qwen3vl_8b_int8_convrot.safetensors", "qwen3vl_8b", comfy_url
    )
    vae_name = zcm.resolve_comfy_model_input(
        "VAELoader", "vae_name", "qwen_image_2.1_vae_bf16.safetensors", "qwen_image_2.1_vae", comfy_url
    )
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": unet_name, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": clip_name, "type": "qwen_image", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": vae_name}},
        "4": {"class_type": "TextEncodeQwenImage21", "inputs": {
            "clip": ["2", 0], "vae": ["3", 0], "prompt": prompt,
            "negative_prompt": QWEN_NEG, "resolution": 1024,
        }},
        "5": {"class_type": "QwenImage21Cache", "inputs": {"model": ["1", 0], "device": "auto", "dtype": "default"}},
        "6": {"class_type": "EmptyLatentImage", "inputs": {"width": 1344, "height": 768, "batch_size": 1}},
        "7": {"class_type": "KSampler", "inputs": {
            "model": ["5", 0], "positive": ["4", 0], "negative": ["4", 1],
            "latent_image": ["6", 0], "seed": seed, "steps": 22, "cfg": 1.0,
            "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0,
        }},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["3", 0]}},
        "9": {"class_type": "SaveImage", "inputs": {"images": ["8", 0], "filename_prefix": f"qwen21_{prefix}"}},
    }


def cmd_gen_plates_comfy(
    spec,
    shots_subset: list[str],
    force: bool = False,
    seed_offset: int = 0,
    output_root: str | Path | None = None,
    comfy_url: str | None = None,
):
    p = project_paths(spec, output_root=output_root)
    raw_dir = p["v4"] / "plates_comfy_raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    ok = zcm.ensure_comfyui_server(auto_start=True, wait_seconds=120, comfy_url=comfy_url)
    if not ok:
        raise RuntimeError(f"ComfyUI server is unreachable at {zcm.get_comfy_url(comfy_url)}")
    comfy_free_vram(comfy_url=comfy_url)

    targets = shots_subset if shots_subset else [f"s{i:02d}" for i in range(1, 33)]
    base_seed = int(spec.META.get("seed_base", 3000))
    for sid in targets:
        dst = p["plates"] / f"{sid}.png"
        if dst.exists() and dst.stat().st_size > 20_000 and not force:
            print(f"[SKIP Plate] {spec.META['ep_id']} {sid}.png exists", flush=True)
            continue
        prompt = spec.PLATE_PROMPTS[sid]
        seed = base_seed + int(sid[1:]) * 17 + seed_offset
        print(f"[Qwen-Image 2.1] Generating {spec.META['ep_id']} {sid} (1344x768, seed={seed})...", flush=True)
        wf = build_qwen21_t2i_graph(prompt, seed, f"{spec.META['file_prefix']}_{sid}", comfy_url=comfy_url)
        files = zcm.submit_comfy_workflow(wf, raw_dir, f"{sid}_raw", timeout=600, comfy_url=comfy_url)
        imgs = [Path(f) for f in files if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
        assert imgs, f"No image returned for {sid}: {files}"
        zcm.conform_aspect_image(imgs[0], dst, W, H)
        (p["v4"] / f"_rep_{sid}.png").unlink(missing_ok=True)
        print(f"[DONE Plate] {spec.META['ep_id']} {sid}.png conformed to 1920x1080", flush=True)
    build_plates_contact_sheet(spec, output_root=output_root)


def build_wan22_graph(
    img_name: str,
    prompt: str,
    length: int,
    seed: int,
    prefix: str,
    comfy_url: str | None = None,
) -> dict:
    """Standard local ComfyUI Wan 2.2 14B Q8_0 (4-step lightx2v) I2V workflow."""
    high_unet = zcm.resolve_comfy_model_input(
        "UnetLoaderGGUF", "unet_name", "Wan22/wan2.2_i2v_high_noise_14B_Q8_0.gguf", "high_noise_14b", comfy_url
    )
    low_unet = zcm.resolve_comfy_model_input(
        "UnetLoaderGGUF", "unet_name", "Wan22/wan2.2_i2v_low_noise_14B_Q8_0.gguf", "low_noise_14b", comfy_url
    )
    high_lora = zcm.resolve_comfy_model_input(
        "LoraLoaderModelOnly", "lora_name",
        "Wan22/wan2.2_i2v_A14b_high_noise_lora_rank64_lightx2v_4step_1022.safetensors",
        "high_noise_lora", comfy_url,
    )
    low_lora = zcm.resolve_comfy_model_input(
        "LoraLoaderModelOnly", "lora_name",
        "Wan22/wan2.2_i2v_A14b_low_noise_lora_rank64_lightx2v_4step_1022.safetensors",
        "low_noise_lora", comfy_url,
    )
    clip_name = zcm.resolve_comfy_model_input(
        "CLIPLoader", "clip_name", "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "umt5_xxl", comfy_url
    )
    vae_name = zcm.resolve_comfy_model_input(
        "VAELoader", "vae_name", "wan_2.1_vae_fp8_e4m3fn.safetensors", "wan_2.1_vae", comfy_url
    )
    cv_name = zcm.resolve_comfy_model_input(
        "CLIPVisionLoader", "clip_name", "clip_vision_h_fp8_e4m3fn.safetensors", "clip_vision_h", comfy_url
    )
    return {
        "1": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": high_unet}},
        "2": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": low_unet}},
        "3": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "strength_model": 1.0, "lora_name": high_lora}},
        "4": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["2", 0], "strength_model": 1.0, "lora_name": low_lora}},
        "5": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["3", 0], "shift": 8.0}},
        "6": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["4", 0], "shift": 8.0}},
        "7": {"class_type": "CLIPLoader", "inputs": {"clip_name": clip_name, "type": "wan", "device": "default"}},
        "8": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["7", 0], "text": prompt}},
        "9": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["7", 0], "text": WAN_NEG}},
        "10": {"class_type": "VAELoader", "inputs": {"vae_name": vae_name}},
        "11": {"class_type": "LoadImage", "inputs": {"image": img_name}},
        "12": {"class_type": "CLIPVisionLoader", "inputs": {"clip_name": cv_name}},
        "13": {"class_type": "CLIPVisionEncode", "inputs": {"clip_vision": ["12", 0], "image": ["11", 0], "crop": "center"}},
        "14": {"class_type": "WanImageToVideo", "inputs": {
            "positive": ["8", 0], "negative": ["9", 0], "vae": ["10", 0],
            "width": WAN_W, "height": WAN_H, "length": length, "batch_size": 1,
            "clip_vision_output": ["13", 0], "start_image": ["11", 0],
        }},
        "15": {"class_type": "KSamplerAdvanced", "inputs": {
            "model": ["5", 0], "add_noise": "enable", "noise_seed": seed,
            "steps": 4, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple",
            "positive": ["14", 0], "negative": ["14", 1], "latent_image": ["14", 2],
            "start_at_step": 0, "end_at_step": 2, "return_with_leftover_noise": "enable",
        }},
        "16": {"class_type": "KSamplerAdvanced", "inputs": {
            "model": ["6", 0], "add_noise": "disable", "noise_seed": 0,
            "steps": 4, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple",
            "positive": ["14", 0], "negative": ["14", 1], "latent_image": ["15", 0],
            "start_at_step": 2, "end_at_step": 10000, "return_with_leftover_noise": "disable",
        }},
        "17": {"class_type": "VAEDecode", "inputs": {"samples": ["16", 0], "vae": ["10", 0]}},
        "18": {"class_type": "CreateVideo", "inputs": {"images": ["17", 0], "fps": WAN_FPS}},
        "19": {"class_type": "SaveVideo", "inputs": {
            "video": ["18", 0], "filename_prefix": f"video/{prefix}", "format": "mp4", "codec": "h264",
        }},
    }


def upscale_and_interp_24fps(src_mp4: Path, dst_mp4: Path):
    vf = (
        "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
        "scale=1920:1080:flags=lanczos,unsharp=3:3:0.42:3:3:0.0"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(src_mp4),
        "-vf", vf, "-c:v", "libx264", "-crf", "13", "-preset", "slow",
        "-pix_fmt", "yuv420p", "-an", str(dst_mp4),
    ], check=True)


def build_video_preview_sheet(spec, output_root: str | Path | None = None):
    p = project_paths(spec, output_root=output_root)
    rows = []
    for sid in spec.VIDEO_SPECS.keys():
        vp = p["videos"] / f"{sid}.mp4"
        if not vp.exists():
            continue
        cap = cv.VideoCapture(str(vp))
        n = int(cap.get(cv.CAP_PROP_FRAME_COUNT))
        thumbs = []
        for frac in (0.1, 0.5, 0.9):
            cap.set(cv.CAP_PROP_POS_FRAMES, min(max(0, n - 1), int(n * frac)))
            ok, fr = cap.read()
            if ok:
                cv.line(fr, (0, int(fr.shape[0] * LINE)), (fr.shape[1], int(fr.shape[0] * LINE)), (255, 255, 0), 2)
                cv.putText(fr, f"{sid} @{frac:.1f} ({n}f)", (20, 46), cv.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 255), 2)
                thumbs.append(cv.resize(fr, (480, 270)))
        cap.release()
        if len(thumbs) == 3:
            rows.append(np.hstack(thumbs))
    if rows:
        out_jpg = p["v4"] / "videos_preview.jpg"
        cv.imwrite(str(out_jpg), np.vstack(rows), [int(cv.IMWRITE_JPEG_QUALITY), 88])
        print(f"[Preview] {spec.META['ep_id']} saved {len(rows)}x3 video QA strip -> {out_jpg}", flush=True)


def cmd_gen_videos(
    spec,
    shots_subset: list[str],
    force: bool = False,
    seed_offset: int = 0,
    output_root: str | Path | None = None,
    comfy_url: str | None = None,
):
    p = project_paths(spec, output_root=output_root)
    print(f"[ComfyUI] Ensuring server online for {spec.META['ep_id']}...", flush=True)
    ok = zcm.ensure_comfyui_server(auto_start=True, wait_seconds=120, comfy_url=comfy_url)
    if not ok:
        raise RuntimeError(f"ComfyUI server is unreachable at {zcm.get_comfy_url(comfy_url)}")
    comfy_free_vram(comfy_url=comfy_url)

    targets = shots_subset if shots_subset else list(spec.VIDEO_SPECS.keys())
    for sid in targets:
        length, base_seed, prompt = spec.VIDEO_SPECS[sid]
        out_mp4 = p["videos"] / f"{sid}.mp4"
        if out_mp4.exists() and out_mp4.stat().st_size > 150_000 and not force:
            print(f"[SKIP] {spec.META['ep_id']} {sid}.mp4 exists ({out_mp4.stat().st_size // 1024} KB)", flush=True)
            continue
        plate = p["plates"] / f"{sid}.png"
        assert plate.exists(), f"Missing plate: {plate}"
        comfy_img_name = zcm.upload_comfy_image(plate, f"{spec.META['file_prefix']}_{sid}.png", comfy_url=comfy_url)

        seed = base_seed + seed_offset
        print(f"[Wan2.2] {spec.META['ep_id']} {sid} ({WAN_W}x{WAN_H}, {length}f @ {WAN_FPS}fps, seed={seed})...", flush=True)
        wf = build_wan22_graph(comfy_img_name, prompt, length, seed, f"{spec.META['file_prefix']}_{sid}", comfy_url=comfy_url)
        files = zcm.submit_comfy_workflow(wf, p["videos_raw"], f"{sid}_raw", timeout=1800, comfy_url=comfy_url)
        mp4s = [Path(f) for f in files if f.lower().endswith(".mp4")]
        assert mp4s, f"No MP4 returned for {sid}: {files}"
        print(f"[Upscale 24fps 1080p] {mp4s[0].name} -> {out_mp4.name}...", flush=True)
        upscale_and_interp_24fps(mp4s[0], out_mp4)
        (p["v4"] / f"_rep_{sid}.png").unlink(missing_ok=True)
        print(f"[DONE] {spec.META['ep_id']} {sid}.mp4 ({out_mp4.stat().st_size // 1024} KB)", flush=True)

    build_video_preview_sheet(spec, output_root=output_root)


# ---------------- LOCK (zahT3/china CIE-Lab Parabolic Arc Lock) ----------------
def load_rep_frame(proj: Path, v4_dir: Path, sh: dict) -> np.ndarray:
    src = proj / sh["src"]
    if sh["kind"] == "image":
        bgr = cv.imread(str(src))
        if bgr is None:
            raise FileNotFoundError(f"Missing image: {src}")
        return cv.cvtColor(bgr, cv.COLOR_BGR2RGB)
    t_sample = sh.get("t_in", 0.15) + (0.25 if sh["id"] != "s32" else 0.8)
    tmp = v4_dir / f"_rep_{sh['id']}.png"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", f"{t_sample:.3f}", "-i", str(src), "-vframes", "1", str(tmp)],
        check=True,
    )
    return cv.cvtColor(cv.imread(str(tmp)), cv.COLOR_BGR2RGB)


def detect_arc(img: np.ndarray, crest=(0.35, 0.65), sag=(0.02, 0.36)) -> dict:
    b = cv.GaussianBlur(cv.resize(img, (AW, AH), interpolation=cv.INTER_AREA), (0, 0), 2.2).astype(np.float32) / 255.0
    lab = cv.cvtColor(b, cv.COLOR_RGB2Lab)
    g = np.linalg.norm(lab[4:] - lab[:-4], axis=2)
    g = np.pad(g, ((2, 2), (0, 0)))[:, COLS]
    g = g / np.maximum(np.percentile(g, 99.5, axis=0, keepdims=True), 3.0)

    C = np.arange(int(crest[0] * AH), int(crest[1] * AH))
    S = np.arange(int(sag[0] * AH), max(int(sag[0] * AH) + 2, int(sag[1] * AH)), 2)
    T = np.arange(-35, 36, 5)

    best = None
    col_idx = np.arange(len(COLS))
    for c0 in range(0, len(C), 32):
        cc = C[c0:c0 + 32]
        Y = cc[:, None, None, None] + T[None, None, :, None] * U + S[None, :, None, None] * (U ** 2)
        Yi = np.clip(np.rint(Y).astype(int), 0, AH - 1)
        ok = (Y >= 0) & (Y < AH)
        sc = (np.minimum(g[Yi, col_idx], 1.2) * ok).mean(-1) - 0.0006 * np.abs(T)[None, None, :]
        idx = np.unravel_index(np.argmax(sc), sc.shape)
        if best is None or sc[idx] > best[0]:
            best = (float(sc[idx]), int(cc[idx[0]]), int(S[idx[1]]), int(T[idx[2]]))

    sc, c, s, t = best
    yy = c + t * U + s * (U ** 2)
    pts = []
    for j, y0 in enumerate(yy):
        lo, hi = int(max(0, y0 - 7)), int(min(AH - 1, y0 + 7))
        col = g[lo:hi + 1, j]
        if col.size < 3 or col.max() < 0.25:
            continue
        k = int(np.argmax(col))
        pts.append((float(U[j]), float(lo + k), float(col[k])))

    if len(pts) >= 12:
        p = np.array(pts, dtype=np.float64)
        coef = np.array([float(c), float(t), float(s)])
        for _ in range(3):
            A = np.stack([np.ones(len(p)), p[:, 0], p[:, 0] ** 2], axis=1)
            wts = np.sqrt(np.maximum(p[:, 2], 1e-4))
            coef, *_ = np.linalg.lstsq(A * wts[:, None], p[:, 1] * wts, rcond=None)
            r = np.abs(A @ coef - p[:, 1])
            keep = r < max(1.8, np.percentile(r, 80))
            if keep.sum() >= 10:
                p = p[keep]
        c_n, t_n, s_n = coef / AH
    else:
        c_n, t_n, s_n = c / AH, t / AH, s / AH

    return dict(c=float(c_n), t=float(t_n), s=float(s_n), score=float(sc), n=len(pts))


def vertex_of(a: dict) -> tuple[float, float]:
    u = float(np.clip(-a["t"] / (2.0 * a["s"]), -0.24, 0.24)) if a["s"] > 1e-4 else 0.0
    xv = (u + 1.0) / 2.0
    yv = a["c"] + a["t"] * u + a["s"] * u * u
    return float(xv), float(yv)


def solve_lock(a: dict, pw: int, ph: int, sag_target: float = 0.15, smax: float = 1.14) -> dict:
    xv, yv = vertex_of(a)
    k = max(0.0, a["s"]) * ph / ((pw / 2.0) ** 2)
    X0, Y0 = 0.5 * W, LINE * H
    px, py = xv * pw, yv * ph

    cover = max(X0 / max(px, 1.0), (W - X0) / max(pw - px, 1.0), Y0 / max(py, 1.0), (H - Y0) / max(ph - py, 1.0)) * 1.004
    s_sag = (k * W * W / (4.0 * sag_target * H)) if k > 1e-9 else cover
    s = max(1.004, min(max(cover, min(s_sag, smax)), smax))
    off_x = X0 - s * px
    off_y = Y0 - s * py

    min_ox = W - s * pw
    if off_x > 0:
        off_x = min(off_x, 0.0)
    elif off_x < min_ox:
        off_x = max(off_x, min_ox)

    return dict(
        scale=float(s),
        off=[float(off_x), float(off_y)],
        cover=float(cover),
        sag_screen=float(k * W * W / (4.0 * s * H)),
        vertex=[float(xv), float(yv)],
        screen_vertex=[float((s * px + off_x) / W), float((s * py + off_y) / H)],
    )


def warp_frame_clean_sky(raw_img: np.ndarray, M: np.ndarray, out_w: int = W, out_h: int = H) -> np.ndarray:
    """Warp frame using BORDER_REFLECT for sides/bottom, and seamless smooth sky fill on top when oy > 0."""
    warped = cv.warpAffine(raw_img, M, (out_w, out_h), flags=cv.INTER_CUBIC, borderMode=cv.BORDER_REFLECT)
    oy = float(M[1, 2])
    if oy > 2.0:
        pad_h = min(out_h // 2, int(math.ceil(oy)))
        top_src = cv.resize(raw_img[0:12, :, :], (out_w, 12), interpolation=cv.INTER_AREA)
        sky_row = cv.GaussianBlur(np.median(top_src, axis=0, keepdims=True).astype(np.float32), (101, 1), 24.0)
        warped[0:pad_h, :] = sky_row
        blend = min(56, max(12, out_h - pad_h))
        if blend > 4:
            t = np.linspace(0.0, 1.0, blend, dtype=np.float32)[:, None, None]
            w_cos = 0.5 * (1.0 - np.cos(np.pi * t))
            warped[pad_h:pad_h + blend, :] = sky_row * (1.0 - w_cos) + warped[pad_h:pad_h + blend, :] * w_cos
    return warped


def cmd_lock(spec, output_root: str | Path | None = None):
    p = project_paths(spec, output_root=output_root)
    rows = build_schedule(spec)
    use_curved_captions = any(bool(r.get("caption_cn")) for r in rows)
    lock_data = {}
    thumbs = []
    screen_ys = []

    for sh in rows:
        if sh["kind"] == "fadeout":
            lock_data[sh["id"]] = lock_data["s32"]
            continue
        img = load_rep_frame(p["proj"], p["v4"], sh)
        ph, pw = img.shape[:2]
        crest_r, sag_r = sh.get("hint", ((0.36, 0.64), (0.02, 0.36)))
        arc = detect_arc(img, crest=crest_r, sag=sag_r)
        if "dc" in sh:
            arc["c"] += sh["dc"]
        sol = solve_lock(arc, pw, ph, sag_target=sh.get("sag", 0.15), smax=sh.get("smax", 1.14))

        # V5 auto-headroom guard: keeps roofline below blank-sky band while keeping screen_vertex at 50.50%
        if use_curved_captions and (not sh.get("split_spire", False)) and (sh.get("caption_cn") or sh["id"] == "s32"):
            img_f32 = img.astype(np.float32) / 255.0
            top_g = cv.cvtColor(img[0:20, int(pw * 0.18):int(pw * 0.82)], cv.COLOR_RGB2GRAY).astype(np.float32) / 255.0
            top_e = np.hypot(cv.Sobel(top_g, cv.CV_32F, 1, 0, ksize=3) / 4.0, cv.Sobel(top_g, cv.CV_32F, 0, 1, ksize=3) / 4.0)
            if float(np.percentile(top_e, 95)) < 0.045:
                y_req = 295 if sh["id"] == "s32" else 410
                x0_b, x1_b = (620, 1300) if sh["id"] == "s32" else (560, 1360)
                extra_dc = 0.0
                for _ in range(6):
                    M_chk = np.float32([[sol["scale"], 0.0, sol["off"][0]], [0.0, sol["scale"], sol["off"][1]]])
                    w_chk = warp_frame_clean_sky(img_f32, M_chk, W, H)
                    edg_chk, _ = compute_obstacle_maps(w_chk)
                    hits = np.where(np.percentile(edg_chk[:, x0_b:x1_b], 96, axis=1) > 0.055)[0]
                    y_ceil = int(hits[0]) if len(hits) else 545
                    if y_ceil >= y_req or extra_dc <= -0.18:
                        break
                    arc["c"] -= 0.03
                    extra_dc -= 0.03
                    sol = solve_lock(arc, pw, ph, sag_target=sh.get("sag", 0.15), smax=sh.get("smax", 1.14))

        lock_data[sh["id"]] = dict(size=[pw, ph], arc=arc, solve=sol)
        screen_ys.append(sol["screen_vertex"][1] * 100.0)

        s = sol["scale"]
        ox, oy = sol["off"]
        M = np.float32([[s, 0.0, ox], [0.0, s, oy]])
        warped = warp_frame_clean_sky(img, M, W, H)
        cv.line(warped, (0, int(round(LINE * H))), (W, int(round(LINE * H))), (0, 240, 255), 3)
        xs = np.linspace(0, W - 1, 120, dtype=np.float32)
        u_sc = ((xs - ox) / s / pw) * 2.0 - 1.0
        ys = s * ph * (arc["c"] + arc["t"] * u_sc + arc["s"] * (u_sc ** 2)) + oy
        pts_poly = np.stack([xs, np.clip(ys, 0, H - 1)], axis=1).astype(np.int32)
        cv.polylines(warped, [pts_poly], False, (255, 225, 40), 4)
        cv.circle(warped, (int(round(sol["screen_vertex"][0] * W)), int(round(sol["screen_vertex"][1] * H))), 12, (255, 60, 60), -1)

        th = Image.fromarray(warped).resize((480, 270), Image.Resampling.LANCZOS)
        dr = ImageDraw.Draw(th)
        dr.rectangle([0, 0, 480, 28], fill=(12, 16, 24))
        dr.text((8, 6), f"{sh['id']} ({sh['frames']}f) Y={sol['screen_vertex'][1]*100:.2f}% s={s:.2f} rawY={sol['vertex'][1]*100:.1f}%", fill=(245, 242, 235))
        thumbs.append(th)

    med_y = float(np.median(screen_ys))
    iqr_y = float(np.percentile(screen_ys, 75) - np.percentile(screen_ys, 25))
    summary = dict(line_target_pct=LINE * 100.0, median_locked_y_pct=round(med_y, 3), iqr_locked_y_pct=round(iqr_y, 3), shots=lock_data)
    (p["v4"] / "lock_v4.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    sheet = Image.new("RGB", (4 * 480, 8 * 270), (14, 16, 22))
    for idx, th in enumerate(thumbs):
        sheet.paste(th, ((idx % 4) * 480, (idx // 4) * 270))
    sheet.save(p["v4"] / "lock_study_sheet.jpg", quality=92)
    print(f"[LOCK] {spec.META['ep_id']} 32 shots -> median Y={med_y:.2f}%, IQR={iqr_y:.3f}% | saved lock_v4.json & lock_study_sheet.jpg", flush=True)


# ---------------- RENDER & TYPOGRAPHY ----------------
def grade_zaht3(img_rgb_f32: np.ndarray, soften: bool = True, bright_lift: bool = False) -> np.ndarray:
    lab = cv.cvtColor(np.ascontiguousarray(img_rgb_f32, np.float32), cv.COLOR_RGB2Lab)
    L = lab[..., 0] / 100.0
    if bright_lift:
        L = np.power(np.clip(L, 0.0, 1.0), 0.93)
    L = np.where(L > 0.82, 0.82 + 0.18 * np.tanh((L - 0.82) / 0.18), L)
    lab[..., 0] = L * 100.0
    C = np.hypot(lab[..., 1], lab[..., 2])
    Cm = 88.0 if bright_lift else 86.0
    f = np.where(C > 1e-3, Cm * np.tanh(C * 0.98 / Cm) / np.maximum(C, 1e-3), 1.0).astype(np.float32)
    lab[..., 1] *= f
    lab[..., 2] *= f
    out = cv.cvtColor(lab, cv.COLOR_Lab2RGB)
    if soften:
        out = 0.72 * out + 0.28 * cv.GaussianBlur(out, (0, 0), 0.65)
    return np.clip(out, 0.0, 1.0)


def about_crest(img: np.ndarray, zoom: float) -> np.ndarray:
    if abs(zoom - 1.0) < 1e-5:
        return img
    M = np.float32([[zoom, 0.0, CX * (1.0 - zoom)], [0.0, zoom, CY * (1.0 - zoom)]])
    return cv.warpAffine(img, M, (W, H), flags=cv.INTER_CUBIC, borderMode=cv.BORDER_REFLECT)


def sky_contrast_guard(img: np.ndarray, dark_text: bool) -> np.ndarray:
    tz = img[int(H * 0.22):int(H * 0.42), int(W * 0.22):int(W * 0.78)]
    lum = float((0.2126 * tz[..., 0] + 0.7152 * tz[..., 1] + 0.0722 * tz[..., 2]).mean())
    yy = np.linspace(0.0, 1.0, H, dtype=np.float32)
    mask = np.where(
        yy <= 0.41, 1.0,
        np.where(yy >= 0.50, 0.0, 0.5 * (1.0 + np.cos(np.pi * (yy - 0.41) / 0.09))),
    )[:, None, None]

    if (not dark_text) and lum > 0.20:
        strength = min(0.65, max(0.18, 1.0 - 0.16 / max(lum, 1e-4)))
        img = img * (1.0 - strength * mask)
    elif dark_text and lum < 0.80:
        cream = np.array([0.945, 0.935, 0.910], dtype=np.float32)[None, None, :]
        alpha = min(0.58, (0.84 - lum) / 0.42) * mask
        img = img * (1.0 - alpha) + cream * alpha
    return np.clip(img, 0.0, 1.0)


@lru_cache(maxsize=64)
def render_text_master(text: str, font_path: str, tracking_em: float = 0.14) -> Image.Image:
    size = 320
    font = ImageFont.truetype(font_path, size)
    chars = list(text)
    track_px = int(round(size * tracking_em))
    widths, bboxes = [], []
    for ch in chars:
        bb = font.getbbox(ch)
        bboxes.append(bb)
        widths.append(max(bb[2] - bb[0], int(size * 0.32)) if ch == " " else (bb[2] - bb[0]))
    total_w = sum(widths) + track_px * max(0, len(chars) - 1) + 40
    total_h = size + 120
    mask = Image.new("L", (total_w, total_h), 0)
    dr = ImageDraw.Draw(mask)
    x = 20
    for ch, w, bb in zip(chars, widths, bboxes):
        if ch != " ":
            dr.text((x - bb[0], 40), ch, font=font, fill=255)
        x += w + track_px
    bbox = mask.getbbox()
    return mask.crop(bbox) if bbox else mask


def width_for_height(mask_img: Image.Image, target_h: float, max_w: int) -> int:
    mw, mh = mask_img.size
    return min(max_w, max(12, int(round(target_h * mw / float(mh)))))


def composite_text_any(
    canvas: np.ndarray,
    mask_img: Image.Image,
    target_w: int,
    cx: float,
    cy: float,
    rgb: tuple[float, float, float],
    opacity: float = 1.0,
    shadow: bool = False,
    blur_sh: float = 3.5,
):
    H_c, W_c = canvas.shape[:2]
    if opacity <= 0.005 or target_w < 8:
        return
    mw, mh = mask_img.size
    target_h = max(4, int(round(target_w * mh / float(mw))))
    resized = mask_img.resize((target_w, target_h), Image.Resampling.LANCZOS)
    alpha = np.asarray(resized.filter(ImageFilter.GaussianBlur(0.55)), dtype=np.float32) / 255.0 * opacity

    x0 = int(round(cx - target_w * 0.5))
    y0 = int(round(cy - target_h * 0.5))
    x1, y1 = x0 + target_w, y0 + target_h
    cx0, cy0 = max(0, x0), max(0, y0)
    cx1, cy1 = min(W_c, x1), min(H_c, y1)
    if cx1 <= cx0 or cy1 <= cy0:
        return
    a = alpha[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0, None]
    if shadow:
        sh_a = np.asarray(resized.filter(ImageFilter.GaussianBlur(blur_sh)), dtype=np.float32) / 255.0 * (opacity * 0.44)
        sa = sh_a[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0, None]
        canvas[cy0:cy1, cx0:cx1] = canvas[cy0:cy1, cx0:cx1] * (1.0 - sa)
    col = np.array(rgb, dtype=np.float32)[None, None, :]
    canvas[cy0:cy1, cx0:cx1] = canvas[cy0:cy1, cx0:cx1] * (1.0 - a) + col * a


def draw_act1_caption(canvas: np.ndarray, text: str, font_reg: str, local_k: int, total_f: int):
    op = min(1.0, (local_k + 1) / 4.0) * min(1.0, (total_f - local_k) / 4.0) * 0.88
    if op <= 0.02:
        return
    bar_x, bar_y0, bar_y1 = 68, 976, 1004
    bar_col = np.array([0.96, 0.95, 0.92], dtype=np.float32)
    canvas[bar_y0:bar_y1, bar_x:bar_x + 3] = canvas[bar_y0:bar_y1, bar_x:bar_x + 3] * (1.0 - op * 0.85) + bar_col * (op * 0.85)
    mask = render_text_master(text, font_reg, tracking_em=0.12)
    target_w = width_for_height(mask, 26.0, 620)
    composite_text_any(canvas, mask, target_w, cx=bar_x + 18 + target_w * 0.5, cy=990.0,
                       rgb=(0.96, 0.95, 0.92), opacity=op, shadow=True)


def _stamp_curved_line(
    mask_ss: Image.Image,
    text: str,
    font: ImageFont.FreeTypeFont,
    cx_ss: float,
    y_crest_ss: float,
    k_curve_ss: float,
    track_ss: float,
    dot_pad_ss: float,
    ss: int,
    anchor_dx_ss: float = 0.0,
):
    """Render one line of text curved tangentially along y(dx) = y_crest + k * dx^2 onto an L mask."""
    chars = list(text.strip())
    if not chars:
        return
    advances = []
    glyph_imgs = []
    ref_bb = font.getbbox("国H")
    ref_h = max(12, ref_bb[3] - ref_bb[1])
    ref_cy = (ref_bb[1] + ref_bb[3]) * 0.5

    for ch in chars:
        if ch == " ":
            advances.append(ref_h * 0.36)
            glyph_imgs.append(None)
        elif ch == "·":
            advances.append(ref_h * 0.34 + dot_pad_ss * 2.0)
            glyph_imgs.append(("DOT", None))
        else:
            bb = font.getbbox(ch)
            gw = max(6, bb[2] - bb[0])
            pad = int(ref_h * 0.45)
            box_w = gw + pad * 2
            box_h = int(ref_h * 1.9)
            g = Image.new("L", (box_w, box_h), 0)
            dr = ImageDraw.Draw(g)
            tx = pad - bb[0]
            ty = int(round(box_h * 0.5 - ref_cy))
            dr.text((tx, ty), ch, font=font, fill=255)
            advances.append(float(gw))
            glyph_imgs.append(("CHAR", g))

    total_w = sum(advances) + track_ss * max(0, len(chars) - 1)
    x_cur = anchor_dx_ss - total_w * 0.5

    for adv, item in zip(advances, glyph_imgs):
        dx = x_cur + adv * 0.5
        if item is not None:
            kind, g = item
            y_pos = y_crest_ss + k_curve_ss * (dx * dx)
            slope = 2.0 * k_curve_ss * dx
            angle_deg = -math.degrees(math.atan(slope))
            if kind == "DOT":
                r = max(2, int(round(ref_h * 0.11)))
                px = int(round(cx_ss + dx))
                py = int(round(y_pos))
                dr_m = ImageDraw.Draw(mask_ss)
                dr_m.ellipse([px - r, py - r, px + r, py + r], fill=255)
            else:
                rot = g.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=True)
                rw, rh = rot.size
                px = int(round(cx_ss + dx - rw * 0.5))
                py = int(round(y_pos - rh * 0.5))
                bg_crop = mask_ss.crop((px, py, px + rw, py + rh))
                merged = Image.fromarray(np.maximum(np.asarray(bg_crop), np.asarray(rot)))
                mask_ss.paste(merged, (px, py))
        x_cur += adv + track_ss


@lru_cache(maxsize=256)
def render_curved_bilingual_patch(
    cn_text: str,
    en_text: str,
    font_bold_path: str,
    y_cn_px: float = 365.0,
    split_spire: bool = False,
    wing_dx_px: float = 335.0,
) -> tuple[np.ndarray, np.ndarray, int, int]:
    """3x supersampled razor-sharp curved bilingual subtitle masks (44pt CN / 17.5pt EN) at 1920x1080."""
    SS = 3
    patch_w, patch_h = 1520, 260
    x0 = (W - patch_w) // 2
    y0 = max(0, min(H - patch_h, int(round(y_cn_px - 75.0))))

    pw_ss, ph_ss = patch_w * SS, patch_h * SS
    cx_ss = pw_ss * 0.5
    y_cn_ss = (y_cn_px - y0) * SS
    y_en_ss = (y_cn_px + 40.0 - y0) * SS
    k_curve_px = 0.000175
    k_curve_ss = k_curve_px / float(SS)

    f_cn = ImageFont.truetype(font_bold_path, int(round(44.0 * SS)))
    f_en = ImageFont.truetype(font_bold_path, int(round(17.5 * SS)))

    cn_mask = Image.new("L", (pw_ss, ph_ss), 0)
    en_mask = Image.new("L", (pw_ss, ph_ss), 0)

    if split_spire and ("·" in cn_text):
        cn_parts = [p.strip() for p in cn_text.split("·", 1)]
        en_parts = [p.strip() for p in en_text.split("·", 1)] if "·" in en_text else [en_text.strip(), ""]
        wing_dx = wing_dx_px * SS
        _stamp_curved_line(cn_mask, cn_parts[0], f_cn, cx_ss, y_cn_ss, k_curve_ss, 5.5 * SS, 10.0 * SS, SS, anchor_dx_ss=-wing_dx)
        _stamp_curved_line(cn_mask, cn_parts[1], f_cn, cx_ss, y_cn_ss, k_curve_ss, 5.5 * SS, 10.0 * SS, SS, anchor_dx_ss=+wing_dx)
        if en_parts[0]:
            _stamp_curved_line(en_mask, en_parts[0], f_en, cx_ss, y_en_ss, k_curve_ss, 2.6 * SS, 6.0 * SS, SS, anchor_dx_ss=-wing_dx)
        if len(en_parts) > 1 and en_parts[1]:
            _stamp_curved_line(en_mask, en_parts[1], f_en, cx_ss, y_en_ss, k_curve_ss, 2.6 * SS, 6.0 * SS, SS, anchor_dx_ss=+wing_dx)
    else:
        _stamp_curved_line(cn_mask, cn_text, f_cn, cx_ss, y_cn_ss, k_curve_ss, 6.5 * SS, 14.0 * SS, SS, anchor_dx_ss=0.0)
        if en_text.strip():
            _stamp_curved_line(en_mask, en_text.strip(), f_en, cx_ss, y_en_ss, k_curve_ss, 3.0 * SS, 8.0 * SS, SS, anchor_dx_ss=0.0)

    cn_1x = cn_mask.resize((patch_w, patch_h), Image.Resampling.LANCZOS)
    en_1x = en_mask.resize((patch_w, patch_h), Image.Resampling.LANCZOS)
    return (
        np.asarray(cn_1x, dtype=np.float32) / 255.0,
        np.asarray(en_1x, dtype=np.float32) / 255.0,
        x0,
        y0,
    )


def compute_obstacle_maps(frame_rgb_f32: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return (edge_dilated, obs_dilated) maps on clean 1920x1080 frame to detect structures/trees/birds."""
    u8 = np.clip(np.rint(frame_rgb_f32 * 255.0), 0, 255).astype(np.uint8)
    gray = cv.cvtColor(u8, cv.COLOR_RGB2GRAY).astype(np.float32) / 255.0
    gx = cv.Sobel(gray, cv.CV_32F, 1, 0, ksize=3) / 4.0
    gy = cv.Sobel(gray, cv.CV_32F, 0, 1, ksize=3) / 4.0
    edge = np.hypot(gx, gy)

    sky_med = np.median(frame_rgb_f32[4:36, 220:1700].reshape(-1, 3), axis=0).astype(np.float32)
    sky_diff = np.linalg.norm(frame_rgb_f32 - sky_med[None, None, :], axis=2)

    kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (21, 21))
    edge_dil = cv.dilate(edge, kernel)
    obs_dil = cv.dilate(2.0 * edge + 0.65 * np.maximum(0.0, sky_diff - 0.14), kernel)
    return edge_dil, obs_dil


def select_blank_caption_pose(clean_frame: np.ndarray, sh: dict, font_bold: str) -> dict:
    """Find the cleanest zero-overlap negative-space placement (y_cn_px, split_spire, wing_dx_px)."""
    cn_text = sh.get("caption_cn", "")
    en_text = sh.get("caption_en", "")
    edge_dil, obs_dil = compute_obstacle_maps(clean_frame)

    def eval_pose(y_cn: float, split: bool, wdx: float) -> tuple[float, float]:
        cn_a, en_a, x0, y0 = render_curved_bilingual_patch(cn_text, en_text, font_bold, y_cn_px=y_cn, split_spire=split, wing_dx_px=wdx)
        ph, pw = cn_a.shape
        m = (cn_a + en_a) > 0.12
        if not np.any(m):
            return 0.0, 0.0
        sub_obs = obs_dil[y0:y0 + ph, x0:x0 + pw][m]
        sub_edg = edge_dil[y0:y0 + ph, x0:x0 + pw][m]
        return float(np.percentile(sub_obs, 95)), float(np.percentile(sub_edg, 95))

    forced_y = sh.get("cap_y")
    force_split = bool(sh.get("split_spire", False))
    candidates: list[tuple[float, bool, float]] = []
    if forced_y is not None:
        candidates.append((float(forced_y), force_split, float(sh.get("wing_dx", 335.0))))
    if force_split:
        for y_c in range(365, 185, -15):
            for wdx in (335.0, 365.0, 395.0):
                candidates.append((float(y_c), True, wdx))
        for y_c in range(295, 155, -15):
            candidates.append((float(y_c), False, 335.0))
    else:
        for y_c in range(365, 160, -15):
            candidates.append((float(y_c), False, 335.0))
        if "·" in cn_text:
            for y_c in range(365, 220, -20):
                for wdx in (335.0, 375.0):
                    candidates.append((float(y_c), True, wdx))

    best = None
    for y_c, sp, wdx in candidates:
        p95_obs, p95_edg = eval_pose(y_c, sp, wdx)
        rec = dict(y_cn_px=y_c, split_spire=sp, wing_dx_px=wdx, p95_obs=round(p95_obs, 4), p95_edge=round(p95_edg, 4))
        if best is None or (p95_obs < best["p95_obs"] - 1e-4):
            best = rec
        if p95_edg <= 0.045 and p95_obs <= 0.085:
            return rec
    return best


def draw_curved_shot_caption(
    canvas: np.ndarray,
    sh: dict,
    font_bold: str,
    local_k: int,
    total_f: int,
    pose: dict | None = None,
):
    """Composite crisp arched bilingual scenic subtitle inside pure blank sky above the Y=50.5% arc."""
    cn_text = sh.get("caption_cn", "")
    en_text = sh.get("caption_en", "")
    if not cn_text:
        return

    if total_f >= 18:
        op = min(1.0, (local_k + 1) / 2.5) * min(1.0, (total_f - local_k) / 2.5) * 0.98
    else:
        op = 0.98
    if op <= 0.02:
        return

    dark_ink = bool(sh.get("dark_text", True))
    y_cn_px = float(pose["y_cn_px"]) if pose else float(sh.get("cap_y", 365.0))
    split_spire = bool(pose["split_spire"]) if pose else bool(sh.get("split_spire", False))
    wing_dx_px = float(pose["wing_dx_px"]) if pose else float(sh.get("wing_dx", 335.0))

    cn_a, en_a, x0, y0 = render_curved_bilingual_patch(
        cn_text, en_text, font_bold, y_cn_px=y_cn_px, split_spire=split_spire, wing_dx_px=wing_dx_px
    )
    ph, pw = cn_a.shape
    combined_a = np.clip(cn_a + en_a, 0.0, 1.0)
    halo_a = cv.GaussianBlur(combined_a, (0, 0), 5.0)

    if dark_ink:
        cn_rgb = np.array([0.070, 0.078, 0.090], dtype=np.float32)[None, None, :]
        en_rgb = np.array([0.165, 0.175, 0.195], dtype=np.float32)[None, None, :]
        halo_rgb = np.array([0.970, 0.960, 0.940], dtype=np.float32)[None, None, :]
        h_a = np.clip(halo_a * (0.45 * op), 0.0, 0.48)[:, :, None]
    else:
        cn_rgb = np.array([0.980, 0.968, 0.940], dtype=np.float32)[None, None, :]
        en_rgb = np.array([0.860, 0.842, 0.805], dtype=np.float32)[None, None, :]
        halo_rgb = np.array([0.020, 0.025, 0.040], dtype=np.float32)[None, None, :]
        h_a = np.clip(halo_a * (0.58 * op), 0.0, 0.60)[:, :, None]

    c_a = (cn_a * op)[:, :, None]
    e_a = (en_a * (op * 0.92))[:, :, None]

    patch = canvas[y0:y0 + ph, x0:x0 + pw]
    patch = patch * (1.0 - h_a) + halo_rgb * h_a
    patch = patch * (1.0 - e_a) + en_rgb * e_a
    patch = patch * (1.0 - c_a) + cn_rgb * c_a
    canvas[y0:y0 + ph, x0:x0 + pw] = np.clip(patch, 0.0, 1.0)


class MediaCache:
    def __init__(self, proj: Path, rows: list[dict]):
        self.video_frames: dict[str, list[np.ndarray]] = {}
        self.still_imgs: dict[str, np.ndarray] = {}
        for sh in rows:
            sid = sh["id"]
            src = proj / sh["src"]
            kind = sh["kind"]
            if kind == "image":
                bgr = cv.imread(str(src))
                if bgr is None:
                    raise FileNotFoundError(f"Missing plate: {src}")
                self.still_imgs[sid] = cv.cvtColor(bgr, cv.COLOR_BGR2RGB).astype(np.float32) / 255.0
            elif kind in ("video", "fadeout"):
                if sid == "s33":
                    continue
                need = sh["frames"] + (8 if sid == "s32" else 0)
                t_in = sh.get("t_in", 0.15)
                dur = (need + 6) / float(FPS)
                proc = subprocess.run([
                    "ffmpeg", "-v", "error", "-ss", f"{t_in:.3f}", "-i", str(src), "-t", f"{dur:.3f}",
                    "-vf", f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                    "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
                ], capture_output=True)
                raw = np.frombuffer(proc.stdout, dtype=np.uint8).reshape((-1, H, W, 3))
                if len(raw) == 0:
                    raise RuntimeError(f"Empty video decode for {sid}: {src}")
                start_idx = 0
                while start_idx + need < len(raw) and float(np.abs(raw[start_idx + 1].astype(np.float32) - raw[start_idx].astype(np.float32)).mean()) < 0.25:
                    start_idx += 1
                chosen = raw[start_idx:start_idx + need]
                frames_f32 = [chosen[i].astype(np.float32) / 255.0 for i in range(len(chosen))]
                while len(frames_f32) < need:
                    frames_f32.append(frames_f32[-2] if len(frames_f32) >= 2 else frames_f32[-1])
                self.video_frames[sid] = frames_f32

    def get_raw_frame(self, sh: dict, local_k: int) -> np.ndarray:
        sid = sh["id"]
        if sh["kind"] == "image":
            return self.still_imgs[sid]
        elif sh["kind"] == "fadeout":
            seq = self.video_frames["s32"]
            return seq[min(len(seq) - 1, 89 + local_k)]
        seq = self.video_frames[sid]
        return seq[min(len(seq) - 1, local_k)]


def cmd_render(spec, output_root: str | Path | None = None):
    p = project_paths(spec, output_root=output_root)
    lock_map = json.loads((p["v4"] / "lock_v4.json").read_text(encoding="utf-8"))["shots"]
    rows = build_schedule(spec)
    cache = MediaCache(p["proj"], rows)
    fonts = resolve_project_fonts(p)
    font_reg = str(fonts["regular"])
    font_bold = str(fonts["bold"])
    use_curved_captions = any(bool(r.get("caption_cn")) for r in rows)

    out_mp4 = p["master_mp4"]
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "pipe:0",
        "-i", str(p["audio_wav"]),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "13", "-preset", "slow", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
        "-movflags", "+faststart", "-shortest", str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    titles = spec.META["act2_titles"]
    title_masters = {txt: render_text_master(txt, font_reg, tracking_em=0.14) for txt, _, _ in titles}
    if use_curved_captions:
        here_cn_master = render_text_master("这 里 是", font_bold, tracking_em=0.22)
        here_en_master = render_text_master("THIS IS...", font_bold, tracking_em=0.32)
        outro_cn_master = render_text_master(spec.META["outro_cn"], font_bold, tracking_em=0.20)
        outro_en_master = render_text_master(spec.META["outro_en"], font_bold, tracking_em=0.28)
    else:
        here_cn_master = None
        here_en_master = None
        outro_cn_master = render_text_master(spec.META["outro_cn"], font_reg, tracking_em=0.18)
        outro_en_master = render_text_master(spec.META["outro_en"], font_reg, tracking_em=0.30)

    w0, w1 = 215.0, 540.0
    w_ratio = w1 / w0
    t_a2_start, t_a2_end = 210, 383

    caption_poses: dict[str, dict] = {}
    if use_curved_captions:
        print(f"[CLEARANCE] Solving zero-overlap blank-sky subtitle positions for {spec.META['ep_id']}...", flush=True)
        for sh in rows:
            sid = sh["id"]
            if sh["start"] >= 383 or not sh.get("caption_cn"):
                continue
            sol = lock_map[sid]["solve"]
            M = np.float32([[sol["scale"], 0.0, sol["off"][0]], [0.0, sol["scale"], sol["off"][1]]])
            raw_mid = cache.get_raw_frame(sh, sh["frames"] // 2)
            fr_mid = warp_frame_clean_sky(raw_mid, M, W, H)
            is_b = bool(sh.get("dark_text", True))
            fr_mid = grade_zaht3(fr_mid, soften=(sh["kind"] == "image"), bright_lift=is_b)
            fr_mid = sky_contrast_guard(fr_mid, dark_text=is_b)
            pose = select_blank_caption_pose(fr_mid, sh, font_bold)
            caption_poses[sid] = pose
        (p["v4"] / "subtitle_clearance.json").write_text(json.dumps(caption_poses, indent=2, ensure_ascii=False), encoding="utf-8")

    contact_thumbs = []
    shot_lookup = {fk: sh for sh in rows for fk in range(sh["start"], sh["end"])}

    print(f"[RENDER] {spec.META['ep_id']} rendering 480 frames (20.000s @ 24fps)...", flush=True)
    for k in range(START, END):
        sh = shot_lookup[k]
        local_k = k - sh["start"]
        sol = lock_map[sh["id"]]["solve"]
        s = sol["scale"]
        ox, oy = sol["off"]

        raw_img = cache.get_raw_frame(sh, local_k)
        M = np.float32([[s, 0.0, ox], [0.0, s, oy]])
        frame = warp_frame_clean_sky(raw_img, M, W, H)

        vp = sh.get("vpush", 0.0)
        if vp > 0.0 and sh["frames"] > 1:
            t_norm = local_k / float(sh["frames"] - 1)
            frame = about_crest(frame, 1.0 + vp * (t_norm * t_norm))

        is_bright_shot = bool(sh.get("dark_text", False))
        frame = grade_zaht3(frame, soften=(sh["kind"] == "image"), bright_lift=(use_curved_captions and is_bright_shot))

        if use_curved_captions:
            if k < 383:
                frame = sky_contrast_guard(frame, dark_text=is_bright_shot)
                draw_curved_shot_caption(frame, sh, font_bold, local_k, sh["frames"], pose=caption_poses.get(sh["id"]))
        else:
            if sh.get("caption"):
                draw_act1_caption(frame, sh["caption"], font_reg, local_k, sh["frames"])
            if t_a2_start <= k < t_a2_end:
                dark_text = bool(sh.get("dark_text", False))
                frame = sky_contrast_guard(frame, dark_text=dark_text)
                for txt, ta, tb in titles:
                    if ta <= k < tb:
                        pr = (k - t_a2_start) / float(t_a2_end - t_a2_start - 1)
                        cur_w = int(round(w0 * (w_ratio ** (pr ** 1.05))))
                        cy_text = 226.0 - 10.0 * pr
                        col = (0.082, 0.075, 0.075) if dark_text else (0.961, 0.949, 0.922)
                        composite_text_any(frame, title_masters[txt], cur_w, cx=CX, cy=cy_text, rgb=col, opacity=1.0)
                        break

        if k >= 383:
            frame = sky_contrast_guard(frame, dark_text=True)
            if use_curved_captions:
                if k < 415:
                    k_h = k - 383
                    if k_h < 6:
                        op_h = 0.5 * (1.0 - math.cos(math.pi * (k_h + 1) / 6.0))
                    elif k >= 408:
                        op_h = 0.5 * (1.0 + math.cos(math.pi * (k - 408 + 1) / 7.0))
                    else:
                        op_h = 1.0
                    p_h = min(1.0, k_h / 31.0)
                    h_cn_w = width_for_height(here_cn_master, 56.0 + 2.5 * p_h, max_w=640)
                    h_en_w = width_for_height(here_en_master, 16.0 + 0.8 * p_h, max_w=460)
                    composite_text_any(frame, here_cn_master, h_cn_w, cx=CX, cy=192.0, rgb=(0.085, 0.082, 0.080), opacity=op_h)
                    composite_text_any(frame, here_en_master, h_en_w, cx=CX, cy=246.0, rgb=(0.175, 0.170, 0.165), opacity=op_h * 0.90)
                else:
                    k_c = k - 415
                    op_c = 0.5 * (1.0 - math.cos(math.pi * (k_c + 1) / 7.0)) if k_c < 7 else 1.0
                    p_c = min(1.0, k_c / 57.0)
                    cn_w = width_for_height(outro_cn_master, 86.0 + 5.0 * p_c, max_w=740)
                    en_w = width_for_height(outro_en_master, 19.0 + 1.2 * p_c, max_w=620)
                    composite_text_any(frame, outro_cn_master, cn_w, cx=CX, cy=182.0, rgb=(0.085, 0.082, 0.080), opacity=op_c)
                    composite_text_any(frame, outro_en_master, en_w, cx=CX, cy=252.0, rgb=(0.175, 0.170, 0.165), opacity=op_c * 0.90)
            else:
                k_out = k - 383
                t_op = min(1.0, (k_out + 1) / 8.0)
                p_out = min(1.0, k_out / 89.0)
                cn_w = width_for_height(outro_cn_master, 72.0 + 4.0 * p_out, max_w=680)
                en_w = width_for_height(outro_en_master, 23.0 + 1.4 * p_out, max_w=580)
                composite_text_any(frame, outro_cn_master, cn_w, cx=CX, cy=158.0, rgb=(0.095, 0.090, 0.088), opacity=t_op)
                composite_text_any(frame, outro_en_master, en_w, cx=CX, cy=240.0, rgb=(0.18, 0.17, 0.165), opacity=t_op * 0.88)

            if k >= 472:
                fp = (k - 472 + 1) / float(END - 472)
                frame = frame * (0.5 * (1.0 + math.cos(math.pi * fp)))

        frame_u8 = np.clip(np.rint(frame * 255.0), 0, 255).astype(np.uint8)
        proc.stdin.write(frame_u8.tobytes())

        if k == sh["start"] + sh["frames"] // 2:
            th = Image.fromarray(frame_u8).resize((480, 270), Image.Resampling.LANCZOS)
            dr = ImageDraw.Draw(th)
            dr.rectangle([0, 0, 480, 26], fill=(12, 16, 24))
            dr.text((8, 5), f"#{sh['shot']:02d} {sh['id']} f{sh['start']:03d}-{sh['end']:03d} ({sh['in_seconds']:.2f}s)", fill=(255, 230, 150))
            contact_thumbs.append(th)

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"FFmpeg encode exited with code {ret}")

    rows_n = (len(contact_thumbs) + 3) // 4
    sheet = Image.new("RGB", (4 * 480, rows_n * 270), (12, 14, 18))
    for i, th in enumerate(contact_thumbs):
        sheet.paste(th, ((i % 4) * 480, (i // 4) * 270))
    sheet.save(p["v4"] / "contact_sheet.jpg", quality=92)
    print(f"[RENDER] {spec.META['ep_id']} saved {out_mp4.name} ({out_mp4.stat().st_size / (1024*1024):.2f} MB)", flush=True)


# ---------------- 6-GATE HARD QA AUDIT ----------------
def rel_lum(v255: float) -> float:
    c = max(0.0, min(1.0, v255 / 255.0))
    return (c / 12.92) if c <= 0.03928 else (((c + 0.055) / 1.055) ** 2.4)


def cmd_audit(spec, output_root: str | Path | None = None) -> dict:
    p = project_paths(spec, output_root=output_root)
    mp4 = p["master_mp4"]
    wav = p["audio_wav"]

    p1 = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "f32le", "-ac", "2", "-ar", "48000", "-"], capture_output=True)
    p2 = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "2", "-ar", "48000", "-"], capture_output=True)
    a1 = np.frombuffer(p1.stdout, dtype=np.float32).reshape((-1, 2)).mean(axis=1)
    a2 = np.frombuffer(p2.stdout, dtype=np.float32).reshape((-1, 2)).mean(axis=1)
    dur = len(a1) / 48000.0
    n = min(len(a1), len(a2)) - 480
    best_corr, best_lag = -1.0, 0
    for lg in range(-240, 241, 4):
        c = float(np.corrcoef(a1[lg:n], a2[:n - lg])[0, 1]) if lg >= 0 else float(np.corrcoef(a1[:n + lg], a2[-lg:n])[0, 1])
        if c > best_corr:
            best_corr, best_lag = c, lg
    lag_ms = best_lag / 48.0
    g1 = {"pass": (best_corr >= 0.995) and (abs(lag_ms) <= 1.0) and (abs(dur - 20.0) <= 0.08),
          "duration_s": round(dur, 3), "corr_vs_ref": round(best_corr, 5), "lag_ms": round(lag_ms, 2)}

    pv = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", "scale=640:360", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    frames = np.frombuffer(pv.stdout, dtype=np.uint8).reshape((-1, 360, 640, 3)).astype(np.float32)
    n_frames = len(frames)
    rows = build_schedule(spec)
    diffs = np.abs(frames[1:] - frames[:-1]).mean(axis=(1, 2, 3))

    expected_cuts = [sh["start"] for sh in rows[1:-1]]
    max_frame_err = 0
    for cf in expected_cuts:
        lo, hi = max(0, cf - 3), min(len(diffs), cf + 2)
        pk = lo + int(np.argmax(diffs[lo:hi])) + 1
        max_frame_err = max(max_frame_err, abs(pk - cf))
    g2 = {"pass": (n_frames == 480) and (max_frame_err == 0), "total_frames": n_frames, "cuts_checked": len(expected_cuts), "max_cut_frame_err": max_frame_err}

    lj = json.loads((p["v4"] / "lock_v4.json").read_text(encoding="utf-8"))
    med, iqr = lj["median_locked_y_pct"], lj["iqr_locked_y_pct"]
    g3 = {"pass": (abs(med - 50.5) <= 0.3) and (iqr <= 0.5), "median_locked_y_pct": med, "iqr_locked_y_pct": iqr}

    motion_report, long_ok = [], True
    for sh in rows:
        if sh["frames"] >= 18 and sh["kind"] != "fadeout":
            seg = diffs[sh["start"]:sh["end"] - 1]
            mean_m, min_m, zero_runs = float(seg.mean()), float(seg.min()), int(np.sum(seg < 0.08))
            if mean_m < 0.25 or zero_runs > 3:
                long_ok = False
            motion_report.append({"id": sh["id"], "frames": sh["frames"], "mean_mae": round(mean_m, 2), "min_mae": round(min_m, 3), "near_zero_steps": zero_runs})
    g4 = {"pass": long_ok, "long_shots": motion_report}

    use_curved_captions = any(bool(r.get("caption_cn")) for r in rows)
    clearance_path = p["v4"] / "subtitle_clearance.json"
    clearance_map = json.loads(clearance_path.read_text(encoding="utf-8")) if clearance_path.exists() else {}

    min_wcag, worst_id = 99.0, ""
    for sh in rows:
        if sh["kind"] == "fadeout":
            continue
        if (not use_curved_captions) and sh["start"] < 210:
            continue
        if sh["start"] < 472:
            f_mid = sh["start"] + sh["frames"] // 2
            im = frames[f_mid]
            lum = 0.2126 * im[..., 0] + 0.7152 * im[..., 1] + 0.0722 * im[..., 2]
            if sh["start"] >= 383:
                roi = lum[int(360 * 0.08):int(360 * 0.26), int(640 * 0.22):int(640 * 0.78)]
                is_dark = True
            elif use_curved_captions:
                pose = clearance_map.get(sh["id"], {})
                yc_frac = float(pose.get("y_cn_px", 345.0)) / 1080.0
                y0_r = max(0, int(360 * (yc_frac - 0.03)))
                y1_r = min(360, int(360 * (yc_frac + 0.06)))
                if pose.get("split_spire", sh.get("split_spire", False)):
                    left_r = lum[y0_r:y1_r, int(640 * 0.22):int(640 * 0.44)]
                    right_r = lum[y0_r:y1_r, int(640 * 0.56):int(640 * 0.78)]
                    roi = np.concatenate([left_r, right_r], axis=1)
                else:
                    roi = lum[y0_r:y1_r, int(640 * 0.28):int(640 * 0.72)]
                is_dark = bool(sh.get("dark_text", True))
            else:
                roi = lum[int(360 * 0.12):int(360 * 0.30), int(640 * 0.22):int(640 * 0.78)]
                is_dark = bool(sh.get("dark_text", False))
            bg = float(np.median(roi))
            fg = float(np.percentile(roi, 0.5) if is_dark else np.percentile(roi, 99.5))
            l1, l2 = rel_lum(fg), rel_lum(bg)
            cr = (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)
            if cr < min_wcag:
                min_wcag, worst_id = cr, f"{sh['id']}@f{f_mid}"
    if use_curved_captions:
        for lbl_o, f_o in (("outro_here", 398), ("outro_city", 436)):
            im_o = frames[f_o]
            lum_o = 0.2126 * im_o[..., 0] + 0.7152 * im_o[..., 1] + 0.0722 * im_o[..., 2]
            roi_o = lum_o[int(360 * 0.12):int(360 * 0.26), int(640 * 0.22):int(640 * 0.78)]
            l1, l2 = rel_lum(float(np.percentile(roi_o, 0.5))), rel_lum(float(np.median(roi_o)))
            cr_o = (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)
            if cr_o < min_wcag:
                min_wcag, worst_id = cr_o, f"{lbl_o}@f{f_o}"
    g5 = {"pass": min_wcag >= 5.5, "min_wcag": round(min_wcag, 2), "worst_frame": worst_id}

    if use_curved_captions and clearance_map:
        worst_ov_sid, worst_ov_val = max(clearance_map.items(), key=lambda kv: kv[1]["p95_edge"])
        max_p95_edge = float(worst_ov_val["p95_edge"])
        g6 = {"pass": max_p95_edge <= 0.10, "max_p95_edge": round(max_p95_edge, 4), "worst_shot": worst_ov_sid}
    else:
        g6 = {"pass": True, "max_p95_edge": 0.0, "worst_shot": "N/A"}

    key_fs = [208, 209, 210, 211, 254, 255, 351, 352, 382, 398, 436, 470]
    strip = Image.new("RGB", (4 * 480, 3 * 270), (12, 14, 18))
    dr = ImageDraw.Draw(strip)
    for i, fidx in enumerate(key_fs):
        th = Image.fromarray(frames[min(n_frames - 1, fidx)].astype(np.uint8)).resize((480, 270), Image.Resampling.LANCZOS)
        x, y = (i % 4) * 480, (i // 4) * 270
        strip.paste(th, (x, y))
        dr.rectangle([x, y, x + 210, y + 26], fill=(12, 16, 24))
        dr.text((x + 8, y + 5), f"f{fidx:03d} ({fidx/24:.3f}s)", fill=(255, 225, 140))
    strip.save(p["v4"] / "key_transitions_strip.jpg", quality=92)

    report = {
        "episode": spec.META["ep_id"],
        "city": spec.META["city_display"],
        "all_pass": all(g["pass"] for g in (g1, g2, g3, g4, g5, g6)),
        "gate1_exact_ref_audio": g1,
        "gate2_33shot_frame_lock": g2,
        "gate3_zaht3_arc_lock": g3,
        "gate4_long_shot_motion": g4,
        "gate5_typography_wcag": g5,
        "gate6_zero_subtitle_overlap": g6,
    }
    (p["v4"] / "qa_gates.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False), flush=True)
    if not report["all_pass"]:
        raise RuntimeError(f"[AUDIT FAILED] {spec.META['ep_id']} did not pass all 6 hard QA gates!")
    return report


# ---------------- DOUYIN PACKAGING + REPORT ----------------
def get_clean_locked_frame(
    spec,
    sid: str,
    lock_map: dict,
    rows_by_id: dict,
    output_root: str | Path | None = None,
) -> np.ndarray:
    p = project_paths(spec, output_root=output_root)
    sh = rows_by_id[sid]
    src = p["proj"] / sh["src"]
    if sh["kind"] == "video":
        cap = cv.VideoCapture(str(src))
        fps_v = cap.get(cv.CAP_PROP_FPS) or 24.0
        n_v = int(cap.get(cv.CAP_PROP_FRAME_COUNT))
        idx = min(n_v - 1, int(round((sh.get("t_in", 0.15) + 0.35) * fps_v)))
        cap.set(cv.CAP_PROP_POS_FRAMES, idx)
        ok, bgr = cap.read()
        cap.release()
        assert ok, f"Failed to read {src}"
        raw = cv.cvtColor(bgr, cv.COLOR_BGR2RGB).astype(np.float32) / 255.0
    else:
        raw = cv.cvtColor(cv.imread(str(src)), cv.COLOR_BGR2RGB).astype(np.float32) / 255.0
    sol = lock_map[sid]["solve"]
    s = sol["scale"]
    ox, oy = sol["off"]
    M = np.float32([[s, 0.0, ox], [0.0, s, oy]])
    return grade_zaht3(warp_frame_clean_sky(raw, M, W, H), soften=False)


def cmd_douyin(spec, output_root: str | Path | None = None):
    p = project_paths(spec, output_root=output_root)
    meta = spec.META
    ep_id = meta["ep_id"]
    short = meta["short_cn"]
    fonts = resolve_project_fonts(p)
    font_reg = str(fonts["regular"])
    font_bold = str(fonts["bold"])
    out_dir = p["douyin"]
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. 16:9 bit-exact copy
    out_16x9 = out_dir / f"01_一眼故乡{ep_id}_{short}_20s33镜_横版16x9_抖音原画直传版.mp4"
    shutil.copy2(p["master_mp4"], out_16x9)
    print(f"[Douyin] {ep_id} 16:9 -> {out_16x9.name} ({out_16x9.stat().st_size / (1024*1024):.2f} MB)", flush=True)

    # 2. 9:16 uncropped cinema-frame vertical edition (1080x1920 @ 24fps)
    out_9x16 = out_dir / f"02_一眼故乡{ep_id}_{short}_20s33镜_竖版9x16_无裁切电影画框版.mp4"
    VW, VH, SLOT_W, SLOT_H, SLOT_Y0 = 1080, 1920, 1080, 608, 584
    SLOT_Y1 = SLOT_Y0 + SLOT_H

    cap = cv.VideoCapture(str(p["master_mp4"]))
    assert cap.isOpened()
    m_cn = render_text_master(meta["outro_cn"], font_reg, tracking_em=0.18)
    m_en = render_text_master(meta["outro_en"], font_reg, tracking_em=0.30)
    t1, t2, t3 = [t[0] for t in meta["act2_titles"]]
    m_sub = render_text_master(f"{t1}  ·  {t2}  ·  {t3}", font_reg, tracking_em=0.14)
    w_cn = width_for_height(m_cn, 46.0, 560)
    w_en = width_for_height(m_en, 18.0, 500)
    w_sub = width_for_height(m_sub, 24.0, 620)

    yy = np.arange(VH, dtype=np.float32)[:, None]
    dist = np.where(yy < SLOT_Y0, (SLOT_Y0 - yy) / 480.0, np.where(yy > SLOT_Y1, (yy - SLOT_Y1) / 520.0, 0.0))
    amb_env = (np.clip(1.0 - dist, 0.0, 1.0) ** 2 * 0.22)[:, :, None]
    base_bg = np.array([6.0 / 255.0, 9.0 / 255.0, 15.0 / 255.0], dtype=np.float32)[None, None, :]

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS),
        "-i", "pipe:0", "-i", str(p["audio_wav"]),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", "-shortest", str(out_9x16),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    preview_frames = {}
    k = 0
    hair = np.array([0.96, 0.95, 0.92], dtype=np.float32)
    while True:
        ok, bgr = cap.read()
        if not ok:
            break
        rgb = cv.cvtColor(bgr, cv.COLOR_BGR2RGB).astype(np.float32) / 255.0
        slot = cv.resize(rgb, (SLOT_W, SLOT_H), interpolation=cv.INTER_AREA)
        amb = cv.resize(cv.GaussianBlur(cv.resize(slot, (135, 240), interpolation=cv.INTER_AREA), (31, 31), 14.0), (VW, VH))
        canvas = base_bg * (1.0 - amb_env) + amb * amb_env
        canvas[SLOT_Y0:SLOT_Y1, 0:VW] = slot
        fade = 1.0 if k < 472 else 0.5 * (1.0 + math.cos(math.pi * (k - 472 + 1) / 8.0))
        canvas[SLOT_Y0 - 1:SLOT_Y0, :] = canvas[SLOT_Y0 - 1:SLOT_Y0, :] * (1.0 - 0.14 * fade) + hair * (0.14 * fade)
        canvas[SLOT_Y1:SLOT_Y1 + 1, :] = canvas[SLOT_Y1:SLOT_Y1 + 1, :] * (1.0 - 0.14 * fade) + hair * (0.14 * fade)
        composite_text_any(canvas, m_cn, w_cn, cx=VW * 0.5, cy=448.0, rgb=(0.957, 0.941, 0.910), opacity=0.88 * fade)
        composite_text_any(canvas, m_en, w_en, cx=VW * 0.5, cy=514.0, rgb=(0.86, 0.83, 0.78), opacity=0.54 * fade)
        composite_text_any(canvas, m_sub, w_sub, cx=VW * 0.5, cy=1272.0, rgb=(0.86, 0.82, 0.76), opacity=0.64 * fade)
        if k >= 472:
            canvas = canvas * fade
        u8 = np.clip(np.rint(canvas * 255.0), 0, 255).astype(np.uint8)
        proc.stdin.write(u8.tobytes())
        if k in (50, 215, 420):
            preview_frames[k] = u8.copy()
        k += 1
    cap.release()
    proc.stdin.close()
    assert proc.wait() == 0 and k == 480

    strip = Image.new("RGB", (3 * 360, 640), (10, 12, 16))
    dr = ImageDraw.Draw(strip)
    for idx, fk in enumerate((50, 215, 420)):
        strip.paste(Image.fromarray(preview_frames[fk]).resize((360, 640), Image.Resampling.LANCZOS), (idx * 360, 0))
        x0 = idx * 360
        dr.line([(x0, int(640 * 210 / 1920)), (x0 + 360, int(640 * 210 / 1920))], fill=(0, 220, 120), width=1)
        dr.line([(x0, int(640 * 1480 / 1920)), (x0 + 360, int(640 * 1480 / 1920))], fill=(0, 220, 120), width=1)
        dr.rectangle([x0, 0, x0 + 165, 24], fill=(12, 16, 24))
        dr.text((x0 + 8, 5), f"9:16 f{fk:03d} ({fk/24:.2f}s)", fill=(255, 230, 140))
    strip.save(p["v4"] / "_qa_douyin_9x16_preview.jpg", quality=92)
    print(f"[Douyin] {ep_id} 9:16 -> {out_9x16.name} ({out_9x16.stat().st_size / (1024*1024):.2f} MB)", flush=True)

    # 3. 4 Unified Oriental Poetic Brush-Calligraphy Covers + 3-panel backup
    from engine import build_unified_poetic_covers as upc

    lock_map = json.loads((p["v4"] / "lock_v4.json").read_text(encoding="utf-8"))["shots"]
    rows_by_id = {r["id"]: r for r in build_schedule(spec)}
    f_s06 = get_clean_locked_frame(spec, "s06", lock_map, rows_by_id, output_root=output_root)
    f_s08 = get_clean_locked_frame(spec, "s08", lock_map, rows_by_id, output_root=output_root)
    f_s32 = get_clean_locked_frame(spec, "s32", lock_map, rows_by_id, output_root=output_root)

    hero_sid = meta.get("cover_shot", "s32")
    hero_16x9 = upc.grade_bright_poetic(get_clean_locked_frame(spec, hero_sid, lock_map, rows_by_id, output_root=output_root))
    ep_poetic = {
        "ep": ep_id,
        "title": meta.get("cover_title", meta["city_display"]),
        "seal": meta.get("cover_seal", short[:2]),
        "verse": meta.get("cover_verse", f"{t1}  ·  {t2}"),
    }

    bg_16x9 = hero_16x9.copy()
    bg_4x3 = bg_16x9[:, 240:1680, :].copy()
    bg_3x4 = upc.build_bright_vertical_from_16x9(bg_16x9, 1080, 1440)
    bg_9x16 = upc.build_bright_vertical_from_16x9(bg_16x9, 1080, 1920)

    c1 = upc.apply_poetic_typography(bg_16x9, ep_poetic, "16x9")
    c2 = upc.apply_poetic_typography(bg_4x3, ep_poetic, "4x3")
    c3 = upc.apply_poetic_typography(bg_3x4, ep_poetic, "3x4")
    c4 = upc.apply_poetic_typography(bg_9x16, ep_poetic, "9x16")

    saved_covers = []
    p1 = out_dir / "cover_01_横版16x9_诗意书法统一主封面.jpg"
    p2 = out_dir / "cover_02_横版4x3_诗意书法防裁切封面.jpg"
    p3 = out_dir / "cover_03_主页竖版3x4_诗意书法统一封面.jpg"
    p4 = out_dir / "cover_04_竖版9x16_诗意书法满屏竖屏封面.jpg"
    for arr, path, lbl in [
        (c1, p1, "cover_01 (16:9 诗意书法)"),
        (c2, p2, "cover_02 (4:3 诗意书法)"),
        (c3, p3, "cover_03 (3:4 诗意书法)"),
        (c4, p4, "cover_04 (9:16 诗意书法)"),
    ]:
        Image.fromarray(np.clip(np.rint(arr * 255.0), 0, 255).astype(np.uint8)).save(path, quality=96)
        saved_covers.append((lbl, path))

    def crop_band(fr_1080: np.ndarray, out_w: int = 1080, out_h: int = 476, y_shift: float = 0.0) -> np.ndarray:
        crop_w = 1580
        crop_h = int(round(crop_w * out_h / float(out_w)))
        x0 = (1920 - crop_w) // 2
        y0 = max(0, min(1080 - crop_h, int(round(545.4 - crop_h * 0.505 + y_shift))))
        return cv.resize(fr_1080[y0:y0 + crop_h, x0:x0 + crop_w], (out_w, out_h), interpolation=cv.INTER_AREA)

    c5 = np.full((1440, 1080, 3), 0.03, dtype=np.float32)
    c5[0:476, :] = crop_band(f_s08, 1080, 476, y_shift=-10.0)
    c5[481:959, :] = crop_band(f_s06, 1080, 478, y_shift=-115.0)
    c5[964:1440, :] = crop_band(f_s32, 1080, 476, y_shift=15.0)
    m_c5_t = render_text_master(meta["cover_hook_spaced"], font_bold, tracking_em=0.14)
    m_c5_s = render_text_master(f"20 秒 33 镜 · 一眼故乡 {ep_id}", font_reg, tracking_em=0.10)
    composite_text_any(c5, m_c5_t, width_for_height(m_c5_t, 56.0, 740), cx=540.0, cy=528.0, rgb=(0.985, 0.960, 0.900), opacity=0.98, shadow=True, blur_sh=8.0)
    composite_text_any(c5, m_c5_s, width_for_height(m_c5_s, 24.0, 560), cx=540.0, cy=588.0, rgb=(0.94, 0.88, 0.76), opacity=0.90, shadow=True, blur_sh=6.0)
    p5 = out_dir / "cover_05_备选3x4_三联锁弧拼图版.jpg"
    Image.fromarray(np.clip(np.rint(c5 * 255.0), 0, 255).astype(np.uint8)).save(p5, quality=96)

    sheet = Image.new("RGB", (1440, 1080), (14, 17, 22))
    dr = ImageDraw.Draw(sheet)
    lbl_font = ImageFont.truetype(str(fonts["kai"]), 16)
    boxes = [(0, 0, 720, 540), (720, 0, 720, 540), (0, 540, 720, 540), (720, 540, 720, 540)]
    for (label, path), (bx, by, bw, bh) in zip(saved_covers, boxes):
        im = Image.open(path).convert("RGB")
        im.thumbnail((bw - 24, bh - 44), Image.Resampling.LANCZOS)
        sheet.paste(im, (bx + (bw - im.width) // 2, by + 34 + (bh - 44 - im.height) // 2))
        dr.rectangle([bx + 8, by + 6, bx + bw - 8, by + 30], fill=(22, 26, 36))
        dr.text((bx + 16, by + 9), f"{label} ({im.size})", font=lbl_font, fill=(255, 228, 150))
    sheet.save(p["v4"] / "_qa_douyin_covers_preview.jpg", quality=92)

    # 4. Douyin Copy Guide + Production QA Report
    rows = build_schedule(spec)
    quiz_list = "｜".join([f"{i+1:02d}{r['short_label']}" for i, r in enumerate(rows[:32])])
    tags = meta["douyin_tags"]
    ep_num_str = str(int(ep_id.replace("EP", ""))) if ep_id.startswith("EP") and ep_id[2:].isdigit() else ep_id
    ep_cn_label = meta.get("ep_cn_label", f"第{ep_num_str}集")
    default_title = f"一眼故乡·第{ep_num_str}集｜{meta.get('title_city_6char', short)}，20秒33镜你能认出几处？"
    douyin_title = meta.get("douyin_title", default_title)
    copy_md = f"""# 《一眼故乡 · 20秒33镜》{ep_id} {meta['city_display']} — 抖音发布文案、话题标签与置顶互动指南

## 1. 推荐发布组合
- **主推横版原画直传（PC 端创作者平台上传，自动开启「全屏看」）**：
  - 视频：`{out_16x9.name}`（`1920×1080 / 24fps / 20.000s / 48kHz 立体声`）
  - 主页 3:4 诗意书法统一封面：`cover_03_主页竖版3x4_诗意书法统一封面.jpg`
  - 横版 16:9 诗意书法主封面：`cover_01_横版16x9_诗意书法统一主封面.jpg`｜防裁切 4:3：`cover_02_横版4x3_诗意书法防裁切封面.jpg`
- **竖屏无裁切电影画框版**：
  - 视频：`{out_9x16.name}`（`1080×1920 / 24fps / 20.000s`）｜封面：`cover_04_竖版9x16_诗意书法满屏竖屏封面.jpg`

---

## 2. 抖音作品标题与发布正文（统一方案 A · 直接复制直发）

### 抖音作品标题（填入 30 字标题栏，{len(douyin_title)} 字）
```text
{douyin_title}
```

### 抖音作品描述 / 正文（统一方案 A）
```text
【一眼故乡 · {ep_cn_label}｜{meta['city_display']}】
用一条锁死在画面 50.5% 的丝滑圆弧，在 20 秒里穿过{meta['city_display']} 33 处{meta.get('copy_scene_noun', '名胜古迹与烟火瞬间')}。
{meta['copy_highlight']}
{short}人能一口气认出多少处？下期《一眼故乡》拍你的家乡，评论区打地名，点赞最高先拍！
（AI 风格化创作，非实拍｜致敬 Claude Opus 5.5，锁弧参考开源项目 zahT3/china）
{tags}
```

---

## 3. 必发「置顶神评论」（发布后 1 分钟内发出）
> 🎯 33 镜「老{short}人」终极考卷！能认出超过 20 处的绝对是真·本地土著👇
> {quiz_list}
>
> 👇 **下一站你想看哪座家乡？（评论区打城市名，最高赞直接安排开拍！）**
"""
    (out_dir / "03_抖音发布文案_话题标签与置顶互动指南.md").write_text(copy_md, encoding="utf-8")

    qa = json.loads((p["v4"] / "qa_gates.json").read_text(encoding="utf-8"))
    g1, g2, g3, g4, g5 = qa["gate1_exact_ref_audio"], qa["gate2_33shot_frame_lock"], qa["gate3_zaht3_arc_lock"], qa["gate4_long_shot_motion"], qa["gate5_typography_wcag"]
    g6 = qa.get("gate6_zero_subtitle_overlap", {"pass": True, "max_p95_edge": 0.0, "worst_shot": "N/A"})
    max_z = max(s["near_zero_steps"] for s in g4["long_shots"])
    rep_md = f"""# 《一眼故乡 · 20秒33镜》{ep_id} {meta['city_display']} — 零成本制作与验收报告

> **系列名称**：《一眼故乡 · 20秒33镜》（{ep_id} · {meta['city_display']}）
> **外部 API 实际产生费用**：**`¥0.00`**（订阅免费配额 / 本地 ComfyUI 零成本管线）

## 一、交付物清单
- **电影原画母片（`1920×1080 / 24fps / 480f / 20.000s`）**：`renders/{p['master_mp4'].name}`（`{p['master_mp4'].stat().st_size / (1024*1024):.2f} MB`）
- **抖音横版 16:9 原画直传版**：`douyin_publish/{out_16x9.name}`（`{out_16x9.stat().st_size / (1024*1024):.2f} MB`）
- **抖音竖版 9:16 无裁切电影画框版**：`douyin_publish/{out_9x16.name}`（`{out_9x16.stat().st_size / (1024*1024):.2f} MB`）
- **4 张统一明亮诗意书法封面（+ 1 张三联备选）**：`cover_01` ~ `cover_05`
- **发布文案与置顶考卷**：`douyin_publish/03_抖音发布文案_话题标签与置顶互动指南.md`

## 二、6 道硬门禁自动化质检（`all_pass = {qa['all_pass']}`）
| 门禁 | 实测结果 | 状态 |
| :--- | :--- | :---: |
| Gate 1：原声音画 0ms 对齐 | `corr = {g1['corr_vs_ref']}`，`lag = {g1['lag_ms']} ms`，`{g1['duration_s']}s` | **{'PASS' if g1['pass'] else 'FAIL'}** |
| Gate 2：33 镜逐帧硬切 | `{g2['total_frames']}f`，`{g2['cuts_checked']}` 处硬切，`max_err = {g2['max_cut_frame_err']}` | **{'PASS' if g2['pass'] else 'FAIL'}** |
| Gate 3：CIE-Lab 锁弧精度 | `median Y = {g3['median_locked_y_pct']}%`，`IQR = {g3['iqr_locked_y_pct']}%` | **{'PASS' if g3['pass'] else 'FAIL'}** |
| Gate 4：9 大长镜头流畅度 | 全部 9 段长镜最大零变动步数 `max near_zero_steps = {max_z}` | **{'PASS' if g4['pass'] else 'FAIL'}** |
| Gate 5：双语与两段片尾 WCAG 对比度 | `min_wcag = {g5['min_wcag']}`（最严苛帧 `{g5['worst_frame']}`） | **{'PASS' if g5['pass'] else 'FAIL'}** |
| Gate 6：33 镜字幕零遮挡硬门禁 | `max_p95_edge = {g6['max_p95_edge']}`（阈值 `<= 0.10`，最接近镜 `{g6['worst_shot']}`） | **{'PASS' if g6['pass'] else 'FAIL'}** |
"""
    (p["proj"] / f"01_一眼故乡{ep_id}_{short}_20秒33镜_零成本制作与验收报告.md").write_text(rep_md, encoding="utf-8")
    print(f"[Douyin] {ep_id} ALL covers, copy guide & report COMPLETE!", flush=True)


def main():
    ap = argparse.ArgumentParser(description="Portable Zero-Cost V5 Batch Production Engine for City Arc Film (20s / 33 Shots)")
    ap.add_argument("--ep", nargs="+", choices=list(EPISODE_MODULES.keys()), help="Built-in example episode key(s): ep07..ep18")
    ap.add_argument("--spec", nargs="+", help="Path(s) to custom V5 city spec Python file(s)")
    ap.add_argument("--all", action="store_true", help="Run across all built-in example episodes")
    ap.add_argument("--output-dir", help="Override root output directory (default: ./output or $CITY_ARC_OUTPUT_DIR)")
    ap.add_argument("--audio", help="Override 20.000s master reference WAV file")
    ap.add_argument("--comfy-url", help="Override ComfyUI URL (default: $COMFYUI_URL or http://127.0.0.1:8188)")
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--conform-plates", action="store_true")
    ap.add_argument("--map-json", help="JSON mapping {s01: '/path/to/img.jpg', ...} for --conform-plates")
    ap.add_argument("--gen-plates-comfy", action="store_true")
    ap.add_argument("--gen-videos", action="store_true")
    ap.add_argument("--shots", nargs="*", default=[], help="Optional subset of shot IDs for --gen-plates-comfy / --gen-videos")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--lock", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--audit", action="store_true")
    ap.add_argument("--douyin", action="store_true")
    args = ap.parse_args()

    specs: list[ModuleType] = []
    if args.all:
        specs.extend(load_spec(ep) for ep in EPISODE_MODULES.keys())
    if args.ep:
        specs.extend(load_spec(ep) for ep in args.ep)
    if args.spec:
        specs.extend(load_spec_from_file(sp) for sp in args.spec)

    if not specs:
        ap.error("Specify --ep <ep07..ep18>, --spec <path/to/city.py>, or --all")

    for spec in specs:
        if args.init:
            cmd_init(spec, output_root=args.output_dir, audio_override=args.audio)
        if args.conform_plates:
            cmd_conform_plates(spec, args.map_json, output_root=args.output_dir)
        if args.gen_plates_comfy:
            cmd_gen_plates_comfy(spec, args.shots, force=args.force, seed_offset=args.seed_offset, output_root=args.output_dir, comfy_url=args.comfy_url)
        if args.gen_videos:
            cmd_gen_videos(spec, args.shots, force=args.force, seed_offset=args.seed_offset, output_root=args.output_dir, comfy_url=args.comfy_url)
        if args.lock:
            cmd_lock(spec, output_root=args.output_dir)
        if args.render:
            cmd_render(spec, output_root=args.output_dir)
        if args.audit:
            cmd_audit(spec, output_root=args.output_dir)
        if args.douyin:
            cmd_douyin(spec, output_root=args.output_dir)


if __name__ == "__main__":
    main()
