# -*- coding: utf-8 -*-
"""Portable Bright Oriental Morning-Light Poetic Brush Calligraphy Cover Engine (16:9, 4:3, 3:4, 9:16).

Unified visual identity across all episodes & aspect ratios:
  - Palette: Luminous Oriental Morning-Light (`晴岚晨曦 · 暖玉天青明亮色系`)
  - Typography:
      * Series header: Light Serif (`一 眼 故 乡  ·  20 秒 33 镜  ·  EPXX`)
      * Hero calligraphy city name: Brush Calligraphy (4x supersampled Song pine-soot dark ink + diamond dot `·`)
      * Carved vermilion seal stamp (`朱砂古印`) in cinnabar (#C63024)
      * Poetic couplet: Kai/WenKai script (`LXGWWenKai`)
      * Signature burnished amber-gold parabolic arc echoing the Y=50.5% lock line
"""
from __future__ import annotations

import argparse
import math
import os
import sys
from functools import lru_cache
from pathlib import Path

import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine import series_batch_engine as eng  # noqa: E402
from engine import zero_cost_media as zcm  # noqa: E402

NEG = (
    "黑夜，暗色调，深蓝夜空，乌云，阴天，压抑暗角，过暗阴影，"
    "文字，汉字，字母，数字，招牌字，牌匾字，印章，落款，水印，logo，"
    "人物特写，杂乱天空，树枝遮挡上方中心，边框，拼接感，低分辨率，模糊，畸变"
)

_STYLE_BRIGHT_COMMON = (
    " 明亮通透的东方晴空晨曦电影级风光摄影美学，柔和温暖的清晨金阳洒满古建与碧水，"
    "整体画面明快清雅、通透明亮（暖玉晴空、淡天青、碧玉翠水、朱红飞檐与暖金晨光），绝对不要黑夜或暗黑压抑色调；"
    "画面上方42%区域必须是绝对干净明亮、无杂乱浓云、无树枝遮挡的浅暖白至淡天青色晴朗晨空留白（用于顶部浓墨书法题字）；"
    "主体标志性建筑与山水严格位于画面中下部（最高屋脊或山尖严格低于画面高度44%），水面明亮清澈、倒影柔美，意境充满诗情画意。"
    "严禁出现任何文字、汉字、牌匾字、招牌、字母、印章或水印。"
)

