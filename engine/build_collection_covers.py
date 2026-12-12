# -*- coding: utf-8 -*-
"""Portable Bright Luminous Nationwide Semi-Abstract Collection Cover Engine for 《一眼故乡 · 20秒33镜》.

Generates 4 unified series-collection covers (1:1 primary, 16:9 banner, 3:4 vertical, 1:1 Xuan-paper)
using local ComfyUI Qwen-Image 2.1 + Song pine-soot brush calligraphy + cinnabar `[华夏]` seal + gold arc.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine import build_unified_poetic_covers as upc  # noqa: E402
from engine import series_batch_engine as eng  # noqa: E402
from engine import zero_cost_media as zcm  # noqa: E402

NEG = (
    "黑夜，暗色调，深蓝夜空，黑曜石天空，乌云，压抑暗角，"
    "文字，汉字，字母，数字，书法，印章，红章，落款，水印，招牌，logo，"
    "具体现代高楼，具体知名地标建筑，拼图，分屏，边框，人物，杂乱天空，低分辨率，模糊"
)

ART_SPECS = {
    "bright_1x1": (
        1024, 1024, 1440, 1440, 8901,
        "明亮通透的当代东方极简半抽象《千里江山》晨曦艺术画作背景，概括祖国大好河山意境："
        "画面上半部（上方45%区域）是绝对干净明亮、温润通透的暖玉米白至淡天青色晨空留白，无任何浓云或杂物；"
        "画面中下部以明亮清丽的石青、孔雀石绿矿物颜料、暖金色晨阳云海与蜿蜒发光金色江河绘出层叠起伏的写意群山，"
        "山河走势自然汇聚成一道优雅对称的向上大凸弧曲线（不具体指向任何单一城市，无现代高楼）。"
        "画面整体明亮阳光、清雅大气、博物馆藏品级质感，绝对不要暗黑夜空、不要任何文字、不要印章、不要边框。"
    ),
    "bright_16x9": (
        1344, 768, 1920, 1080, 8902,
        "横幅宽银幕明亮晴空晨曦当代东方半抽象《千里江山》艺术长卷视觉背景，表现华夏九州大好河山气魄："
        "画面上方45%为绝对干净明亮的暖玉米白至淡天青色晴朗晨空留白，无浓云无杂物；"
        "画面中下部以明亮清丽的石青、石绿矿彩与温暖流金晨光绘出半抽象的绵延群峰、洁白云海、金色大江大河与碧绿镜面水波，"
        "山河轮廓自然汇成一条横贯左右、优雅对称的大凸弧（不具体指代任何单一城市）。"
        "绝对不要黑夜暗调、不要任何文字、不要印章、不要分屏。"
    ),
    "bright_3x4": (
        960, 1280, 1080, 1440, 8903,
        "竖幅明亮晴空晨曦当代东方极简半抽象《千里江山》海报艺术背景，展现祖国大好河山意境："
        "画面上方44%是绝对干净明亮的暖玉米白至淡天青色晨空留白，无任何杂物；"
        "画面中下部是明亮清雅、层叠起伏的石青、石绿与流金写意群山云海、金色蜿蜒江河与碧透镜面水影，"
        "群峰与江湾自然形成柔和对称的大凸弧轮廓（不指向任何具体城市）。"
        "整体阳光通透、清逸诗意、留白高级，绝对不要黑夜暗调、不要任何文字、不要印章、不要边框。"
    ),
    "xuan_1x1": (
        1024, 1024, 1440, 1440, 8904,
        "宋代极简暖玉宣纸青绿水墨山水意境艺术背景（1:1方形）："
        "上半部46%为完全空白温润的浅暖米白生宣纸纹理，绝对无文字无印章；"
        "下半部以淡雅石青、石绿与水墨淡染绘出柔和连绵的半抽象山峦与留白镜面江水，整体呈对称优雅的大凸弧曲线，高级诗意。"
    ),
}


def main():
    ap = argparse.ArgumentParser(description="Build bright nationwide semi-abstract series collection covers")
    ap.add_argument("--output-dir", help="Output directory (default: ./output/series_collection_covers)")
    ap.add_argument("--comfy-url", help="Override ComfyUI URL")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--seed-offset", type=int, default=0)
    args = ap.parse_args()

    out_root = Path(args.output_dir or os.environ.get("CITY_ARC_OUTPUT_DIR") or (REPO_ROOT / "output")).expanduser().resolve()
    out_dir = out_root / "series_collection_covers" if args.output_dir is None else out_root
    raw_dir = out_dir / "_raw_qwen21_bright"
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)

    need_comfy = args.force or any(
        not (raw_dir / f"{k}_{tw}x{th}.png").exists()
        for k, (_gw, _gh, tw, th, _bs, _pr) in ART_SPECS.items()
    )
    if need_comfy:
        ok = zcm.ensure_comfyui_server(auto_start=True, wait_seconds=120, comfy_url=args.comfy_url)
        if not ok:
            raise RuntimeError(f"ComfyUI server is unreachable at {zcm.get_comfy_url(args.comfy_url)}")

    base_imgs: dict[str, np.ndarray] = {}
    for key, (gw, gh, tw, th, base_seed, prompt) in ART_SPECS.items():
        conformed = raw_dir / f"{key}_{tw}x{th}.png"
        if not conformed.exists() or args.force:
            seed = base_seed + args.seed_offset
            print(f"[Qwen-Image 2.1 Bright] Generating collection artwork '{key}' ({gw}x{gh}, seed={seed})...", flush=True)
            wf = upc.build_qwen_graph(gw, gh, prompt, seed, f"col_{key}", comfy_url=args.comfy_url)
            wf["4"]["inputs"]["negative_prompt"] = NEG
            files = zcm.submit_comfy_workflow(wf, raw_dir, f"{key}_raw", timeout=600, comfy_url=args.comfy_url)
            imgs = [Path(f) for f in files if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
            assert imgs, f"No image returned for {key}"
            zcm.conform_aspect_image(imgs[0], conformed, tw, th)
        bgr = cv.imread(str(conformed))
        base_imgs[key] = upc.grade_bright_poetic(cv.cvtColor(bgr, cv.COLOR_BGR2RGB).astype(np.float32) / 255.0)

    fonts = upc.get_cover_fonts()
    m_en = eng.render_text_master("A SINGLE ARC ACROSS CHINA", fonts["light"], tracking_em=0.34)
    m_title = upc.render_brush_title_master("一眼故乡", tracking_em=0.14)
    m_sub = eng.render_text_master("20 秒 33 镜  ·  一条圆弧看尽华夏锦绣山河", fonts["kai"], tracking_em=0.10)
    m_foot = eng.render_text_master("中国城市锁弧美学系列短片合集", fonts["light"], tracking_em=0.18)

    top_ink = (0.36, 0.33, 0.28)
    sub_ink = (0.18, 0.19, 0.21)
    arc_rgb = (0.74, 0.55, 0.24)
    saved = []

    c1 = upc.unify_bright_morning_sky(base_imgs["bright_1x1"].copy(), top_veil_end=0.46, top_strength=0.58)
    upc.draw_glow_parabola(c1, y_crest=648.0, sag_px=130.0, x_pad=0.03, rgb=arc_rgb, core_alpha=0.78, glow_alpha=0.26, thickness=3)
    upc.composite_light_halo_text(c1, m_en, eng.width_for_height(m_en, 18.0, 740), cx=720.0, cy=142.0, rgb=top_ink, opacity=0.86)
    res1 = upc.composite_gradient_brush(c1, m_title, eng.width_for_height(m_title, 152.0, 960), cx=700.0, cy=272.0)
    upc.draw_vermilion_seal(c1, "华夏", cx=700.0 + res1[0] * 0.5 + 42.0, cy=262.0, box_h=88)
    upc.composite_light_halo_text(c1, m_sub, eng.width_for_height(m_sub, 36.0, 1100), cx=720.0, cy=404.0, rgb=sub_ink, opacity=0.94)
    upc.composite_light_halo_text(c1, m_foot, eng.width_for_height(m_foot, 24.0, 660), cx=720.0, cy=1358.0, rgb=(0.24, 0.23, 0.21), opacity=0.86, halo_opacity=0.42)
    p1 = out_dir / "01_抖音合集官方1x1_一眼故乡_晴岚青绿千里江山主推版.jpg"
    Image.fromarray(np.clip(np.rint(c1 * 255.0), 0, 255).astype(np.uint8)).save(p1, quality=96)
    saved.append(("01 官方 1:1 (晴岚青绿主推)", p1))

    c2 = upc.unify_bright_morning_sky(base_imgs["bright_16x9"].copy(), top_veil_end=0.46, top_strength=0.58)
    upc.draw_glow_parabola(c2, y_crest=498.0, sag_px=138.0, x_pad=0.03, rgb=arc_rgb, core_alpha=0.78, glow_alpha=0.26, thickness=3)
    upc.composite_light_halo_text(c2, m_en, eng.width_for_height(m_en, 18.0, 680), cx=960.0, cy=88.0, rgb=top_ink, opacity=0.86)
    res2 = upc.composite_gradient_brush(c2, m_title, eng.width_for_height(m_title, 134.0, 880), cx=940.0, cy=204.0)
    upc.draw_vermilion_seal(c2, "华夏", cx=940.0 + res2[0] * 0.5 + 38.0, cy=196.0, box_h=80)
    upc.composite_light_halo_text(c2, m_sub, eng.width_for_height(m_sub, 34.0, 980), cx=960.0, cy=322.0, rgb=sub_ink, opacity=0.94)
    upc.composite_light_halo_text(c2, m_foot, eng.width_for_height(m_foot, 22.0, 620), cx=960.0, cy=1016.0, rgb=(0.24, 0.23, 0.21), opacity=0.86, halo_opacity=0.42)
    p2 = out_dir / "02_合集横版16x9_一眼故乡_晴岚青绿千里江山海报版.jpg"
    Image.fromarray(np.clip(np.rint(c2 * 255.0), 0, 255).astype(np.uint8)).save(p2, quality=96)
    saved.append(("02 合集横版 16:9 (晴岚青绿海报)", p2))

    c3 = upc.unify_bright_morning_sky(base_imgs["bright_3x4"].copy(), top_veil_end=0.45, top_strength=0.58)
    upc.draw_glow_parabola(c3, y_crest=655.0, sag_px=112.0, x_pad=0.04, rgb=arc_rgb, core_alpha=0.78, glow_alpha=0.26, thickness=3)
    upc.composite_light_halo_text(c3, m_en, eng.width_for_height(m_en, 16.0, 640), cx=540.0, cy=148.0, rgb=top_ink, opacity=0.86)
    res3 = upc.composite_gradient_brush(c3, m_title, eng.width_for_height(m_title, 128.0, 800), cx=522.0, cy=270.0)
    upc.draw_vermilion_seal(c3, "华夏", cx=522.0 + res3[0] * 0.5 + 34.0, cy=262.0, box_h=74)
    upc.composite_light_halo_text(c3, m_sub, eng.width_for_height(m_sub, 30.0, 900), cx=540.0, cy=392.0, rgb=sub_ink, opacity=0.94)
    upc.composite_light_halo_text(c3, m_foot, eng.width_for_height(m_foot, 22.0, 560), cx=540.0, cy=1358.0, rgb=(0.24, 0.23, 0.21), opacity=0.86, halo_opacity=0.42)
    p3 = out_dir / "03_合集竖版3x4_一眼故乡_晴岚青绿千里江山竖版封面.jpg"
    Image.fromarray(np.clip(np.rint(c3 * 255.0), 0, 255).astype(np.uint8)).save(p3, quality=96)
    saved.append(("03 合集竖版 3:4 (晴岚青绿竖版)", p3))

    c4 = base_imgs["xuan_1x1"].copy()
    upc.draw_glow_parabola(c4, y_crest=670.0, sag_px=125.0, x_pad=0.04, rgb=arc_rgb, core_alpha=0.80, glow_alpha=0.22, thickness=2)
    upc.composite_light_halo_text(c4, m_en, eng.width_for_height(m_en, 18.0, 740), cx=720.0, cy=142.0, rgb=(0.42, 0.38, 0.33), opacity=0.84)
    res4 = upc.composite_gradient_brush(c4, m_title, eng.width_for_height(m_title, 152.0, 960), cx=700.0, cy=272.0)
    upc.draw_vermilion_seal(c4, "华夏", cx=700.0 + res4[0] * 0.5 + 42.0, cy=262.0, box_h=88)
    upc.composite_light_halo_text(c4, m_sub, eng.width_for_height(m_sub, 36.0, 1100), cx=720.0, cy=404.0, rgb=sub_ink, opacity=0.94)
    p4 = out_dir / "04_抖音合集官方1x1_一眼故乡_宋韵宣纸水墨青绿雅致版.jpg"
    Image.fromarray(np.clip(np.rint(c4 * 255.0), 0, 255).astype(np.uint8)).save(p4, quality=96)
    saved.append(("04 官方 1:1 (宋韵宣纸雅致)", p4))

    sheet = Image.new("RGB", (1440, 1440), (236, 234, 228))
    dr = ImageDraw.Draw(sheet)
    lbl_font = ImageFont.truetype(fonts["kai"], 18)
    boxes = [(0, 0, 720, 720), (720, 0, 720, 720), (0, 720, 720, 720), (720, 720, 720, 720)]
    for (label, path), (bx, by, bw, bh) in zip(saved, boxes):
        im = Image.open(path).convert("RGB")
        im.thumbnail((bw - 24, bh - 54), Image.Resampling.LANCZOS)
        sheet.paste(im, (bx + (bw - im.width) // 2, by + 40 + (bh - 54 - im.height) // 2))
        dr.rectangle([bx + 8, by + 8, bx + bw - 8, by + 34], fill=(224, 220, 212))
        dr.text((bx + 16, by + 10), f"{label} ({im.size})", font=lbl_font, fill=(44, 42, 38))
    qa = out_dir / "_qa_collection_covers_preview.jpg"
    sheet.save(qa, quality=92)
    print(f"[Bright Collection Covers] Saved all 4 nationwide covers -> {qa}", flush=True)


if __name__ == "__main__":
    main()
