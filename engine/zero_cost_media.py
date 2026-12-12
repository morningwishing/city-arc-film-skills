# -*- coding: utf-8 -*-
"""Portable Zero-Cost Media Engine (Subscription Free Quota First + Local ComfyUI GPU Fallback).

Design Policy:
  1. Image Generation Priority (Zero Marginal Cost):
     - Tier 1: AI coding/creative subscription built-in image tools (e.g., Gemini Ultra /
       Nano Banana, Codex built-in `image_gen`, Google Flow). Scripts stage a manifest
       for missing images and conform outputs cleanly to 16:9 (1920x1080) or 9:16 (1080x1920)
       without aspect distortion.
     - Tier 2: Local or LAN ComfyUI server (configurable via `COMFYUI_URL`, default
       `http://127.0.0.1:8188`) running open-weights models such as `Qwen-Image 2.1`,
       `Z-Image Turbo`, or `FLUX`.
  2. Video Generation Priority (Zero Marginal Cost):
     - Tier 1: Included subscription video credits (e.g., Google Flow Veo 3.1) or local footage.
     - Tier 2: Local ComfyUI I2V (`Wan 2.2 14B Q8_0` / `LTX-2.3` / `MiniMax-H3`) at 544p-720p
       followed by local FFmpeg motion interpolation + Lanczos upscale to 1080p @ 24fps.
  3. Paid Third-Party APIs:
     - Locked off by default via hard circuit breaker (`check_paid_api_guard`).
     - Requires explicit `allow_paid=True` AND `ALLOW_PAID_MEDIA_API=1`.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import platform
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
import uuid
from functools import lru_cache
from pathlib import Path
from typing import Any

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent


def get_comfy_url(override: str | None = None) -> str:
    raw = override or os.environ.get("COMFYUI_URL") or os.environ.get("COMFYUI_HOST") or "http://127.0.0.1:8188"
    return raw.strip().rstrip("/")


def get_comfy_root() -> Path | None:
    raw = os.environ.get("COMFYUI_ROOT", "").strip()
    if not raw:
        return None
    p = Path(raw).expanduser()
    return p if p.exists() else None


class PaidApiBlockedError(RuntimeError):
    """Raised whenever a script tries to invoke a paid third-party media API without explicit override."""


def check_paid_api_guard(allow_paid: bool = False, provider_name: str = "paid third-party media API") -> None:
    """Hard circuit breaker preventing accidental paid API billing."""
    env_ok = os.environ.get("ALLOW_PAID_MEDIA_API", "").strip() == "1"
    cfg_disabled = False
    cfg_env = os.environ.get("PAID_MEDIA_CONFIG_PATH", "").strip()
    if cfg_env:
        cfg_path = Path(cfg_env).expanduser()
        if cfg_path.exists():
            try:
                cfg = json.loads(cfg_path.read_text(encoding="utf-8-sig"))
                cfg_disabled = bool(cfg.get("disabled", False))
            except Exception:
                cfg_disabled = True

    if not allow_paid or not env_ok or cfg_disabled:
        reasons = []
        if not allow_paid:
            reasons.append("missing --allow-paid-api flag")
        if not env_ok:
            reasons.append("missing ALLOW_PAID_MEDIA_API=1 env var")
        if cfg_disabled:
            reasons.append("PAID_MEDIA_CONFIG_PATH has disabled=true")
        raise PaidApiBlockedError(
            f"[ZERO-COST POLICY BLOCK] Refused paid call to {provider_name} ({'; '.join(reasons)}). "
            "Use your subscription built-in image/video tools or local ComfyUI (`COMFYUI_URL`) instead."
        )


def conform_aspect_image(
    src_path: str | Path,
    dst_path: str | Path,
    target_w: int = 1920,
    target_h: int = 1080,
) -> dict[str, Any]:
    """Conform any generated image to exact target resolution without aspect distortion."""
    src = Path(src_path)
    dst = Path(dst_path)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGB")
    w, h = im.size
    target_ratio = target_w / float(target_h)
    cur_ratio = w / float(h)
    if abs(cur_ratio - target_ratio) / target_ratio < 0.04:
        out_im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    elif cur_ratio > target_ratio:
        new_w = int(round(h * target_ratio))
        x0 = max(0, (w - new_w) // 2)
        out_im = im.crop((x0, 0, x0 + new_w, h)).resize((target_w, target_h), Image.Resampling.LANCZOS)
    else:
        new_h = int(round(w / target_ratio))
        y0 = max(0, (h - new_h) // 2)
        out_im = im.crop((0, y0, w, y0 + new_h)).resize((target_w, target_h), Image.Resampling.LANCZOS)
    out_im.save(dst, format="PNG", optimize=True)
    return {
        "src": str(src),
        "dst": str(dst),
        "raw_size": [w, h],
        "out_size": [target_w, target_h],
        "bytes": dst.stat().st_size,
    }


def export_agent_image_manifest(
    prompts: dict[str, str],
    out_dir: str | Path,
    manifest_path: str | Path,
    target_w: int = 1920,
    target_h: int = 1080,
    filename_pattern: str = "{key}.png",
) -> dict[str, Any]:
    """Check existing/staged images, conform any `_raw` agent outputs, and write a zero-cost manifest."""
    out_p = Path(out_dir)
    out_p.mkdir(parents=True, exist_ok=True)
    man_p = Path(manifest_path)
    man_p.parent.mkdir(parents=True, exist_ok=True)

    cached, conformed, pending = [], [], []
    for key, prompt in prompts.items():
        k_str = str(key)
        dst = out_p / filename_pattern.format(key=k_str)
        if dst.exists() and dst.stat().st_size > 20_000:
            cached.append({"key": k_str, "path": str(dst), "bytes": dst.stat().st_size})
            continue
        staged = None
        for ext in (".png", ".jpg", ".jpeg", ".webp"):
            cand = dst.with_name(f"{dst.stem}_raw{ext}")
            if cand.exists() and cand.stat().st_size > 10_000:
                staged = cand
                break
        if staged is not None:
            info = conform_aspect_image(staged, dst, target_w=target_w, target_h=target_h)
            conformed.append({"key": k_str, **info})
        else:
            pending.append({
                "key": k_str,
                "target_path": str(dst),
                "raw_stage_path": str(dst.with_name(f"{dst.stem}_raw.png")),
                "target_resolution": f"{target_w}x{target_h}",
                "prompt": prompt,
            })

    manifest = {
        "policy": "zero-cost-first",
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "recommended_providers": [
            "1. Agent built-in subscription image tool (Antigravity image-generator / Codex image_gen / Google Flow)",
            f"2. Local or LAN ComfyUI server ({get_comfy_url()}) with open-weights models",
        ],
        "paid_api_blocked": True,
        "summary": {
            "total": len(prompts),
            "cached": len(cached),
            "conformed": len(conformed),
            "pending": len(pending),
        },
        "pending_items": pending,
        "cached_items": cached,
        "conformed_items": conformed,
    }
    man_p.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def _find_comfy_python_and_main(comfy_root: Path) -> tuple[Path | None, Path | None]:
    main_candidates = [
        comfy_root / "ComfyUI" / "main.py",
        comfy_root / "main.py",
    ]
    py_candidates = [
        comfy_root / "python_embeded" / "python.exe",
        comfy_root / "venv" / "Scripts" / "python.exe",
        comfy_root / "venv" / "bin" / "python",
        comfy_root / ".venv" / "bin" / "python",
        Path(sys.executable),
    ]
    main_p = next((p for p in main_candidates if p.exists()), None)
    py_p = next((p for p in py_candidates if p.exists()), None)
    return py_p, main_p


def probe_local_comfyui(comfy_url: str | None = None) -> dict[str, Any]:
    """Inspect local GPU, ComfyUI HTTP status, and optional local model inventory."""
    url = get_comfy_url(comfy_url)
    root = get_comfy_root()
    gpu_info = "unavailable"
    try:
        gpu_info = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"],
            timeout=5,
        ).decode("utf-8", errors="replace").strip()
    except Exception:
        pass

    server_online = False
    try:
        with urllib.request.urlopen(url + "/system_stats", timeout=2) as r:
            server_online = (r.status == 200)
    except Exception:
        server_online = False

    models_dir = None
    if root:
        for cand in (root / "ComfyUI" / "models", root / "models"):
            if cand.exists():
                models_dir = cand
                break

    def find_models(subdir: str, keywords: tuple[str, ...]) -> list[str]:
        if models_dir is None:
            return []
        p = models_dir / subdir
        if not p.exists():
            return []
        hits = []
        for f in sorted(p.rglob("*")):
            if f.is_file() and any(kw in f.name.lower() for kw in keywords):
                hits.append(f.name)
        return hits

    py_p, main_p = _find_comfy_python_and_main(root) if root else (None, None)
    return {
        "os": platform.system(),
        "gpu": gpu_info,
        "comfy_root": str(root) if root else None,
        "comfy_autostart_ready": bool(py_p and main_p),
        "server_url": url,
        "server_online": server_online,
        "local_image_models": {
            "qwen_image": find_models("diffusion_models", ("qwen_image",)) + find_models("unet", ("qwen_image", "qwen-image")),
            "z_image": find_models("unet", ("z_image",)) + find_models("checkpoints", ("z_image",)),
            "flux": find_models("checkpoints", ("flux",)) + find_models("unet", ("flux",)),
        },
        "local_video_models": {
            "wan_2_2": find_models("unet", ("wan2.2",)) + find_models("checkpoints", ("wan2.2",)),
            "ltx_2_3": find_models("diffusion_models", ("ltx-2.3",)),
            "minimax_h3": find_models("diffusion_models", ("minimax-h3",)),
        },
    }


def ensure_comfyui_server(
    auto_start: bool = False,
    wait_seconds: int = 90,
    comfy_url: str | None = None,
) -> bool:
    """Verify ComfyUI is reachable at `COMFYUI_URL`; optionally auto-start if `COMFYUI_ROOT` is set."""
    url = get_comfy_url(comfy_url)
    try:
        with urllib.request.urlopen(url + "/system_stats", timeout=2) as r:
            if r.status == 200:
                return True
    except Exception:
        pass

    if not auto_start:
        return False

    root = get_comfy_root()
    if root is None:
        return False
    py_p, main_p = _find_comfy_python_and_main(root)
    if not (py_p and main_p):
        return False

    env = os.environ.copy()
    env["NO_ALBUMENTATIONS_UPDATE"] = "1"
    extra_flags = os.environ.get("COMFYUI_EXTRA_ARGS", "").split()
    cmd = [str(py_p), "-s", str(main_p)] + extra_flags
    subprocess.Popen(
        cmd,
        cwd=str(root),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    deadline = time.time() + wait_seconds
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url + "/system_stats", timeout=2) as r:
                if r.status == 200:
                    return True
        except Exception:
            time.sleep(2)
    return False


def comfy_free_vram(comfy_url: str | None = None) -> None:
    """Request ComfyUI to unload cached models and free VRAM cleanly between model families."""
    url = get_comfy_url(comfy_url)
    try:
        data = json.dumps({"unload_models": True, "free_memory": True}).encode("utf-8")
        req = urllib.request.Request(
            url + "/free",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            resp.read()
        time.sleep(2.0)
        print("[ComfyUI] Freed VRAM & unloaded cached models cleanly.", flush=True)
    except Exception as e:
        print(f"[ComfyUI] /free skipped ({e})", flush=True)


def upload_comfy_image(
    src_path: str | Path,
    target_name: str,
    comfy_url: str | None = None,
) -> str:
    """Upload a local PNG/JPG image to ComfyUI via HTTP `/upload/image` (works across OS & LAN)."""
    src = Path(src_path)
    url = get_comfy_url(comfy_url)
    boundary = f"----CityArcBoundary{uuid.uuid4().hex}"
    mime = mimetypes.guess_type(target_name)[0] or "image/png"
    img_bytes = src.read_bytes()

    body = bytearray()
    body.extend(f"--{boundary}\r\n".encode("utf-8"))
    body.extend(f'Content-Disposition: form-data; name="image"; filename="{target_name}"\r\n'.encode("utf-8"))
    body.extend(f"Content-Type: {mime}\r\n\r\n".encode("utf-8"))
    body.extend(img_bytes)
    body.extend(b"\r\n")
    for field_name, field_val in (("type", "input"), ("overwrite", "true")):
        body.extend(f"--{boundary}\r\n".encode("utf-8"))
        body.extend(f'Content-Disposition: form-data; name="{field_name}"\r\n\r\n{field_val}\r\n'.encode("utf-8"))
    body.extend(f"--{boundary}--\r\n".encode("utf-8"))

    req = urllib.request.Request(
        url + "/upload/image",
        data=bytes(body),
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            sub = payload.get("subfolder", "")
            name = payload.get("name", target_name)
            return f"{sub}/{name}" if sub else name
    except Exception:
        # Optional local disk fallback if COMFYUI_ROOT is configured
        root = get_comfy_root()
        if root:
            for inp in (root / "ComfyUI" / "input", root / "input"):
                if inp.exists():
                    import shutil
                    shutil.copy2(src, inp / target_name)
                    return target_name
        raise


@lru_cache(maxsize=64)
def _fetch_comfy_object_info(comfy_url: str, node_class: str) -> dict[str, Any]:
    try:
        with urllib.request.urlopen(f"{comfy_url}/object_info/{urllib.parse.quote(node_class)}", timeout=5) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception:
        return {}


def resolve_comfy_model_input(
    node_class: str,
    field_name: str,
    preferred: str,
    keyword: str,
    comfy_url: str | None = None,
) -> str:
    """Resolve exact model filename from ComfyUI `/object_info` (handles `/` vs `\\` & subfolder layout)."""
    url = get_comfy_url(comfy_url)
    info = _fetch_comfy_object_info(url, node_class)
    try:
        choices = info[node_class]["input"]["required"][field_name][0]
        if isinstance(choices, list):
            if preferred in choices:
                return preferred
            norm_pref = preferred.replace("\\", "/").lower()
            for c in choices:
                if str(c).replace("\\", "/").lower() == norm_pref:
                    return str(c)
            kw_low = keyword.lower()
            for c in choices:
                if kw_low in str(c).lower():
                    return str(c)
    except Exception:
        pass
    return preferred


def submit_comfy_workflow(
    workflow: dict[str, Any],
    out_dir: str | Path,
    tag: str,
    timeout: int = 1800,
    names: dict[str, str] | None = None,
    comfy_url: str | None = None,
) -> list[str]:
    """Submit a ComfyUI API-format workflow and download all produced files."""
    url = get_comfy_url(comfy_url)
    client_id = str(uuid.uuid4())
    req = urllib.request.Request(
        url + "/prompt",
        data=json.dumps({"prompt": workflow, "client_id": client_id}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.loads(r.read())
    if res.get("node_errors"):
        raise RuntimeError(json.dumps(res["node_errors"], ensure_ascii=False))
    pid = res["prompt_id"]
    t0 = time.time()
    while True:
        with urllib.request.urlopen(url + "/history/" + pid, timeout=30) as r:
            h = json.loads(r.read())
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("status_str") == "error":
                msgs = [m for m in st.get("messages", []) if m[0] == "execution_error"]
                raise RuntimeError(json.dumps(msgs, ensure_ascii=False)[:3000])
            if st.get("completed"):
                break
        if time.time() - t0 > timeout:
            raise TimeoutError(f"ComfyUI job timed out: {tag}")
        time.sleep(3)

    out_p = Path(out_dir)
    out_p.mkdir(parents=True, exist_ok=True)
    files: list[str] = []
    for nid, node_out in h[pid]["outputs"].items():
        suffix_override = names.get(nid) if names else None
        for key in ("images", "videos", "gifs", "animated", "audio"):
            entries = node_out.get(key, [])
            if not isinstance(entries, list):
                continue
            for f in entries:
                if not isinstance(f, dict) or "filename" not in f:
                    continue
                q = urllib.parse.urlencode({
                    "filename": f["filename"],
                    "subfolder": f.get("subfolder", ""),
                    "type": f.get("type", "output"),
                })
                ext = os.path.splitext(f["filename"])[1]
                if suffix_override is not None:
                    dst = out_p / f"{tag}{suffix_override}{ext}"
                else:
                    dst = out_p / (f"{tag}_{len(files)}{ext}" if files else f"{tag}{ext}")
                urllib.request.urlretrieve(url + "/view?" + q, str(dst))
                files.append(str(dst))
    return files


def upscale_video_to_1080p_ffmpeg(
    src_mp4: str | Path,
    dst_mp4: str | Path,
    width: int = 1920,
    height: int = 1080,
    fps: int = 24,
) -> Path:
    """Conform/upscale a local 544p-720p I2V clip to crisp 1080p H.264 CRF 13 using FFmpeg Lanczos."""
    src = Path(src_mp4)
    dst = Path(dst_mp4)
    dst.parent.mkdir(parents=True, exist_ok=True)
    vf = (
        f"scale={width}:{height}:flags=lanczos:force_original_aspect_ratio=increase,"
        f"crop={width}:{height},unsharp=3:3:0.35:3:3:0.0,fps={fps}"
    )
    cmd = [
        "ffmpeg", "-y", "-v", "error", "-i", str(src),
        "-vf", vf, "-c:v", "libx264", "-crf", "13", "-preset", "slow",
        "-pix_fmt", "yuv420p", "-an", str(dst),
    ]
    subprocess.run(cmd, check=True)
    return dst


def _candidate_font_dirs(assets_dir: Path | None = None) -> list[Path]:
    dirs: list[Path] = []
    if assets_dir:
        dirs.append(Path(assets_dir) / "fonts")
    dirs.append(REPO_ROOT / "assets" / "fonts")
    home = Path.home()
    sys_name = platform.system().lower()
    if "windows" in sys_name:
        dirs.extend([
            home / "AppData" / "Local" / "Microsoft" / "Windows" / "Fonts",
            Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts",
        ])
    elif "darwin" in sys_name:
        dirs.extend([home / "Library" / "Fonts", Path("/Library/Fonts"), Path("/System/Library/Fonts")])
    else:
        dirs.extend([home / ".local" / "share" / "fonts", Path("/usr/share/fonts"), Path("/usr/local/share/fonts")])
    return [d for d in dirs if d.exists()]


def _find_font(patterns: list[str], search_dirs: list[Path], env_key: str) -> Path | None:
    env_val = os.environ.get(env_key, "").strip()
    if env_val:
        p = Path(env_val).expanduser()
        if p.exists():
            return p
    for d in search_dirs:
        for pat in patterns:
            for hit in sorted(d.glob(pat)):
                if hit.is_file():
                    return hit
            # Shallow 1-level subdir search (common on Linux `/usr/share/fonts/opentype/...`)
            for hit in sorted(d.glob(f"*/{pat}")):
                if hit.is_file():
                    return hit
    return None


def resolve_font_paths(assets_dir: Path | None = None) -> dict[str, Path]:
    """Resolve cross-platform CJK serif, regular, kai, light, and brush calligraphy fonts with clean fallbacks."""
    search_dirs = _candidate_font_dirs(assets_dir)

    bold = _find_font(
        [
            "NotoSerifSC-Bold.otf", "NotoSerifSC-Bold.ttf",
            "SourceHanSerifCN-Bold.otf", "SourceHanSerifSC-Bold.otf",
            "NotoSerifCJKsc-Bold.otf", "simhei.ttf", "msyhbd.ttc",
        ],
        search_dirs,
        "CITY_ARC_FONT_BOLD",
    )
    regular = _find_font(
        [
            "NotoSerifSC-Regular.otf", "NotoSerifSC-Regular.ttf",
            "SourceHanSerifCN-Regular.otf", "SourceHanSerifSC-Regular.otf",
            "NotoSerifCJKsc-Regular.otf", "simsun.ttc", "msyh.ttc",
        ],
        search_dirs,
        "CITY_ARC_FONT_REGULAR",
    ) or bold
    bold = bold or regular

    light = _find_font(
        [
            "SourceHanSerifCN-Light.otf", "NotoSerifSC-Light.otf",
            "SourceHanSerifSC-Light.otf", "NotoSerifSC-Regular.otf",
        ],
        search_dirs,
        "CITY_ARC_FONT_LIGHT",
    ) or regular

    kai = _find_font(
        [
            "LXGWWenKai-Medium.ttf", "LXGWWenKai-Regular.ttf",
            "simkai.ttf", "STKAITI.TTF", "Kaiti.ttc",
        ],
        search_dirs,
        "CITY_ARC_FONT_KAI",
    ) or regular

    brush = _find_font(
        [
            "HongleiBanshu*.ttf", "HongleiBanshu*.otf",
            "*板书*.ttf", "*板书*.otf",
            "MaShanZheng-Regular.ttf", "ZhiMangXing-Regular.ttf",
            "LXGWWenKai-Medium.ttf", "LXGWWenKai-Regular.ttf",
        ],
        search_dirs,
        "CITY_ARC_FONT_BRUSH",
    ) or kai or bold

    if not regular or not bold:
        raise FileNotFoundError(
            "No CJK serif font found (`NotoSerifSC-Regular.otf` / `NotoSerifSC-Bold.otf`). "
            "Run `python scripts/bootstrap_assets.py --download-fonts` (or `--copy-system-fonts`) first."
        )

    return {
        "regular": regular,
        "bold": bold,
        "light": light or regular,
        "kai": kai or regular,
        "brush": brush or bold,
    }


def run_self_test(comfy_url: str | None = None) -> dict[str, Any]:
    """Run non-destructive verification of paid-API guard, ComfyUI status, and 1080p aspect conformer."""
    guard_blocked = False
    guard_msg = ""
    try:
        check_paid_api_guard(allow_paid=False, provider_name="paid-third-party-api")
    except PaidApiBlockedError as e:
        guard_blocked = True
        guard_msg = str(e)

    inv = probe_local_comfyui(comfy_url=comfy_url)

    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "synthetic_1k.png"
        dst = Path(td) / "conformed_1080p.png"
        Image.new("RGB", (1344, 768), (24, 60, 96)).save(src)
        conform_res = conform_aspect_image(src, dst, 1920, 1080)
        conform_ok = (conform_res["out_size"] == [1920, 1080] and conform_res["bytes"] > 1000)

    fonts_detected = {}
    try:
        fonts_detected = {k: str(v.name) for k, v in resolve_font_paths().items()}
    except FileNotFoundError as e:
        fonts_detected = {"status": str(e)}

    return {
        "self_test_pass": bool(guard_blocked and conform_ok),
        "paid_api_guard_blocked": guard_blocked,
        "paid_api_guard_message": guard_msg,
        "conform_aspect_1080p_ok": conform_ok,
        "fonts_detected": fonts_detected,
        "local_environment": inv,
    }


def main():
    ap = argparse.ArgumentParser(description="Portable Zero-Cost Media Engine (Subscription Free Quota + Local ComfyUI)")
    ap.add_argument("--self-test", action="store_true", help="Verify paid-API circuit breaker, conformer & ComfyUI probe")
    ap.add_argument("--inventory", action="store_true", help="Print detected GPU & ComfyUI model inventory")
    ap.add_argument("--comfy-url", help="Override ComfyUI server URL (default: $COMFYUI_URL or http://127.0.0.1:8188)")
    ap.add_argument("--conform-image", nargs=2, metavar=("SRC", "DST"), help="Conform SRC image to exact WxH PNG")
    ap.add_argument("--size", default="1920x1080", help="Target WxH for --conform-image (default: 1920x1080)")
    ap.add_argument("--upscale-video", nargs=2, metavar=("SRC", "DST"), help="Upscale/conform video to 1080p 24fps")
    args = ap.parse_args()

    if args.self_test:
        rep = run_self_test(comfy_url=args.comfy_url)
        print(json.dumps(rep, ensure_ascii=False, indent=2))
        sys.exit(0 if rep["self_test_pass"] else 1)
    elif args.inventory:
        print(json.dumps(probe_local_comfyui(comfy_url=args.comfy_url), ensure_ascii=False, indent=2))
    elif args.conform_image:
        w, h = [int(x) for x in args.size.lower().split("x")]
        print(json.dumps(conform_aspect_image(args.conform_image[0], args.conform_image[1], w, h), ensure_ascii=False, indent=2))
    elif args.upscale_video:
        out = upscale_video_to_1080p_ffmpeg(args.upscale_video[0], args.upscale_video[1])
        print(json.dumps({"upscaled": str(out), "bytes": out.stat().st_size}, ensure_ascii=False))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