EPISODES = [
    {
        "season": 2, "ep": "EP07", "key": "ep07", "slug": "xian-opus55",
        "title": "西 安", "seal": "长安", "verse": "十三朝梦秦云阔  ·  钟鼓长明照长安", "seed": 9771,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国古都西安十三朝盛唐气韵：阳光明媚清透的清晨，朱红廊柱、翠绿鎏金琉璃瓦三重飞檐的西安钟楼端庄对称矗立于宽阔青石拱券高台之上，四周翠柳古树环绕、地面如镜映出柔和晨光，远处薄雾晨曦中隐约可见大雁塔古雅剪影，钟楼宝顶严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国古都西安盛唐气韵：画面中下部是沐浴在金色朝阳中的西安钟楼三重飞檐与青石券台对称居中，前景水景微光清晰倒映楼阁与翠柳，远景晨雾隐现大雁塔剪影，钟楼尖顶严格低于画面44%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP08", "key": "ep08", "slug": "suzhou-opus55",
        "title": "苏 州", "seal": "姑苏", "verse": "江南烟雨姑苏月  ·  粉墙黛瓦小桥流", "seed": 9781,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国江南苏州姑苏水乡诗画意境：苏州古典单孔青石古拱桥优雅横跨清澈翡翠般的江南运河，两岸粉墙黛瓦马头墙水阁、嫩绿垂柳与乌篷摇橹船沐浴温暖晨光，远景隐现虎丘古塔剪影，最高建筑严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国苏州姑苏水乡风韵：画面中下部是古典青石单孔拱桥、粉墙黛瓦临水古宅、嫩绿垂柳与乌篷船倒映于清澈碧绿运河中，最高建筑严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP09", "key": "ep09", "slug": "beijing-opus55",
        "title": "北 京", "seal": "京华", "verse": "紫禁风云中轴阔  ·  天坛祈年映京华", "seed": 9791,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国古都北京壮美中轴气度：宝蓝色三重鎏金琉璃瓦圆穹顶的天坛祈年殿端庄对称矗立于三层洁白汉白玉雕栏圆台之上，四周翠柏环绕、宽阔青石广场映出温暖金色晨光，祈年殿鎏金宝顶严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国北京天坛祈年殿盛景：画面中下部是沐浴在明媚朝阳中的天坛祈年殿三重宝蓝琉璃瓦圆顶与洁白汉白玉圆台对称居中，宝顶严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP10", "key": "ep10", "slug": "chongqing-opus55",
        "title": "重 庆", "seal": "山城", "verse": "两江交汇千帆过  ·  立体山城入画来", "seed": 9801,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国重庆两江交汇立体山城风华：嘉陵江与长江翡翠江面清澈开阔，朱红飞檐层叠雅致的洪崖洞吊脚楼群与优雅跨江弧形大桥沐浴在金色晨阳中，江水如镜倒映红檐金波，所有建筑严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国重庆山城两江晨曦：画面中下部是阳光明媚的嘉陵江碧波、错落有致的洪崖洞传统飞檐吊脚楼与宏阔跨江拱桥清晰倒映江面，所有建筑严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP11", "key": "ep11", "slug": "hangzhou-opus55",
        "title": "杭 州", "seal": "钱塘", "verse": "淡妆浓抹西湖月  ·  一湖烟雨入江南", "seed": 9811,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国杭州西湖淡妆浓抹诗画盛景：优雅洁白的西湖断桥单孔石拱与嫩绿翠柳倒映于翡翠镜面湖水之中，湖面点缀三潭印月古石塔与几片碧绿荷叶，远景淡墨青山之上雷峰塔沐浴金辉，所有山峰与塔尖严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国杭州西湖诗意晨光：画面中下部是清澈如镜的西湖湖面、优雅的断桥石拱、三潭印月石塔与远山雷峰塔倒影，塔尖严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP12", "key": "ep12", "slug": "shanghai-opus55",
        "title": "上 海", "seal": "沪上", "verse": "百年外滩江潮阔  ·  浦江风华映东方", "seed": 9821,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国上海百年外滩与黄浦江晨曦风华：开阔清澈的黄浦江面微波荡漾，远岸外滩经典万国历史建筑群与陆家嘴优雅天际线沐浴在温暖金色晨阳中，江水清晰倒映经典楼宇轮廓，所有塔尖严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国上海外滩与浦江晨光：画面中下部是黄浦江面、外滩经典万国历史建筑与陆家嘴优美天际线倒影，所有塔尖严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP13", "key": "ep13", "slug": "nanjing-opus55",
        "title": "南 京", "seal": "金陵", "verse": "六朝烟水秦淮月  ·  钟山风雨映金陵", "seed": 9831,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国古都南京六朝金陵诗画气韵：碧蓝如镜的玄武湖畔，巍峨古朴的青砖明城墙蜿蜒如弧，鸡笼山巅秀美的鸡鸣寺药师佛塔与飞檐古阁沐浴金色朝阳，最高塔尖严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国南京玄武湖明城墙与鸡鸣寺晨景：画面中下部是清澈玄武湖水、青砖明城墙、苍翠山林与古雅鸡鸣寺佛塔倒影，塔尖严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP14", "key": "ep14", "slug": "chengdu-opus55",
        "title": "成 都", "seal": "锦官", "verse": "窗含西岭千秋雪  ·  锦江春色入蓉城", "seed": 9841,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国成都锦江与雪山公园城市诗意画卷：清澈翡翠般的锦江之上，古雅典丽的川西朱红青瓦飞檐安顺廊桥多拱横跨江面，两岸翠竹垂柳轻拂，远景晴岚隐现洁白西岭雪山轮廓，严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国成都锦江安顺廊桥诗意晨光：画面中下部是锦江碧水、青瓦红柱川西风韵安顺廊桥与翠绿竹柳清晰倒映水中，桥楼顶严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP15", "key": "ep15", "slug": "wuhan-opus55",
        "title": "武 汉", "seal": "江城", "verse": "黄鹤白云千载悠  ·  大江东去映江城", "seed": 9851,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国武汉大江大湖与黄鹤楼千古诗韵：苍翠蛇山之巅、明黄琉璃瓦五层飞檐翘角的黄鹤楼沐浴温暖金辉，下方开阔清澈的碧蓝长江与优雅跨江大桥舒展延伸，黄鹤楼宝顶严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国武汉黄鹤楼与长江晨曦：画面中下部是苍翠蛇山与鎏金黄瓦飞檐黄鹤楼雄踞江畔，下方清澈长江水波粼粼倒映晨光，楼顶严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP16", "key": "ep16", "slug": "luoyang-opus55",
        "title": "洛 阳", "seal": "神都", "verse": "洛阳牡丹甲天下  ·  伊阙龙门映神都", "seed": 9861,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国古都洛阳盛唐神都与伊阙山水气韵：朱红廊柱、翠瓦鎏金飞檐宏阔对称的隋唐洛阳城应天门双向阙楼端庄矗立于宽阔青石御道与镜面水池之上，前景碧水与粉金牡丹花影相映，阙楼屋脊严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国洛阳盛唐应天门神都晨景：画面中下部是盛唐朱红鎏金应天门阙楼对称居中，前景镜面水景清晰倒映阙楼与芳菲牡丹，屋脊严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP17", "key": "ep17", "slug": "quanzhou-opus55",
        "title": "泉 州", "seal": "刺桐", "verse": "半城烟火半城仙  ·  刺桐千年向海天", "seed": 9871,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国世遗古城泉州海丝刺桐诗意风华：千年花岗岩巨石古桥洛阳桥优雅横跨清澈蔚蓝的洛阳江入海口，远岸红树林与红砖燕尾脊古厝间隐现开元寺东西石塔剪影，最高塔尖严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国泉州海丝千年洛阳桥与刺桐古城：画面中下部是千年花岗岩洛阳古桥、清澈蔚蓝海湾倒影、红砖燕尾脊古建筑与双石塔剪影，最高塔尖严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
    {
        "season": 2, "ep": "EP18", "key": "ep18", "slug": "dunhuang-opus55",
        "title": "敦 煌", "seal": "丝路", "verse": "大漠孤烟鸣沙月  ·  千年丝路映飞天", "seed": 9881,
        "prompt_h": "16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国丝路明珠敦煌鸣沙山与月牙泉绝世奇观：丝绸般柔美的金色鸣沙山沙丘曲线环抱着一弯翡翠碧绿、如镜清澈的月牙泉，泉畔朱红飞檐月牙泉阁与金绿胡杨树清晰倒映碧水之中，沙脊严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        "prompt_v": "2:3竖幅明亮晴空晨曦电影海报背景，展现中国敦煌鸣沙山月牙泉丝路晨景：画面中下部是温暖金色晨光中的柔美沙丘、翡翠碧绿新月形月牙泉与古雅朱红飞檐月牙阁清晰倒映水中，沙丘最高脊严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
    },
]


@lru_cache(maxsize=4)
def get_cover_fonts() -> dict[str, str]:
    fonts = zcm.resolve_font_paths(REPO_ROOT / "assets")
    return {k: str(v) for k, v in fonts.items()}


def build_qwen_graph(w: int, h: int, prompt: str, seed: int, tag: str, comfy_url: str | None = None) -> dict:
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
            "negative_prompt": NEG, "resolution": 1024,
        }},
        "5": {"class_type": "QwenImage21Cache", "inputs": {"model": ["1", 0], "device": "auto", "dtype": "default"}},
        "6": {"class_type": "EmptyLatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "7": {"class_type": "KSampler", "inputs": {
            "model": ["5", 0], "positive": ["4", 0], "negative": ["4", 1],
            "latent_image": ["6", 0], "seed": seed, "steps": 24, "cfg": 1.0,
            "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0,
        }},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["3", 0]}},
        "9": {"class_type": "SaveImage", "inputs": {"images": ["8", 0], "filename_prefix": f"poetic_bright_{tag}"}},
    }


