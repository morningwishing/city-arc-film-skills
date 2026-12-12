# 18 城实战排障与 6 门禁修复手册

以下均为 18 座城市（第一季齐鲁 6 城 + 第二季华夏 12 名城）真实量产过程中遇到的高频异常与标准解法：

## 1. Gate 4 失败：`s32` 破晓镜面长镜 `near_zero_steps > 3`

- **现象**：破晓镜面水景（如武汉东湖、西湖平湖）画面极度宁静，Wan 2.2 生成的连续帧像素差分极小，导致 `near_zero_steps = 4..6` 触发 Gate 4 告警。
- **根治方法**：
  1. 在城市配置中将 `s32` 的微推系数设为 **`vpush=0.035`**（或 `0.04`），为长镜注入丝滑的电影呼吸前推感；
  2. 若视频本身几乎完全静止，定向重抽 `s32` 并在视频提示词中增加“水面涟漪轻漾、晨雾缓缓流动、极稳重缓慢前推”：
     ```bash
     python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --gen-videos --shots s32 --force --seed-offset 101
     python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --lock --render --audit
     ```

## 2. Gate 6 失败或肉眼发现字幕贴近树枝/屋檐/尖塔

- **现象**：`max_p95_edge > 0.10`，或 `contact_sheet.jpg` 中某镜上方伸出柳枝、飞鸟、室内桁架或高塔尖顶。
- **分级修复**：
  1. **窄高居中塔尖（钟楼/宝塔/高楼尖顶）**：先在该镜字典中添加 `split_spire=True`（必要时调大 `wing_dx=365.0`），让双语字幕沿弧线左右分翼避让塔尖；
  2. **屋脊略高但顶部天空干净**：调低该镜的 `dc`（例如 `-0.12` -> `-0.20`）后重跑 `--lock --render --audit`；
  3. **上半屏出现横伸树枝、飞鸟或杂乱暗云**：强化该镜 `PLATE_PROMPTS[sid]` 中的 `ENTIRE upper 50% (Y=0%..50%) is 100% completely empty clear sky with ZERO branches/birds`，仅对该镜重绘底图（若为动态镜，同步重跑 `--gen-videos --shots sXX --force`）：
     ```bash
     python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --gen-plates-comfy --shots sXX --force --seed-offset 202
     python engine/series_batch_engine.py --spec examples/specs/epXX_<city>.py --lock --render --audit
     ```

## 3. Gate 5 失败：`min_wcag < 5.5`

- **现象**：某镜虽然标记了 `dark_text=True`，但生成底图实为昏暗阴天或重色调晚霞，导致深墨字对比度不足。
- **修复**：若该镜应为白昼亮景，在提示词中强化 `Bright luminous sunlit daytime, pale-azure to warm-ivory clear sky` 并重绘；若确需保留夜景（且全片夜景总数不超过 4 镜），改设 `dark_text=False`。

## 4. 本地 16GB 显存 OOM 或缓存代表帧过期

- **显存保护**：引擎在 `Qwen-Image 2.1` 与 `Wan 2.2 14B` 切换前会自动调用 `POST /free` 卸载显存。若手动在 ComfyUI WebUI 跑了其他大模型，重启前可手动发一次 `/free`。
- **代表帧缓存**：每次重绘底图或重生成视频后，引擎会自动删除 `work/v4_lock/_rep_<sid>.png`，确保 `--lock` 永远采样最新视频帧而非旧缓存。

## 5. Gate 1 失败：音频时长或同步偏差

- **原因**：替换的自定义 BGM 不是精确 `20.000s / 48000Hz / 立体声 PCM WAV`。
- **修复**：用 FFmpeg 标准化后再通过 `--audio` 传入：
  ```bash
  ffmpeg -y -i my_bgm.mp3 -t 20.000 -ar 48000 -ac 2 -c:a pcm_s16le assets/audio/my_bgm_20s.wav
  ```
