---
name: city-arc-film
description: Produces 20-second 33-shot parabolic arc-locked city showcase films with 87.5% bright daytime framing, 44pt/17.5pt zero-overlap curved bilingual subtitles, a two-stage chord-locked outro, 6 hard QA gates, and Douyin dual-ratio deliverables at zero marginal API cost. Use when the user asks to create a city promotional short film, a 20s 33-shot arc-lock video, a hometown series episode, or run the City Arc Film V5 production workflow.
---

# City Arc Film V5（《一眼故乡 · 20秒33镜》标准制片技能）

本技能指导智能体从一座城市名称出发，按 **V5 零成本工业级标准** 端到端产出：`1920×1080 @ 24fps` 电影原画母片（`20.000s / 480帧 / 33镜`）、抖音横竖双版成片、4 张统一明亮晴岚晨曦诗意书法封面及方案 A 发布文案，且全部通过 **6 道自动化硬门禁** 与逐镜视觉复核。

---

## 标准 8 阶段制片清单

开工时复制并逐项推进以下检查表：

```text
City Arc Film V5 Progress:
- [ ] Stage 1: 调研城市 32 处凸弧地标，编写 V5 配置并运行 `--check`
- [ ] Stage 2: 初始化项目工作区、开源字体与 20.000s 节拍参考音轨
- [ ] Stage 3: 零成本生成 32 张大留白凸弧底图，肉眼审查 `plates_contact_sheet.jpg`
- [ ] Stage 4: 生成 13 段动态镜头并升格至 1080p @ 24fps
- [ ] Stage 5: 运行 97 列 CIE-Lab 抛物线自动锁弧（`Y = 50.50%`）
- [ ] Stage 6: 渲染 480 帧母片（44pt/17.5pt 零遮挡弧形双语字幕 + 两段式片尾）
- [ ] Stage 7: 通过 6 道硬门禁质检并肉眼复核 `contact_sheet.jpg` 与 `key_transitions_strip.jpg`
- [ ] Stage 8: 打包抖音 16:9 / 9:16、明亮诗意四比例封面、发布文案与验收报告
```

---

## 执行步骤

### Stage 1：城市地标策划与 V5 配置校验

1. 围绕目标城市精选 **32 处高辨识度真实地标/风物**（山海云海、跨水白弧桥、湿地飞鸟、古建城墙、非遗茶酒特写、古建营造图、青绿山水长卷、破晓镜面落版等），确保天然具备**向上大凸弧剪影**。
2. 基于 `templates/city_config_template.py` 新建 `examples/specs/epXX_<city>.py`，严格遵守 [references/v5-visual-subtitle-spec.md](references/v5-visual-subtitle-spec.md) 与 [references/33-shot-beat-grid.md](references/33-shot-beat-grid.md)：
   - **明亮白昼主调**：至少 `28/32 (87.5%)` 为晴空/晨曦/暖玉宣纸亮景（`dark_text=True`），仅在 `s06, s09, s11, s24` 保留 4 镜当地最标志性的璀璨夜灯（`dark_text=False`）。
   - **大留白零遮挡提示词**：所有主体严格收束于下半屏（`Y >= 50%`），**上半屏 `Y = 0%..48%` 必须 100% 纯净无树枝/无飞鸟/无钢桁架**；窄高居中尖塔（钟楼/宝塔）设置 `split_spire=True`。
   - **静水微推防定格**：片尾镜 `s32` 默认设置 `vpush=0.035`。
3. 校验配置合规性（必须返回 `"ok": true`）：
   ```bash
   python templates/city_config_template.py --spec examples/specs/epXX_<city>.py
   ```

### Stage 2：初始化工作区与开源基础资产

首次运行前，先准备开源 SIL-OFL 字体与无版权 20.000s 33 拍参考音频（支持用 `--audio` 替换为自有 20.000s BGM）：

```bash
python scripts/bootstrap_assets.py --download-fonts --gen-guide-audio
python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --init
```

### Stage 3：零成本生成 32 张大留白底图与初审

遵循 `skills/zero-cost-media/SKILL.md` 的零成本双路径二选一：

- **Tier 1（订阅免费生图工具）**：使用智能体内置订阅生图工具生成 32 张图，保存映射 JSON 后执行无拉伸规整：
  ```bash
  python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --conform-plates --map-json plates_map.json
  ```
- **Tier 2（本地 ComfyUI `Qwen-Image 2.1` 离线全自动批量出图）**：
  ```bash
  python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --gen-plates-comfy
  ```

**必做视觉检查**：读取 `output/<slug>/work/v4_lock/plates_contact_sheet.jpg`。若个别镜头上半屏 `Y = 0%..48%` 出现树枝、飞鸟或过高屋檐遮挡，仅对该镜定向重绘：

```bash
python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --gen-plates-comfy --shots s05 s15 --force --seed-offset 202
```

### Stage 4–7：动态视频、锁弧、渲染与 6 道硬门禁闭环

一键执行 13 段 Wan 2.2 动态镜头 -> CIE-Lab 抛物线锁弧 -> V5 渲染 -> 6 道硬门禁质检：

```bash
python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --gen-videos --lock --render --audit
```

**必做双审（严禁跳过）**：
1. 确认 `output/<slug>/work/v4_lock/qa_gates.json` 中 **`all_pass: true`**（6/6 全绿）：
   - **Gate 1**：原声音画对齐 `corr >= 0.995`、`lag <= 1.0ms`、`20.000s ± 0.08s`
   - **Gate 2**：精确 `480` 帧、31 处硬切 `max_cut_frame_err == 0`
   - **Gate 3**：CIE-Lab 锁弧 `median Y = 50.5% ± 0.3%`、`IQR <= 0.5%`
   - **Gate 4**：9 大长镜流畅无定格（`mean_mae >= 0.25`、`near_zero_steps <= 3`）
   - **Gate 5**：全片含两段片尾 `min_wcag >= 5.5`
   - **Gate 6**：33 镜字幕零遮挡 `max_p95_edge <= 0.10`
2. 用视觉读取工具复核 `contact_sheet.jpg`（逐镜确认弧形双语字幕绝不触碰建筑/山峰/树枝）与 `key_transitions_strip.jpg`（重点复核 `f398`「这 里 是 / THIS IS...」与 `f436`「城市名」双帧净空居中）。
3. 若任何门禁失败或肉眼发现轻微遮挡，按 [references/troubleshooting-playbook.md](references/troubleshooting-playbook.md) 定向修复后重跑 `--lock --render --audit`。

### Stage 8：抖音双版打包、晴岚晨曦四封面与验收报告

```bash
python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --douyin
python engine/build_unified_poetic_covers.py --spec examples/specs/epXX_<city>.py
```

复核 `output/<slug>/work/v4_lock/_qa_douyin_covers_preview.jpg` 与 `_qa_douyin_9x16_preview.jpg`，即可直接交付或发布。

---

## 详细参考文档

- V5 视觉、双语弧形字幕与两段式片尾精确参数：[references/v5-visual-subtitle-spec.md](references/v5-visual-subtitle-spec.md)
- 480 帧 33 镜音乐切点表与 13 动/19 静槽位设计：[references/33-shot-beat-grid.md](references/33-shot-beat-grid.md)
- 18 城量产排障与门禁修复手册：[references/troubleshooting-playbook.md](references/troubleshooting-playbook.md)