def grade_bright_poetic(img: np.ndarray) -> np.ndarray:
    """Airy, luminous Oriental morning-light color grading (no dark shadow crush)."""
    out = np.clip(img.astype(np.float32), 0.0, 1.0)
    out = np.power(out, 0.91)
    u8 = np.clip(np.rint(out * 255.0), 0, 255).astype(np.uint8)
    hsv = cv.cvtColor(u8, cv.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.06, 0.0, 255.0)
    hsv[..., 2] = np.clip(hsv[..., 2] * 1.02 + 2.0, 0.0, 252.0)
    out = cv.cvtColor(hsv.astype(np.uint8), cv.COLOR_HSV2RGB).astype(np.float32) / 255.0
    warm = np.array([1.012, 1.004, 0.988], dtype=np.float32)[None, None, :]
    return np.clip(out * warm, 0.0, 0.985)


def unify_bright_morning_sky(img: np.ndarray, top_veil_end: float = 0.44, top_strength: float = 0.62) -> np.ndarray:
    """Unify upper typography zone into luminous warm ivory-pearl morning mist (WCAG AAA for dark ink)."""
    H_c = img.shape[0]
    yy = np.linspace(0.0, 1.0, H_c, dtype=np.float32)
    t_start = max(0.08, top_veil_end - 0.18)
    top_m = np.where(
        yy <= t_start, 1.0,
        np.where(yy >= top_veil_end, 0.0, 0.5 * (1.0 + np.cos(np.pi * (yy - t_start) / (top_veil_end - t_start))))
    )[:, None, None]

    ivory_top = np.array([0.960, 0.946, 0.916], dtype=np.float32)[None, None, :]
    celadon_mid = np.array([0.918, 0.940, 0.938], dtype=np.float32)[None, None, :]
    grad_t = np.clip(yy / max(0.01, top_veil_end), 0.0, 1.0)[:, None, None]
    sky_col = ivory_top * (1.0 - grad_t) + celadon_mid * grad_t

    out = img * (1.0 - top_strength * top_m) + sky_col * (top_strength * top_m)
    guard_m = np.where(
        yy <= 0.24, 1.0,
        np.where(yy >= 0.38, 0.0, 0.5 * (1.0 + np.cos(np.pi * (yy - 0.24) / 0.14)))
    )[:, None, None]
    out = np.maximum(out, sky_col * (0.88 * guard_m) + out * (1.0 - 0.88 * guard_m))
    return np.clip(out, 0.0, 0.985)


def build_bright_vertical_from_16x9(fr_1080: np.ndarray, out_w: int, out_h: int) -> np.ndarray:
    """Build seamless bright vertical cover from any 16:9 frame."""
    sky_col = np.array([0.955, 0.942, 0.914], dtype=np.float32)
    canvas = np.full((out_h, out_w, 3), sky_col)
    if out_h == 1440:
        crop_w, mid_h, y_start = 1280, 960, 290
    else:
        crop_w, mid_h, y_start = 1120, 1180, 470
    x0 = (1920 - crop_w) // 2
    sub = cv.resize(fr_1080[:, x0:x0 + crop_w, :], (out_w, mid_h), interpolation=cv.INTER_CUBIC)

    top_mean = np.mean(sub[0:24, :, :], axis=0, keepdims=True)
    top_fill = 0.55 * sky_col[None, None, :] + 0.45 * top_mean
    canvas[0:y_start, :] = top_fill
    canvas[y_start:y_start + mid_h, :] = sub
    top_blend = 96
    w_top = 0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, top_blend, dtype=np.float32)))[:, None, None]
    canvas[y_start:y_start + top_blend, :] = top_fill * (1.0 - w_top) + sub[0:top_blend, :, :] * w_top

    y_end = y_start + mid_h
    rem_bot = out_h - y_end
    if rem_bot > 0:
        ov = 140
        mirror_src = sub[-min(mid_h, rem_bot + ov + 20):, :, :][::-1, :, :]
        mirror_full = cv.resize(mirror_src, (out_w, rem_bot + ov), interpolation=cv.INTER_CUBIC)
        mirror_soft = cv.GaussianBlur(mirror_full, (31, 31), 12.0)
        t_dep = np.linspace(0.0, 1.0, rem_bot + ov, dtype=np.float32)[:, None, None]
        mist_col = np.mean(sub[-40:, :, :], axis=(0, 1), keepdims=True) * 0.65 + sky_col[None, None, :] * 0.35
        mirror_airy = mirror_soft * (1.0 - 0.32 * t_dep) + mist_col * (0.32 * t_dep)
        w_ov = 0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, ov, dtype=np.float32)))[:, None, None]
        canvas[y_end - ov:y_end, :] = canvas[y_end - ov:y_end, :] * (1.0 - w_ov) + mirror_airy[0:ov, :, :] * w_ov
        canvas[y_end:out_h, :] = mirror_airy[ov:ov + rem_bot, :, :]
    return np.clip(canvas, 0.0, 0.985)


