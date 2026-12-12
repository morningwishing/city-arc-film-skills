---
name: poetic-city-covers
description: Generates unified bright Oriental morning-light brush-calligraphy video covers across 4 aspect ratios (16:9, 4:3, 3:4, 9:16), semi-abstract nationwide series collection covers, and standardized Douyin titles, descriptions, and 5-tag publishing packs. Use when creating city video covers, unifying a Douyin profile grid, generating collection covers, or writing series publishing copy.
---

# Poetic City Covers（晴岚晨曦诗意书法封面与发布包技能）

本技能为《一眼故乡 · 20秒33镜》系列提供**全集视觉高度统一的明亮东方美学封面**与**抖音高互动发布文案**，确保主页三列 `3:4` 网格整齐划一、标题与诗句清晰可读且零遮挡。

---

## 一、统一明亮诗意视觉规范（晴岚晨曦色系）

1. **色彩基调**：全面弃用沉重暗黑夜景背景，统一采用 **晴岚晨曦 · 暖玉天青明亮色系**（上半 `42%` 暖白玉至淡天青柔和留白，保证深墨大字达到 WCAG AAA 级可读性；下半 `56%` 阳光通透的当地标志性古建/山水与清澈倒影）。
2. **四层东方排版系统**（由 `engine/build_unified_poetic_covers.py` 自动合成）：
   - **顶眉**：细宋字距排印 `一 眼 故 乡   ·   20 秒 33 镜   ·   EPXX`；
   - **主标题**：`4×` 超采样松烟浓墨渐变行书/毛笔大字城市名（自动用菱形朱点替代 `·`，杜绝豆腐块）；
   - **朱砂古印**：城市二字古称竖排朱砂方印（如 `[长安]`、`[姑苏]`、`[京华]`、`[丝路]`）；
   - **七言诗题 + 琥珀金抛物锁弧**：霞鹜文楷七言对句，下方以淡雅流金抛物线呼应正片 `Y = 50.5%` 视觉母题。
3. **四比例全适配 + 自动净空护卫**：
   - `cover_01`（`1920×1080` 16:9 横版主封面）
   - `cover_02`（`1440×1080` 4:3 横版防裁切封面）
   - `cover_03`（`1080×1440` 3:4 抖音主页三列统一封面）
   - `cover_04`（`1080×1920` 9:16 竖屏安全区满屏封面，文字严格置于 `Y = 250..1540` 避开抖音上下 UI）

---

## 二、常用生成命令

### 1. 生成单集或多集四比例明亮诗意封面（原生横竖双构图）

```bash
# 为内置示例城市生成四比例封面及对比预览墙
python engine/build_unified_poetic_covers.py --eps ep07 ep08

# 为自定义新城市 spec 生成四比例封面
python engine/build_unified_poetic_covers.py --spec examples/specs/epXX_<city>.py
```

若个别封面建筑偏高，引擎内置自动顶部净空检测（`shift_plate_down_for_headroom`）会平滑下移画面并用纯净晨空延展顶部。

### 2. 生成全系列抽象《千里江山》合集封面（1:1 / 16:9 / 3:4 / 宋韵宣纸）

```bash
python engine/build_collection_covers.py
```

> 合集封面采用**半抽象《千里江山》青绿群山与大凸弧江河**，不具象指向任何单一城市，概括全国大好河山意境。

---

## 三、抖音标准化发布文案规范（方案 A）

- **标题公式（严格 `<= 30` 字）**：
  `一眼故乡·第X集｜<6字以内地域意象>，20秒33镜你能认出几处？`
- **最高流量 5 标签公式**：
  `#<城市名> #大美中国 #gemini #AI视频 #Opus55`
- **置顶互动考卷**：由 `engine/series_batch_engine.py --douyin` 自动汇总全部 32 处地标 `short_label`，生成可直接复制的 `03_抖音发布文案_话题标签与置顶互动指南.md`。
