# City Arc Film Skills · 《一眼故乡 · 20秒33镜》标准工作流与多智能体技能库

> **A Standardized Zero-Cost AI Workflow & Multi-Agent Skill Library for 20-Second, 33-Shot Parabolic Arc-Locked City Aesthetic Films (V5)**
>
> 面向 **Antigravity / Claude Code / Codex / Cursor / ComfyUI** 的开源工业级短片制片技能库与工作流引擎。
> 只需输入一座城市名，AI 智能体即可按 **V5 标准** 全自动完成：**32 处凸弧地标策划 → 零成本大留白底图 → 13 段动态镜头 → 97 列 CIE-Lab 抛物线自动锁弧（`Y = 50.50%`）→ `44pt/17.5pt` 零遮挡双语弧形字幕 → 「这里是 → 城市名」两段式和弦片尾 → 6 道自动化硬门禁质检 → 抖音横竖双版与晴岚晨曦四比例诗意书法封面**，全流程外部 API 边际成本严格为 **`¥0.00`**。

---

## ✨ 实战成果一览（18 城量产验证 · 6 门禁全绿）

### 1. 晴岚晨曦 · 统一明亮东方诗意书法封面墙（12 城 3:4 主页效果）

![12城统一明亮诗意书法封面墙](docs/assets/showcase_season2_12cities_covers.jpg)

### 2. EP07 西安 V5 标杆成片：33 镜零遮挡双语弧形字幕总览

![EP07西安33镜成片总览](docs/assets/showcase_ep07_xian_33shots_contact.jpg)

### 3. 97 列 CIE-Lab 抛物线自动锁弧检测（`Y = 50.50%`，`IQR = 0.000%`）

![CIE-Lab抛物线自动锁弧质检图](docs/assets/showcase_ep07_xian_arc_lock_study.jpg)

### 4. 片尾两段式音乐和弦卡点落版（`f398`「这里是」→ `f436`「西 安」绽放）

![两段式和弦卡点片尾关键帧](docs/assets/showcase_ep07_xian_outro_transitions.jpg)

---

## 🧭 标准化 8 阶段零成本流水线架构

```mermaid
flowchart LR
    S1["1. 城市32地标策划<br/>templates/city_config_template.py --check"] --> S2["2. 工作区与资产初始化<br/>bootstrap_assets.py + --init"]
    S2 --> S3["3. 32张大留白底图 (¥0)<br/>Tier1 订阅生图 / Tier2 ComfyUI Qwen-Image 2.1"]
    S3 --> S4["4. 13段动态视频 (¥0)<br/>ComfyUI Wan 2.2 14B 4步 + 24fps 1080p"]
    S4 --> S5["5. CIE-Lab 抛物线锁弧<br/>Y=50.50% + 顶部纯天空延展"]
    S5 --> S6["6. V5 480帧母片渲染<br/>44pt/17.5pt 零遮挡双语字幕 + 两段式片尾"]
    S6 --> S7["7. 6道自动化硬门禁<br/>qa_gates.json (all_pass=true)"]
    S7 --> S8["8. 抖音双版 + 四比例诗意封面<br/>16:9 / 9:16 + 方案A文案与验收报告"]
```

核心技术细节详见 [docs/WORKFLOW_ARCHITECTURE.md](docs/WORKFLOW_ARCHITECTURE.md) 与声明式流水线 [workflows/pipeline/city_episode_workflow.yaml](workflows/pipeline/city_episode_workflow.yaml)。

---

## 📦 仓库包含内容

| 模块 | 路径 | 说明 |
| :--- | :--- | :--- |
| **多智能体技能库** | `skills/city-arc-film/`<br/>`skills/zero-cost-media/`<br/>`skills/poetic-city-covers/` | 遵循标准 `SKILL.md` 渐进式披露规范，内置 V5 视觉字幕手册、33 镜切点表与 18 城实战排障指南 |
| **ComfyUI 标准流** | `workflows/comfyui/*.json` | 开箱即用的 `Qwen-Image 2.1`（底图/封面）与 `Wan 2.2 14B Q8_0` 4 步加速 I2V 标准 API 工作流及 [模型清单](workflows/comfyui/MODELS.md) |
| **多智能体编排流** | `workflows/pipeline/` | 8 阶段标准流水线 YAML 声明 + Antigravity `run_workflow` 多城并行编排脚本 |
| **跨平台核心引擎** | `engine/` | 去硬编码、支持 Windows/macOS/Linux 的零成本媒体路由、CIE-Lab 锁弧渲染、6 门禁硬审与诗意书法封面引擎 |
| **模板与 12 城实例** | `templates/` + `examples/specs/` | V5 可复用分镜模板（带 `--check` 校验器）+ 西安、苏州、北京、重庆、杭州、上海、南京、成都、武汉、洛阳、泉州、敦煌 12 套完整配置 |
| **资产引导与冒烟测试** | `scripts/` | 一键拉取 SIL-OFL 开源字体、合成无版权 20.000s 33 拍和弦导轨 WAV、离线 6 门禁端到端冒烟测试 |

---

## 🤖 多智能体平台安装方式

本仓库同时兼容主流 AI Coding / Creative Agent 生态：

### 方式 1：通用 Agent Skills CLI（`skills.sh`）
```bash
npx skills add morningwishing/city-arc-film-skills
```

### 方式 2：Claude Code / Codex 插件市场
```bash
# 添加本仓库为插件源并安装 city-arc-film 插件
codex plugin marketplace add https://github.com/morningwishing/city-arc-film-skills.git --ref main
codex plugin add city-arc-film@city-arc-film-skills
```