def shift_plate_down_for_headroom(img: np.ndarray, shift_px: int = 86) -> np.ndarray:
    """Shift horizontal plate downward cleanly with seamless bright sky extension at top."""
    H_c, W_c = img.shape[:2]
    new_h = H_c - shift_px
    scaled = cv.resize(img, (W_c, new_h), interpolation=cv.INTER_CUBIC)
    out = np.zeros_like(img)
    sky_strip = np.mean(scaled[0:24, :, :], axis=0, keepdims=True)
    out[0:shift_px, :] = sky_strip
    out[shift_px:, :] = scaled
    ov = 80
    w = 0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, ov, dtype=np.float32)))[:, None, None]
    out[shift_px:shift_px + ov, :] = sky_strip * (1.0 - w) + scaled[0:ov, :, :] * w
    return np.clip(out, 0.0, 0.985)


def draw_glow_parabola(
    canvas: np.ndarray,
    y_crest: float,
    sag_px: float,
    x_pad: float = 0.06,
    rgb=(0.74, 0.55, 0.24),
    core_alpha: float = 0.72,
    glow_alpha: float = 0.24,
    thickness: int = 2,
):
    H_c, W_c = canvas.shape[:2]
    layer = np.zeros((H_c, W_c), dtype=np.float32)
    x0 = int(round(W_c * x_pad))
    x1 = int(round(W_c * (1.0 - x_pad)))
    xs = np.linspace(x0, x1, 520)
    u = (xs - W_c * 0.5) / (W_c * 0.5 * (1.0 - 2.0 * x_pad))
    ys = y_crest + sag_px * (u ** 2)
    pts = np.stack([xs, ys], axis=1).astype(np.int32)
    cv.polylines(layer, [pts], False, 1.0, thickness=thickness, lineType=cv.LINE_AA)
    xx = np.linspace(-1.0, 1.0, W_c, dtype=np.float32)[None, :]
    taper = np.clip(1.0 - np.maximum(0.0, (np.abs(xx) - 0.58) / 0.42), 0.0, 1.0)
    taper = 0.5 * (1.0 - np.cos(np.pi * taper))
    glow = cv.GaussianBlur(layer, (0, 0), 7.5) * 3.2 * taper
    core = layer * taper
    col = np.array(rgb, dtype=np.float32)[None, None, :]
    halo_col = np.array([0.99, 0.96, 0.88], dtype=np.float32)[None, None, :]
    a_g = np.clip(glow * glow_alpha, 0.0, 0.45)[:, :, None]
    a_c = np.clip(core * core_alpha, 0.0, 0.92)[:, :, None]
    canvas[:] = np.clip(canvas * (1.0 - a_g) + halo_col * a_g, 0.0, 1.0)
    canvas[:] = np.clip(canvas * (1.0 - a_c) + col * a_c, 0.0, 1.0)


@lru_cache(maxsize=64)
def render_brush_title_master(text: str, tracking_em: float = 0.10) -> Image.Image:
    """4x supersampled brush calligraphy alpha mask with custom organic diamond dot for `·`."""
    fonts = get_cover_fonts()
    size = 340
    font = ImageFont.truetype(fonts["brush"], size)
    chars = list(text)
    track_px = int(round(size * tracking_em))
    items = []
    for ch in chars:
        if ch == " ":
            items.append(("space", int(size * 0.42), None))
        elif ch == "·":
            items.append(("dot", int(size * 0.34), None))
        else:
            bb = font.getbbox(ch)
            items.append(("char", max(40, bb[2] - bb[0]), (ch, bb)))

    total_w = sum(w for _, w, _ in items) + track_px * max(0, len(items) - 1) + 80
    total_h = size + 160
    mask = Image.new("L", (total_w, total_h), 0)
    dr = ImageDraw.Draw(mask)
    x = 40
    ys_top, ys_bot = [], []
    for kind, _w, data in items:
        if kind == "char":
            _, bb = data
            ys_top.append(60 + bb[1])
            ys_bot.append(60 + bb[3])
    mid_y = int(round((min(ys_top) + max(ys_bot)) * 0.5)) if ys_top else int(total_h * 0.5)

    for kind, w, data in items:
        if kind == "char":
            ch, bb = data
            dr.text((x - bb[0], 60), ch, font=font, fill=255)
        elif kind == "dot":
            cx_d = x + w // 2
            r = int(round(size * 0.075))
            dr.polygon([(cx_d, mid_y - r), (cx_d + r, mid_y), (cx_d, mid_y + r), (cx_d - r, mid_y)], fill=238)
        x += w + track_px

    bbox = mask.getbbox()
    return mask.crop(bbox) if bbox else mask


