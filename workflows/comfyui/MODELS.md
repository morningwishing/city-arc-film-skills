# ComfyUI 本地零成本模型清单与 16GB 显存配置手册

本仓库的 ComfyUI 工作流默认面向 **16GB VRAM 消费级显卡（如 RTX 5080 / RTX 4080 / RTX 4090）+ 32GB–64GB 系统内存** 调优。单集 32 张大留白底图 + 13 段动态视频全流程约 **12–15 分钟**，外部 API 账单严格为 **`¥0.00`**。

---

## 一、模型目录树与文件清单

请将对应开源权重放置于 `ComfyUI/models/` 下（`engine/zero_cost_media.py` 内置 `/object_info` 自适应解析器，自动兼容根目录与子目录命名）：

```text
ComfyUI/models/
├── diffusion_models/   (或 unet/)
│   ├── qwen_image_2.1_int8_convrot.safetensors
│   └── Wan22/
│       ├── wan2.2_i2v_high_noise_14B_Q8_0.gguf
│       └── wan2.2_i2v_low_noise_14B_Q8_0.gguf
├── loras/
│   └── Wan22/
│       ├── wan2.2_i2v_A14b_high_noise_lora_rank64_lightx2v_4step_1022.safetensors
│       └── wan2.2_i2v_A14b_low_noise_lora_rank64_lightx2v_4step_1022.safetensors
├── text_encoders/      (或 clip/)
│   ├── qwen3vl_8b_int8_convrot.safetensors
│   └── umt5_xxl_fp8_e4m3fn_scaled.safetensors
├── clip_vision/
│   └── clip_vision_h_fp8_e4m3fn.safetensors
└── vae/
    ├── qwen_image_2.1_vae_bf16.safetensors
    └── wan_2.1_vae_fp8_e4m3fn.safetensors
```

## 二、必备自定义节点

1. **ComfyUI-GGUF**：提供 `UnetLoaderGGUF` 节点加载 Wan 2.2 14B Q8_0 量化模型。
2. **Qwen-Image 2.1 节点包**：提供 `TextEncodeQwenImage21` 与 `QwenImage21Cache` 节点。
3. **ComfyUI 原生视频节点**：`WanImageToVideo`、`CreateVideo`、`SaveVideo`（ComfyUI 较新版本内置）。

## 三、16GB 显存防 OOM 铁律

1. **模型切换前强制卸载显存**：`engine/series_batch_engine.py` 在 `Qwen-Image 2.1` 与 `Wan 2.2 14B` 切换前会自动调用 `POST {COMFYUI_URL}/free`（`{"unload_models": true, "free_memory": true}`），避免双大模型驻留导致显存溢出。
2. **先生成 `960×544 @ 16fps`，再离线升格至 `1920×1080 @ 24fps`**：Wan 2.2 14B 配 4 步 `lightx2v` LoRA 生成单段 33–73 帧视频仅需 ~25–50 秒，随后由 FFmpeg `minterpolate`（双向运动补偿）+ `Lanczos` + `unsharp` 无损升格为 1080p 24fps 母带素材。
3. **跨机器 / 局域网部署**：只需设置环境变量 `COMFYUI_URL=http://<gpu-host>:8188`，引擎会通过标准 HTTP `/upload/image` 自动投递起始帧，无需共享磁盘目录。

## 四、无本地 GPU 替代路径（同样 ¥0 边际成本）

如果没有 16GB 本地显卡，可完全采用 **Tier 1 订阅自带配额模式**：
- 使用 **Antigravity 内置 `image-generator`（Google Gemini Ultra / Nano Banana）** 或 **Codex 内置 `image_gen`** 生成 32 张底图，通过 `--conform-plates --map-json plates_map.json` 一键无拉伸规整至 `1920×1080`；
- 使用 **Google Flow（Veo 3.1 订阅月度免费积分）** 生成 13 段动态镜头，放入 `work/v4_lock/videos/s01.mp4` 等对应槽位后，纯 CPU 即可完成 `--lock --render --audit --douyin` 全链路成片与 6 道硬门禁验收！