### 方式 3：Antigravity 插件 / 工作区
- **作为工作区直接打开**：`git clone` 后直接打开本仓库，`AGENTS.md` 与 `skills/` 自动生效；
- **作为全局插件安装**：将本仓库复制或软链至 `~/.gemini/config/plugins/city-arc-film/`（根目录已配置标准 `plugin.json`、`assets/logo.svg`、`skills/`、`rules/AGENTS.md`）。

### 方式 4：Cursor
直接 `git clone` 并在 Cursor 中打开，`.cursor/rules/city-arc-v5-spec.mdc` 会自动生效；也可将 `skills/*` 复制至 `~/.cursor/skills/`。

---

## 🚀 3 步快速上手（含无 GPU 30 秒离线验证）

### 环境依赖
- **Python 3.10+** + **FFmpeg**（确保 `ffmpeg` 在系统 `PATH` 中）
- （可选，仅 Tier-2 本地生图/生视频需要）**ComfyUI** + 16GB VRAM GPU，详见 [workflows/comfyui/MODELS.md](workflows/comfyui/MODELS.md)

### Step 1：安装依赖并初始化开源字体与 20.000s 导轨音频
```bash
git clone https://github.com/morningwishing/city-arc-film-skills.git
cd city-arc-film-skills
pip install -r requirements.txt

# 下载 SIL-OFL 开源字体（Noto Serif SC / 霞鹜文楷 / 马善政毛笔）并合成无版权 20.000s 33拍导轨 WAV
python scripts/bootstrap_assets.py --download-fonts --gen-guide-audio
```
> 若本机已安装中文字体，也可使用 `--copy-system-fonts` 极速离线初始化；如需使用自定义 20.000s BGM，运行引擎时传入 `--audio path/to/your_20s.wav` 即可。

### Step 2：运行无 GPU 离线全链路 6 门禁冒烟测试（< 30 秒）
无需显卡和 ComfyUI，立即验证本地环境、CIE-Lab 锁弧、44pt/17.5pt 弧形双语字幕、6 道硬门禁与四比例诗意封面全部跑通：
```bash
python engine/zero_cost_media.py --self-test
python scripts/smoke_test_pipeline.py
```

### Step 3：一键生成一集真实城市短片（以内置 `EP07 西安` 或自定义城市为例）
```bash
# 校验 V5 配置合规性
python templates/city_config_template.py --spec examples/specs/ep07_xian.py

# 启动本地 ComfyUI (默认 http://127.0.0.1:8188，可通过 COMFYUI_URL 指定局域网主机) 后一键全流程制作：
python scripts/run_city_pipeline.py --ep ep07 --mode full

# 或使用 Tier-1 订阅生图工具先产出 32 张底图，再接力动态视频、锁弧渲染与打包：
python scripts/run_city_pipeline.py --spec examples/specs/ep07_xian.py --mode from-plates --map-json plates_map.json
```

---

## 🛡️ 6 道自动化硬门禁（Hard QA Gates）

每集渲染完成后，`engine/series_batch_engine.py --audit` 自动执行 6 项量化检验并输出 `qa_gates.json`，任一不达标即以非零退出码阻断发布：

| 门禁 | 检验项 | 通过阈值 |
| :--- | :--- | :--- |
| **Gate 1** | 原声音画同步对齐 | 互相关 `corr >= 0.995`、`\|lag_ms\| <= 1.0 ms`、时长 `20.000s ± 0.08s` |
| **Gate 2** | 33 镜逐帧硬切精度 | 总帧数 `== 480f`、31 处切点最大误差 `max_cut_frame_err == 0` |
| **Gate 3** | CIE-Lab 抛物线锁弧精度 | `median Y = 50.5% ± 0.3%`、四分位距 `IQR <= 0.5%` |
| **Gate 4** | 9 大长镜头运动流畅度 | 所有 `>= 18f` 长镜 `mean_mae >= 0.25` 且 `near_zero_steps <= 3` |
| **Gate 5** | 双语与两段片尾 WCAG 对比度 | 全片含 `f398`/`f436` 片尾最低对比度 `min_wcag >= 5.5`（实测普遍 `> 13.0` AAA 级） |
| **Gate 6** | 33 镜字幕零遮挡硬门禁 | `21×21` 膨胀障碍图检测 `max_p95_edge <= 0.10`（确保文字 100% 落在纯净留白天空） |

---

## ⚙️ 环境变量一览

| 环境变量 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `COMFYUI_URL` | `http://127.0.0.1:8188` | 本地或局域网 ComfyUI 服务地址 |
| `COMFYUI_ROOT` | *(可选)* | 本地 ComfyUI 安装目录，设置后支持自动拉起服务 |
| `CITY_ARC_OUTPUT_DIR` | `./output` | 默认成片与过程文件输出根目录 |
| `CITY_ARC_FONT_BRUSH` | *(自动探测)* | 可指定自定义行书/板书书法字体（如鸿雷板书简体、马善政毛笔等） |
| `ALLOW_PAID_MEDIA_API` | `0`（熔断锁死） | 付费接口硬熔断开关，默认严禁调用任何付费外部生图/生视频 API |

---

## 🙏 致敬与开源协议

- 视觉语法致敬 **Claude Opus 5.5** 概念宣传片，抛物线自动锁弧算法思路参考开源项目 **[zahT3/china](https://github.com/zahT3/china)**。
- 本仓库代码、工作流与技能文档采用 **[MIT License](LICENSE)** 开源；配套引导脚本自动拉取的字体（`Noto Serif SC`、`霞鹜文楷 LXGW WenKai`、`马善政毛笔 Ma Shan Zheng`）均遵循 **SIL Open Font License 1.1** 免费商用协议；默认导轨音频由本地 NumPy 程序实时合成，无任何第三方版权负担。