def composite_gradient_brush(
    canvas: np.ndarray,
    mask_img: Image.Image,
    target_w: int,
    cx: float,
    cy: float,
    top_rgb=(0.09, 0.11, 0.14),
    bot_rgb=(0.19, 0.22, 0.26),
    opacity: float = 0.96,
):
    H_c, W_c = canvas.shape[:2]
    mw, mh = mask_img.size
    target_h = max(8, int(round(target_w * mh / float(mw))))
    resized = mask_img.resize((target_w, target_h), Image.Resampling.LANCZOS)
    alpha = np.asarray(resized.filter(ImageFilter.GaussianBlur(0.50)), dtype=np.float32) / 255.0 * opacity
    halo_a = np.asarray(resized.filter(ImageFilter.GaussianBlur(9.5)), dtype=np.float32) / 255.0 * 0.34

    x0 = int(round(cx - target_w * 0.5))
    y0 = int(round(cy - target_h * 0.5))
    x1, y1 = x0 + target_w, y0 + target_h
    cx0, cy0 = max(0, x0), max(0, y0)
    cx1, cy1 = min(W_c, x1), min(H_c, y1)
    if cx1 <= cx0 or cy1 <= cy0:
        return target_w, target_h

    sy0, sy1 = cy0 - y0, cy1 - y0
    sx0, sx1 = cx0 - x0, cx1 - x0
    a = alpha[sy0:sy1, sx0:sx1, None]
    ha = halo_a[sy0:sy1, sx0:sx1, None]

    t_y = np.linspace(0.0, 1.0, target_h, dtype=np.float32)[sy0:sy1, None, None]
    top_c = np.array(top_rgb, dtype=np.float32)[None, None, :]
    bot_c = np.array(bot_rgb, dtype=np.float32)[None, None, :]
    grad_col = top_c * (1.0 - t_y) + bot_c * t_y
    halo_col = np.array([0.975, 0.962, 0.935], dtype=np.float32)[None, None, :]

    patch = canvas[cy0:cy1, cx0:cx1]
    patch = patch * (1.0 - ha) + halo_col * ha
    patch = patch * (1.0 - a) + grad_col * a
    canvas[cy0:cy1, cx0:cx1] = np.clip(patch, 0.0, 1.0)
    return target_w, target_h


def composite_light_halo_text(
    canvas: np.ndarray,
    mask_img: Image.Image,
    target_w: int,
    cx: float,
    cy: float,
    rgb=(0.18, 0.19, 0.21),
    opacity: float = 0.94,
    halo_opacity: float = 0.28,
):
    H_c, W_c = canvas.shape[:2]
    mw, mh = mask_img.size
    target_h = max(4, int(round(target_w * mh / float(mw))))
    resized = mask_img.resize((target_w, target_h), Image.Resampling.LANCZOS)
    alpha = np.asarray(resized.filter(ImageFilter.GaussianBlur(0.35)), dtype=np.float32) / 255.0 * opacity
    halo = np.asarray(resized.filter(ImageFilter.GaussianBlur(5.5)), dtype=np.float32) / 255.0 * halo_opacity

    x0 = int(round(cx - target_w * 0.5))
    y0 = int(round(cy - target_h * 0.5))
    cx0, cy0 = max(0, x0), max(0, y0)
    cx1, cy1 = min(W_c, x0 + target_w), min(H_c, y0 + target_h)
    if cx1 <= cx0 or cy1 <= cy0:
        return
    sy0, sy1 = cy0 - y0, cy1 - y0
    sx0, sx1 = cx0 - x0, cx1 - x0
    a = alpha[sy0:sy1, sx0:sx1, None]
    ha = halo[sy0:sy1, sx0:sx1, None]
    col = np.array(rgb, dtype=np.float32)[None, None, :]
    halo_col = np.array([0.975, 0.962, 0.935], dtype=np.float32)[None, None, :]

    patch = canvas[cy0:cy1, cx0:cx1]
    patch = patch * (1.0 - ha) + halo_col * ha
    patch = patch * (1.0 - a) + col * a
    canvas[cy0:cy1, cx0:cx1] = np.clip(patch, 0.0, 1.0)


