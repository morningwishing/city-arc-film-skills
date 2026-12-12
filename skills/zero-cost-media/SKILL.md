---
name: zero-cost-media
description: Routes image generation, image-to-video, resolution conforming, and video upscaling through zero-marginal-cost paths (subscription built-in tools first, local GPU ComfyUI second) while blocking paid third-party APIs with a hard circuit breaker. Use whenever generating images, storyboards, covers, I2V clips, or running AI media pipelines.
---

# Zero-Cost Media Routing（零成本多模态生产路由技能）

本技能确保所有 AI 图像、分镜底图、封面与视频生成任务**默认走零额外账单路径（`¥0.00` 边际成本）**，严禁脚本或智能体未经用户明确授权自动调用按量计费的第三方 REST API。

---

## 一、生图优先级（Zero-Cost First）

1. **Tier 1（订阅自带免费高优配额）**：
   - 使用当前智能体平台订阅自带的原生生图能力（如 Antigravity 内置 `image-generator` / Nano Banana、Codex 内置免 Key `image_gen`、Google Flow Web）。
   - 生成原始底图后，使用统一无拉伸规整工具精确输出 `1920×1080`（或目标比例）：
     ```bash
     python engine/zero_cost_media.py --conform-image raw.png out_1080p.png --size 1920x1080
     ```
2. **Tier 2（本地/局域网 ComfyUI 离线批量出图）**：
   - 当需要无人值守批量出图（如单次 32 张城市底图或双比例封面）时，调度环境变量 `COMFYUI_URL`（默认 `http://127.0.0.1:8188`）上的开源本地模型：
     - 通用写实与中文提示词首选：`Qwen-Image 2.1`（见 `workflows/comfyui/01_qwen_image_21_plate_16x9_api.json`）
     - 极速替代：`Z-Image Turbo` / `FLUX FP8`

---

## 二、视频生成优先级（Zero-Cost First）

1. **Tier 1（订阅自带免费视频积分）**：
   - 高难度复杂主体动态镜头（群鸟飞翔、流体微距、人物表演）优先采用订阅附带月度积分（如 Google AI Ultra 自带 Google Flow Veo 3.1 免费积分）。
2. **Tier 2（本地 16GB GPU ComfyUI 图生视频 + 本地升格）**：
   - 批量常规自然运动（云海流淌、水波涟漪、稳重航拍推镜）优先调度本地 ComfyUI 的 `Wan 2.2 14B Q8_0`（4 步 `lightx2v` LoRA 加速，见 `workflows/comfyui/02_wan22_i2v_14b_lightx2v_4step_api.json`）或 `LTX-2.3`。
   - **16GB 显存铁律**：先出 `960×544 @ 16fps`（或 `720p`）防 OOM，再通过 FFmpeg 双向运动补偿插帧与 Lanczos 超分升格至 `1920×1080 @ 24fps`：
     ```bash
     python engine/zero_cost_media.py --upscale-video clip_544p.mp4 clip_1080p.mp4
     ```
   - 在切换不同大模型系列前，务必调用 `zcm.comfy_free_vram()`（`POST /free`）释放显存；通过 `zcm.upload_comfy_image()` 走标准 HTTP `/upload/image` 上传起始帧以兼容跨平台与局域网部署。

---

## 三、按量付费 API 硬熔断规则

- 所有按量计费的外部生图/生视频 API（开发者按量 Key、商业中转站、第三方扣费视频平台）默认被 `engine/zero_cost_media.py` 中的 `check_paid_api_guard()` 硬熔断拦截。
- **绝不静默绕过熔断器**：仅当用户当轮明确要求使用特定付费平台并确认预估费用后，方可通过显式参数与 `ALLOW_PAID_MEDIA_API=1` 解锁。

---

## 四、环境自检命令

开工前运行非破坏性自检，确认付费熔断器、1080p 规整器、字体与 ComfyUI 状态：

```bash
python engine/zero_cost_media.py --self-test
```
