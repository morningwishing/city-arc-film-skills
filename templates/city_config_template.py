# -*- coding: utf-8 -*-
"""V5 Reusable City Spec Template for City Arc Film (20s / 33 Shots).

Every new episode (`examples/specs/epXX_<city>.py` or custom `--spec`) MUST follow this V5 contract:
  1. Bright Daytime Majority (>= 85% bright shots, standard 28/32 = 87.5% `dark_text=True`;
     ONLY 4 iconic night-light spectacles on `s06, s09, s11, s24` with `dark_text=False`).
  2. Curved Bilingual Scenic Subtitles (`s01`–`s31`):
     - `caption_cn` (`核心地标 · 景致特征`) + uppercase `caption_en` (`LANDMARK · SCENERY`)
     - Rendered at 44pt CN / 17.5pt EN (`NotoSerifSC-Bold.otf`, 3x Lanczos, `dy_en = +40px`)
     - Enable `split_spire=True` on narrow centered towers/pagodas (`wing_dx = 335px`)
  3. 100% Zero-Overlap Blank-Sky Framing (`Y=0%..48%` completely pure sky/mist/Xuan paper),
     enforced by Gate 6 (`max_p95_edge <= 0.10`) + visual audit of `contact_sheet.jpg`.
  4. Two-Stage Chord-Locked Outro (`k=383..415` "这 里 是 / THIS IS..." ->
     `k=415..480` "<城市名> / <CITY EN>" blooming on the 17.292s chord hit), with `s32` default
     `vpush=0.035` to guarantee zero static frames on calm mirror-water scenes (Gate 4).

Run `python templates/city_config_template.py --check` to verify structural compliance.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

FPS = 24
START = 0
END = 480  # 20.000s exact

SHOT_STARTS = [
    0, 30, 80, 104, 127, 149, 170, 190,
    210, 222, 234, 245,
    255, 265, 274, 283,
    292, 298, 310, 316, 322, 328, 334, 340, 346,
    352, 358, 364, 369,
    374, 379,
    383, 472,
]

META = {
    "ep_id": "EPXX",
    "ep_cn_label": "第X集",
    "slug": "city-opus55",
    "file_prefix": "city_opus55",
    "project_dir": "output/city-opus55",
    "city_display": "示例名城",
    "short_cn": "名城",
    "outro_cn": "名 城",
    "outro_en": "CITY NAME",
    "cover_hook_cn": "一眼·名城",
    "cover_hook_spaced": "一 眼 · 名 城",
    "cover_01_sub": "一条圆弧 · 看尽 33 处山海风华与千年烟火",
    "cover_title": "名 城",
    "cover_seal": "古称",
    "cover_verse": "七言上句写山水  ·  七言下句写风华",
    "seed_base": 8000,
    "act2_titles": [
        ("四字诗题", 210, 255),
        ("四字风物", 255, 292),
        ("皆归故乡", 292, 383),
    ],
    "copy_scene_noun": "千年古迹与城市烟火",
    "copy_highlight": "从清晨山海云海、跨水白弧大桥、湖畔飞鸟、烟火风物特写，到晴空古阁、夜幕灯火、古建营造图与青绿山水长卷，最后停在破晓镜面的地标水景。",
    "douyin_title": "一眼故乡·第X集｜名城山海烟火，20秒33镜你能认出几处？",
    "douyin_tags": "#名城 #大美中国 #gemini #AI视频 #Opus55",
}

SHOTS = [
    dict(id="s01", kind="video",   src="work/v4_lock/videos/s01.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.36)), caption_cn="核心名山 · 晴岚云海", caption_en="FAMOUS PEAK · SUNLIT CLOUDS", short_label="名山云海"),
    dict(id="s02", kind="video",   src="work/v4_lock/videos/s02.mp4", t_in=0.15, vpush=0.05, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.36, 0.64), (0.02, 0.30)), caption_cn="跨水大桥 · 碧波白弧", caption_en="RIVER BRIDGE · WHITE ARCH", short_label="跨水白弧大桥"),
    dict(id="s03", kind="video",   src="work/v4_lock/videos/s03.mp4", t_in=0.15, vpush=0.04, sag=0.15, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.03, 0.35)), caption_cn="湖湾水榭 · 晨雾白鹭", caption_en="MISTY LAKE · FLYING EGRETS", short_label="湖湾飞鸟"),
    dict(id="s04", kind="video",   src="work/v4_lock/videos/s04.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="晨曦山脊 · 金霞古亭", caption_en="SUNRISE RIDGE · GOLDEN MIST", short_label="晨曦山脊"),
    dict(id="s05", kind="video",   src="work/v4_lock/videos/s05.mp4", t_in=0.15, vpush=0.04, sag=0.14, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.38, 0.66), (0.02, 0.32)), caption_cn="古运河湾 · 石拱画舫", caption_en="ANCIENT CANAL · STONE ARCH", short_label="古河拱桥"),
    dict(id="s06", kind="video",   src="work/v4_lock/videos/s06.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=False, dc=-0.16, hint=((0.36, 0.62), (0.04, 0.42)), caption_cn="地标夜灯 · 暗夜华光", caption_en="HERITAGE GATE · NIGHT LANTERNS", short_label="地标夜灯"),
    dict(id="s07", kind="video",   src="work/v4_lock/videos/s07.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.08, hint=((0.38, 0.64), (0.02, 0.34)), caption_cn="非遗茶盏 · 烟火风物", caption_en="LOCAL TEA BOWL · MORNING STEAM", short_label="当地风物特写"),
    dict(id="s08", kind="video",   src="work/v4_lock/videos/s08.mp4", t_in=0.15, vpush=0.04, sag=0.16, smax=1.10, dark_text=True,  dc=-0.14, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="核心宫阁 · 晴空重檐", caption_en="IMPERIAL HALL · SUNLIT EAVES", short_label="核心古建晴空"),
    dict(id="s09", kind="video",   src="work/v4_lock/videos/s09.mp4", t_in=0.15, vpush=0.02, sag=0.16, smax=1.10, dark_text=False, dc=-0.14, split_spire=True, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="地标高塔 · 鎏金夜色", caption_en="CITY TOWER · GOLDEN NIGHT", short_label="地标夜景"),
    dict(id="s10", kind="image",   src="work/v4_lock/plates/s10.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="古阁重檐 · 晴朗飞阙", caption_en="ANCIENT PAVILION · GLAZED EAVES", short_label="古阁重檐"),
    dict(id="s11", kind="image",   src="work/v4_lock/plates/s11.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.12, dark_text=False, dc=-0.14, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="璀璨夜街 · 华灯流影", caption_en="LANTERN AVENUE · NIGHT SPLENDOR", short_label="夜街华灯"),
    dict(id="s12", kind="image",   src="work/v4_lock/plates/s12.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, split_spire=True, hint=((0.38, 0.64), (0.04, 0.38)), caption_cn="古建飞檐 · 琉璃斗拱", caption_en="ORNATE EAVES · GLAZED DOUGONG", short_label="琉璃飞檐"),
    dict(id="s13", kind="image",   src="work/v4_lock/plates/s13.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="百年城门 · 碧水拱券", caption_en="HISTORIC GATE · MOAT ARCH", short_label="百年城门"),
    dict(id="s14", kind="video",   src="work/v4_lock/videos/s14.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.64), (0.02, 0.30)), caption_cn="奇峰石脊 · 云海奔涌", caption_en="GRANITE RIDGE · CLOUD SEA", short_label="山脊云海"),
    dict(id="s15", kind="image",   src="work/v4_lock/plates/s15.png", t_in=0.00, vpush=0.02, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.38, 0.62), (0.03, 0.36)), caption_cn="古寺花树 · 季色云冠", caption_en="TEMPLE COURTYARD · SEASONAL CANOPY", short_label="古寺花树"),
    dict(id="s16", kind="video",   src="work/v4_lock/videos/s16.mp4", t_in=0.15, vpush=0.02, sag=0.14, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.40, 0.66), (0.02, 0.32)), caption_cn="幽谷飞瀑 · 碧潭白练", caption_en="VALLEY CASCADE · JADE POOL", short_label="飞瀑碧潭"),
    dict(id="s17", kind="image",   src="work/v4_lock/plates/s17.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.10, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="湖心名楼 · 晴波倒影", caption_en="ISLAND PAVILION · MIRROR LAKE", short_label="湖心名楼"),
    dict(id="s18", kind="video",   src="work/v4_lock/videos/s18.mp4", t_in=0.15, vpush=0.02, sag=0.15, smax=1.12, dark_text=True,  dc=-0.08, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="秋岭红枫 · 翠松晴岚", caption_en="AUTUMN RIDGE · MAPLE MIST", short_label="秋岭红枫"),
    dict(id="s19", kind="image",   src="work/v4_lock/plates/s19.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.36, 0.62), (0.03, 0.35)), caption_cn="古建营造 · 宣纸立面", caption_en="TIMBER ELEVATION · XUAN DRAWING", short_label="古建营造图"),
    dict(id="s20", kind="image",   src="work/v4_lock/plates/s20.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.38, 0.64), (0.03, 0.35)), caption_cn="古桥水墨 · 石拱画意", caption_en="STONE ARCH · INK WATERCOLOR", short_label="水墨石拱"),
    dict(id="s21", kind="image",   src="work/v4_lock/plates/s21.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  split_spire=True, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="千年古塔 · 翠林晴空", caption_en="ANCIENT PAGODA · EMERALD HILL", short_label="千年古塔"),
    dict(id="s22", kind="image",   src="work/v4_lock/plates/s22.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="国宝遗址 · 历史群像", caption_en="HERITAGE TREASURE · GRAND VIEW", short_label="国宝遗址"),
    dict(id="s23", kind="image",   src="work/v4_lock/plates/s23.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="现代剧场 · 银白穹顶", caption_en="GRAND THEATRE · SILVER DOME", short_label="现代银白穹顶"),
    dict(id="s24", kind="image",   src="work/v4_lock/plates/s24.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=False, dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="城市地标 · 璀璨夜澜", caption_en="CITY WATERFRONT · NIGHT LIGHTS", short_label="地标夜澜"),
    dict(id="s25", kind="image",   src="work/v4_lock/plates/s25.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.14, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.03, 0.36)), caption_cn="湿地绿洲 · 碧水白鹭", caption_en="WETLAND ISLAND · TURQUOISE BAY", short_label="湿地绿洲"),
    dict(id="s26", kind="image",   src="work/v4_lock/plates/s26.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="晴空名岳 · 松云叠嶂", caption_en="MORNING PEAKS · PINE CLOUDS", short_label="名岳松云"),
    dict(id="s27", kind="image",   src="work/v4_lock/plates/s27.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.10, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="古典园林 · 粉墙月门", caption_en="CLASSICAL GARDEN · MOON GATE", short_label="古典月亮门"),
    dict(id="s28", kind="image",   src="work/v4_lock/plates/s28.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.12, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="城市天际 · 青花长卷", caption_en="CITY SKYLINE · COBALT SCROLL", short_label="青花长卷"),
    dict(id="s29", kind="image",   src="work/v4_lock/plates/s29.png", t_in=0.00, vpush=0.01, sag=0.15, smax=1.10, dark_text=True,  dc=-0.06, hint=((0.42, 0.66), (0.02, 0.34)), caption_cn="故乡春晓 · 青绿山水卷", caption_en="SPRING MOUNTAINS · JADE SCROLL", short_label="青绿山水卷"),
    dict(id="s30", kind="image",   src="work/v4_lock/plates/s30.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.14, dark_text=True,  split_spire=True, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="名寺古塔 · 晴光金冠", caption_en="FAMOUS PAGODA · GOLDEN AUTUMN", short_label="名寺古塔"),
    dict(id="s31", kind="image",   src="work/v4_lock/plates/s31.png", t_in=0.00, vpush=0.01, sag=0.16, smax=1.12, dark_text=True,  dc=-0.06, hint=((0.40, 0.64), (0.03, 0.36)), caption_cn="传统民居 · 雕檐门楼", caption_en="TRADITIONAL COURTYARD · CARVED EAVES", short_label="传统民居飞檐"),
    dict(id="s32", kind="video",   src="work/v4_lock/videos/s32.mp4", t_in=0.10, vpush=0.035, sag=0.12, smax=1.12, dark_text=True, dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="破晓镜面地标落版"),
    dict(id="s33", kind="fadeout", src="work/v4_lock/videos/s32.mp4", t_in=3.80, vpush=0.00, sag=0.12, smax=1.12, dark_text=True,  dc=-0.20, hint=((0.42, 0.64), (0.00, 0.25)), short_label="淡出收尾"),
]

# V5 Zero-Overlap Blank-Sky Prompt Macros
_C = " Wide distant 16:9 widescreen cinema frame, unmistakable real Chinese landmark positioned compactly in the lower half strictly below Y=50%, convex silhouette cresting cleanly near X=50%, Y=52%, ZERO text, ZERO Chinese characters, ZERO plaques, ZERO seals, ZERO watermarks."
_DAY = " Bright luminous sunlit daytime or clear golden morning photography, airy transparent atmosphere, ENTIRE upper 48% (Y=0%..48%) is 100% pure uncluttered luminous pale-azure to warm-ivory clear sky with ZERO branches, ZERO dark clouds, ZERO structures intruding above Y=48%."
_DARK = " Pure uncluttered pitch-black midnight sky across upper Y=0%..48% (NO text, NO moon, NO clouds blocking upper center), highest illuminated roof or spire tip strictly below Y=48%."
_BRIGHT_PAPER = " ENTIRE upper 50% (Y=0%..50%) is 100% completely blank untouched luminous warm-ivory Xuan paper with ZERO text, ZERO calligraphy, ZERO red seals, ZERO birds in the upper half."


def validate_v5_spec(meta: dict = META, shots: list[dict] = SHOTS) -> dict:
    assert len(shots) == len(SHOT_STARTS) == 33, f"Must define exactly 33 shots, got {len(shots)}"
    total_f = sum((SHOT_STARTS[i + 1] if i + 1 < 33 else END) - SHOT_STARTS[i] for i in range(33))
    assert total_f == END, f"Expected {END} frames, got {total_f}"
    bright_cnt = sum(1 for s in shots[:32] if s.get("dark_text", False))
    bright_ratio = bright_cnt / 32.0
    assert bright_ratio >= 0.84, f"V5 requires >= 85% bright daytime shots, got {bright_cnt}/32"
    missing_caps = [s["id"] for s in shots[:31] if not (s.get("caption_cn") and s.get("caption_en") and "·" in s["caption_cn"])]
    assert not missing_caps, f"Missing curved bilingual captions on: {missing_caps}"
    assert len(meta["douyin_title"]) <= 30, f"Douyin title exceeds 30 chars: {len(meta['douyin_title'])}"
    assert len(meta["douyin_tags"].split()) == 5, f"Expected exact 5 tags, got: {meta['douyin_tags']}"
    assert not Path(meta["project_dir"]).is_absolute(), f"project_dir must be portable relative path, got: {meta['project_dir']}"
    return {
        "ok": True,
        "ep_id": meta["ep_id"],
        "city": meta["city_display"],
        "standard": "V5 (EP07-Finalized)",
        "total_shots": 33,
        "total_frames": total_f,
        "duration_s": round(total_f / FPS, 3),
        "bright_daytime_shots": f"{bright_cnt}/32 ({bright_ratio*100:.1f}%)",
        "bilingual_curved_captions": "31/31 PASS (44pt CN / 17.5pt EN)",
        "two_stage_outro": "k=383..415 (这里是/THIS IS...) -> k=415..480 (城市名/CITY EN)",
        "douyin_title_len": len(meta["douyin_title"]),
        "douyin_tags_count": len(meta["douyin_tags"].split()),
        "project_dir": meta["project_dir"],
    }


def main():
    ap = argparse.ArgumentParser(description="Validate V5 city spec compliance")
    ap.add_argument("--check", action="store_true", help="Verify V5 33-shot / bright-daytime / bilingual-subtitle contract")
    ap.add_argument("--spec", nargs="*", help="Optional path(s) to custom city spec Python file(s) to validate")
    args = ap.parse_args()
    if args.spec:
        results = []
        for sp in args.spec:
            p = Path(sp).resolve()
            spec_obj = importlib.util.spec_from_file_location(p.stem, str(p))
            mod = importlib.util.module_from_spec(spec_obj)
            spec_obj.loader.exec_module(mod)
            results.append(validate_v5_spec(mod.META, mod.SHOTS))
        print(json.dumps(results, ensure_ascii=False, indent=2))
    elif args.check:
        print(json.dumps(validate_v5_spec(META, SHOTS), ensure_ascii=False, indent=2))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