def draw_vermilion_seal(canvas: np.ndarray, two_chars: str, cx: float, cy: float, box_h: int = 58):
    """Draw a classical Chinese cinnabar-vermilion vertical seal stamp (`朱砂古印`)."""
    fonts = get_cover_fonts()
    H_c, W_c = canvas.shape[:2]
    box_w = int(round(box_h * 0.56))
    ss = 4
    sw, sh = box_w * ss, box_h * ss
    seal = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    dr = ImageDraw.Draw(seal)
    r = int(round(box_w * 0.14 * ss))
    dr.rounded_rectangle([0, 0, sw - 1, sh - 1], radius=r, fill=(198, 48, 36, 238))
    pad_b = max(3, int(round(2.4 * ss)))
    dr.rounded_rectangle(
        [pad_b, pad_b, sw - 1 - pad_b, sh - 1 - pad_b],
        radius=max(2, r - pad_b // 2),
        outline=(252, 245, 232, 224),
        width=max(2, int(round(1.6 * ss))),
    )

    f_size = int(round(box_w * 0.64 * ss))
    f = ImageFont.truetype(fonts["kai"], f_size)
    chars = list(two_chars)[:2]
    centers_y = [int(sh * 0.30), int(sh * 0.70)] if len(chars) == 2 else [int(sh * 0.50)]
    for ch, cy_ch in zip(chars, centers_y):
        bb = f.getbbox(ch)
        cw_g, ch_g = bb[2] - bb[0], bb[3] - bb[1]
        tx = (sw - cw_g) // 2 - bb[0]
        ty = cy_ch - ch_g // 2 - bb[1]
        dr.text((tx, ty), ch, font=f, fill=(252, 246, 235, 248))

    seal_sm = seal.resize((box_w, box_h), Image.Resampling.LANCZOS)
    arr = np.asarray(seal_sm, dtype=np.float32) / 255.0
    x0 = int(round(cx - box_w * 0.5))
    y0 = int(round(cy - box_h * 0.5))
    cx0, cy0 = max(0, x0), max(0, y0)
    cx1, cy1 = min(W_c, x0 + box_w), min(H_c, y0 + box_h)
    if cx1 <= cx0 or cy1 <= cy0:
        return
    sub = arr[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0]
    a = sub[..., 3:4]
    canvas[cy0:cy1, cx0:cx1] = np.clip(canvas[cy0:cy1, cx0:cx1] * (1.0 - a) + sub[..., :3] * a, 0.0, 1.0)


def apply_poetic_typography(canvas: np.ndarray, ep: dict, mode: str) -> np.ndarray:
    """Apply the unified bright morning-light Oriental poetic brush-calligraphy typography layout."""
    fonts = get_cover_fonts()
    W_c = canvas.shape[1]
    cx = W_c * 0.5

    m_top = eng.render_text_master(f"一 眼 故 乡   ·   20 秒 33 镜   ·   {ep['ep']}", fonts["light"], tracking_em=0.14)
    m_title = render_brush_title_master(ep["title"], tracking_em=0.10)
    m_verse = eng.render_text_master(ep["verse"], fonts["kai"], tracking_em=0.10)

    top_ink = (0.33, 0.30, 0.26)
    verse_ink = (0.18, 0.19, 0.21)
    arc_rgb = (0.74, 0.55, 0.24)

    if mode == "16x9":
        canvas = unify_bright_morning_sky(canvas, top_veil_end=0.45, top_strength=0.60)
        draw_glow_parabola(canvas, y_crest=362.0, sag_px=72.0, x_pad=0.08, rgb=arc_rgb, core_alpha=0.72, glow_alpha=0.24, thickness=2)
        composite_light_halo_text(canvas, m_top, eng.width_for_height(m_top, 20.0, 720), cx=cx, cy=74.0, rgb=top_ink, opacity=0.88, halo_opacity=0.24)
        tw = eng.width_for_height(m_title, 120.0, 920)
        res = composite_gradient_brush(canvas, m_title, tw, cx=cx - 20.0, cy=176.0)
        draw_vermilion_seal(canvas, ep["seal"], cx=cx - 20.0 + res[0] * 0.5 + 34.0, cy=168.0, box_h=74)
        composite_light_halo_text(canvas, m_verse, eng.width_for_height(m_verse, 34.0, 980), cx=cx, cy=286.0, rgb=verse_ink, opacity=0.94, halo_opacity=0.30)
    elif mode == "4x3":
        canvas = unify_bright_morning_sky(canvas, top_veil_end=0.45, top_strength=0.60)
        draw_glow_parabola(canvas, y_crest=362.0, sag_px=64.0, x_pad=0.06, rgb=arc_rgb, core_alpha=0.72, glow_alpha=0.24, thickness=2)
        composite_light_halo_text(canvas, m_top, eng.width_for_height(m_top, 20.0, 660), cx=cx, cy=74.0, rgb=top_ink, opacity=0.88, halo_opacity=0.24)
        tw = eng.width_for_height(m_title, 114.0, 820)
        res = composite_gradient_brush(canvas, m_title, tw, cx=cx - 18.0, cy=176.0)
        draw_vermilion_seal(canvas, ep["seal"], cx=cx - 18.0 + res[0] * 0.5 + 32.0, cy=168.0, box_h=70)
        composite_light_halo_text(canvas, m_verse, eng.width_for_height(m_verse, 32.0, 880), cx=cx, cy=286.0, rgb=verse_ink, opacity=0.94, halo_opacity=0.30)
    elif mode == "3x4":
        canvas = unify_bright_morning_sky(canvas, top_veil_end=0.44, top_strength=0.62)
        draw_glow_parabola(canvas, y_crest=478.0, sag_px=74.0, x_pad=0.05, rgb=arc_rgb, core_alpha=0.72, glow_alpha=0.24, thickness=2)
        composite_light_halo_text(canvas, m_top, eng.width_for_height(m_top, 20.0, 680), cx=cx, cy=118.0, rgb=top_ink, opacity=0.88, halo_opacity=0.24)
        tw = eng.width_for_height(m_title, 126.0, 760)
        res = composite_gradient_brush(canvas, m_title, tw, cx=cx - 18.0, cy=240.0)
        draw_vermilion_seal(canvas, ep["seal"], cx=cx - 18.0 + res[0] * 0.5 + 30.0, cy=232.0, box_h=72)
        composite_light_halo_text(canvas, m_verse, eng.width_for_height(m_verse, 32.0, 860), cx=cx, cy=366.0, rgb=verse_ink, opacity=0.94, halo_opacity=0.30)
    elif mode == "9x16":
        canvas = unify_bright_morning_sky(canvas, top_veil_end=0.45, top_strength=0.66)
        draw_glow_parabola(canvas, y_crest=675.0, sag_px=80.0, x_pad=0.05, rgb=arc_rgb, core_alpha=0.72, glow_alpha=0.24, thickness=2)
        composite_light_halo_text(canvas, m_top, eng.width_for_height(m_top, 21.0, 700), cx=cx, cy=308.0, rgb=top_ink, opacity=0.88, halo_opacity=0.24)
        tw = eng.width_for_height(m_title, 134.0, 780)
        res = composite_gradient_brush(canvas, m_title, tw, cx=cx - 18.0, cy=438.0)
        draw_vermilion_seal(canvas, ep["seal"], cx=cx - 18.0 + res[0] * 0.5 + 32.0, cy=430.0, box_h=76)
        composite_light_halo_text(canvas, m_verse, eng.width_for_height(m_verse, 33.0, 880), cx=cx, cy=568.0, rgb=verse_ink, opacity=0.94, halo_opacity=0.30)

    return np.clip(canvas, 0.0, 1.0)


def ensure_qwen_plate(
    ep: dict,
    orient: str,
    cache_dir: Path,
    force: bool = False,
    seed_offset: int = 0,
    comfy_url: str | None = None,
) -> np.ndarray:
    gw, gh = (1344, 768) if orient == "h" else (960, 1440)
    tw, th = (1920, 1080) if orient == "h" else (1080, 1620)
    cache_dir.mkdir(parents=True, exist_ok=True)
    conformed = cache_dir / f"{ep['key']}_{orient}_{tw}x{th}.png"
    if not conformed.exists() or force:
        seed = ep["seed"] + (0 if orient == "h" else 50) + seed_offset
        prompt = ep["prompt_h"] if orient == "h" else ep["prompt_v"]
        print(f"[Qwen-Image 2.1 Bright] Generating {ep['ep']} {orient} cover plate ({gw}x{gh}, seed={seed})...", flush=True)
        wf = build_qwen_graph(gw, gh, prompt, seed, f"{ep['key']}_{orient}", comfy_url=comfy_url)
        files = zcm.submit_comfy_workflow(wf, cache_dir, f"{ep['key']}_{orient}_raw", timeout=600, comfy_url=comfy_url)
        imgs = [Path(f) for f in files if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
        assert imgs, f"No image returned for {ep['key']}_{orient}"
        zcm.conform_aspect_image(imgs[0], conformed, tw, th)
    bgr = cv.imread(str(conformed))
    return grade_bright_poetic(cv.cvtColor(bgr, cv.COLOR_BGR2RGB).astype(np.float32) / 255.0)


def build_bright_9x16_from_v(bg_v: np.ndarray) -> np.ndarray:
    bg_9x16 = np.zeros((1920, 1080, 3), dtype=np.float32)
    sky_ivory = np.array([0.958, 0.945, 0.916], dtype=np.float32)[None, None, :]
    top_m = np.mean(bg_v[0:24, :, :], axis=0, keepdims=True)
    top_fill = 0.45 * sky_ivory + 0.55 * top_m
    bg_9x16[0:180, :] = top_fill
    bg_9x16[180:1800, :] = bg_v
    ov_t = 80
    wt = 0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, ov_t, dtype=np.float32)))[:, None, None]
    bg_9x16[180:180 + ov_t, :] = top_fill * (1.0 - wt) + bg_v[0:ov_t, :, :] * wt

    ov_b = 96
    bot_mir = cv.resize(bg_v[-200:, :, :][::-1, :, :], (1080, 120 + ov_b), interpolation=cv.INTER_CUBIC)
    bot_mir = cv.GaussianBlur(bot_mir, (29, 29), 11.0)
    t_b = np.linspace(0.0, 1.0, 120 + ov_b, dtype=np.float32)[:, None, None]
    bot_mist = np.mean(bg_v[-40:, :, :], axis=(0, 1), keepdims=True) * 0.72 + sky_ivory * 0.28
    bot_airy = bot_mir * (1.0 - 0.28 * t_b) + bot_mist * (0.28 * t_b)
    wb = 0.5 * (1.0 - np.cos(np.pi * np.linspace(0.0, 1.0, ov_b, dtype=np.float32)))[:, None, None]
    bg_9x16[1800 - ov_b:1800, :] = bg_9x16[1800 - ov_b:1800, :] * (1.0 - wb) + bot_airy[0:ov_b, :, :] * wb
    bg_9x16[1800:1920, :] = bot_airy[ov_b:, :, :]
    return np.clip(bg_9x16, 0.0, 0.985)


