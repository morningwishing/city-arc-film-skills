# 参考音轨目录说明（`assets/audio/`）

为严格遵守开源版权规范，本仓库不包含第三方商业配乐二进制文件，而是提供两种零版权风险方案：

1. **一键合成无版权 20.000s 33 拍东方五声和弦导轨（默认）**：
   ```bash
   python scripts/bootstrap_assets.py --gen-guide-audio
   ```
   生成 `assets/audio/ref_exact_20s.wav`（`48000 Hz` 立体声 `16-bit PCM`，精确 `960,000` 采样帧 = `20.000s`，在 `f=415 / 17.292s` 自动触发片尾和弦绽放）。

2. **使用您自己的 20.000s 原创/授权 BGM**：
   先标准化为精确 `20.000s / 48kHz / 立体声 WAV`：
   ```bash
   ffmpeg -y -i your_bgm.mp3 -t 20.000 -ar 48000 -ac 2 -c:a pcm_s16le assets/audio/ref_exact_20s.wav
   ```
   或在运行引擎时通过 `--audio path/to/your_20s.wav` 指定。