def ep_entry_from_spec(spec) -> dict:
    meta = spec.META
    city = meta["city_display"]
    short = meta["short_cn"]
    t1, t2 = meta["act2_titles"][0][0], meta["act2_titles"][1][0]
    return {
        "season": 2,
        "ep": meta["ep_id"],
        "key": meta["ep_id"].lower(),
        "slug": meta["slug"],
        "title": meta.get("cover_title", city),
        "seal": meta.get("cover_seal", short[:2]),
        "verse": meta.get("cover_verse", f"{t1}  ·  {t2}"),
        "seed": int(meta.get("seed_base", 9000)) + 771,
        "prompt_h": meta.get(
            "cover_prompt_h",
            f"16:9横幅明亮晴空晨曦唯美风景电影画面，展现中国{city}最具代表性的地标古建与碧水晴岚，主体严格低于画面42%。" + _STYLE_BRIGHT_COMMON,
        ),
        "prompt_v": meta.get(
            "cover_prompt_v",
            f"2:3竖幅明亮晴空晨曦电影海报背景，展现中国{city}最具代表性的地标古建与碧水倒影，主体严格低于画面43%。" + _STYLE_BRIGHT_COMMON,
        ),
    }


def main():
    ap = argparse.ArgumentParser(description="Build unified bright poetic brush-calligraphy covers (16:9, 4:3, 3:4, 9:16)")
    ap.add_argument("--eps", nargs="*", default=[], help="Optional subset keys e.g. ep07 ep08")
    ap.add_argument("--spec", nargs="*", default=[], help="Optional custom V5 city spec file(s)")
    ap.add_argument("--output-dir", help="Root output directory (default: ./output or $CITY_ARC_OUTPUT_DIR)")
    ap.add_argument("--comfy-url", help="Override ComfyUI URL")
    ap.add_argument("--force", action="store_true", help="Regenerate Qwen-Image 2.1 background plates")
    ap.add_argument("--seed-offset", type=int, default=0)
    args = ap.parse_args()

    out_root = Path(args.output_dir or os.environ.get("CITY_ARC_OUTPUT_DIR") or (REPO_ROOT / "output")).expanduser().resolve()
    cache_dir = out_root / "_cover_plates_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)

    targets: list[dict] = []
    if args.spec:
        for sp in args.spec:
            targets.append(ep_entry_from_spec(eng.load_spec_from_file(sp)))
    else:
        targets = [e for e in EPISODES if (not args.eps or e["key"] in args.eps)]

    need_comfy = any(
        args.force
        or not (cache_dir / f"{e['key']}_h_1920x1080.png").exists()
        or not (cache_dir / f"{e['key']}_v_1080x1620.png").exists()
        for e in targets
    )
    if need_comfy:
        ok = zcm.ensure_comfyui_server(auto_start=True, wait_seconds=120, comfy_url=args.comfy_url)
        if not ok:
            raise RuntimeError(f"ComfyUI server is unreachable at {zcm.get_comfy_url(args.comfy_url)}")
        eng.comfy_free_vram(comfy_url=args.comfy_url)

    fonts = get_cover_fonts()
    lbl_font = ImageFont.truetype(fonts["kai"], 16)

    for ep in targets:
        proj_dir = out_root / ep["slug"]
        out_dir = proj_dir / "douyin_publish"
        out_dir.mkdir(parents=True, exist_ok=True)
        v4_dir = proj_dir / "work" / "v4_lock"
        v4_dir.mkdir(parents=True, exist_ok=True)

        bg_16x9 = ensure_qwen_plate(ep, "h", cache_dir, force=args.force, seed_offset=args.seed_offset, comfy_url=args.comfy_url)
        # Auto-headroom guard for horizontal cover calligraphy band (Y=120..385px)
        u8_c = np.clip(np.rint(bg_16x9 * 255.0), 0, 255).astype(np.uint8)
        g_c = cv.cvtColor(u8_c, cv.COLOR_RGB2GRAY).astype(np.float32) / 255.0
        ed_c = np.hypot(cv.Sobel(g_c, cv.CV_32F, 1, 0, ksize=3) / 4.0, cv.Sobel(g_c, cv.CV_32F, 0, 1, ksize=3) / 4.0)
        if float(np.percentile(ed_c[0:24, 560:1360], 95)) < 0.045:
            hits_c = np.where(np.percentile(ed_c[110:395, 560:1360], 96, axis=1) > 0.06)[0]
            if len(hits_c):
                y_first = 110 + int(hits_c[0])
                sh_px = min(96, max(24, 405 - y_first))
                bg_16x9 = shift_plate_down_for_headroom(bg_16x9, shift_px=sh_px)

        bg_4x3 = bg_16x9[:, 240:1680, :].copy()
        bg_v = ensure_qwen_plate(ep, "v", cache_dir, force=args.force, seed_offset=args.seed_offset, comfy_url=args.comfy_url)
        bg_3x4 = bg_v[0:1440, :, :].copy()
        bg_9x16 = build_bright_9x16_from_v(bg_v)

        c1 = apply_poetic_typography(bg_16x9.copy(), ep, "16x9")
        c2 = apply_poetic_typography(bg_4x3.copy(), ep, "4x3")
        c3 = apply_poetic_typography(bg_3x4.copy(), ep, "3x4")
        c4 = apply_poetic_typography(bg_9x16.copy(), ep, "9x16")

        p1 = out_dir / "cover_01_横版16x9_诗意书法统一主封面.jpg"
        p2 = out_dir / "cover_02_横版4x3_诗意书法防裁切封面.jpg"
        p3 = out_dir / "cover_03_主页竖版3x4_诗意书法统一封面.jpg"
        p4 = out_dir / "cover_04_竖版9x16_诗意书法满屏竖屏封面.jpg"
        for img_f, path in ((c1, p1), (c2, p2), (c3, p3), (c4, p4)):
            Image.fromarray(np.clip(np.rint(img_f * 255.0), 0, 255).astype(np.uint8)).save(path, quality=96)

        sheet = Image.new("RGB", (1440, 1080), (236, 234, 228))
        dr = ImageDraw.Draw(sheet)
        for (lbl, fp), (bx, by, bw, bh) in zip(
            [("16:9 横版主封面", p1), ("4:3 防裁切封面", p2), ("3:4 主页统一封面", p3), ("9:16 竖屏安全区封面", p4)],
            [(0, 0, 720, 540), (720, 0, 720, 540), (0, 540, 720, 540), (720, 540, 720, 540)],
        ):
            im = Image.open(fp).convert("RGB")
            im.thumbnail((bw - 24, bh - 44), Image.Resampling.LANCZOS)
            sheet.paste(im, (bx + (bw - im.width) // 2, by + 34 + (bh - 44 - im.height) // 2))
            dr.rectangle([bx + 8, by + 6, bx + bw - 8, by + 30], fill=(224, 220, 212))
            dr.text((bx + 16, by + 9), f"{ep['ep']} {lbl} ({im.size})", font=lbl_font, fill=(44, 42, 38))
        sheet.save(v4_dir / "_qa_douyin_covers_preview.jpg", quality=92)
        print(f"[Bright Poetic Covers] {ep['ep']} {ep['title']} -> 4 unified covers saved!", flush=True)

    ready = [e for e in targets if (out_root / e["slug"] / "douyin_publish" / "cover_03_主页竖版3x4_诗意书法统一封面.jpg").exists()]
    if len(ready) >= 2:
        cw, ch, gap, pad = 540, 720, 14, 24
        cols = min(3, len(ready))
        rows = math.ceil(len(ready) / cols)
        wall = Image.new("RGB", (pad * 2 + cw * cols + gap * (cols - 1), pad * 2 + ch * rows + gap * (rows - 1)), (236, 234, 228))
        for i, ep in enumerate(ready):
            im = Image.open(out_root / ep["slug"] / "douyin_publish" / "cover_03_主页竖版3x4_诗意书法统一封面.jpg").convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
            wall.paste(im, (pad + (i % cols) * (cw + gap), pad + (i // cols) * (ch + gap)))
        out_wall = out_root / "_qa_poetic_covers_wall.jpg"
        wall.save(out_wall, quality=94)
        print(f"[DONE] Saved Poetic Cover Wall ({len(ready)} eps) -> {out_wall}", flush=True)


if __name__ == "__main__":
    main()
