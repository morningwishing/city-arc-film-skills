# 字体目录说明（`assets/fonts/`）

为保持 Git 仓库轻量，字体二进制文件已加入 `.gitignore`，可通过以下任一方式 1 秒初始化：

1. **自动下载 SIL Open Font License 1.1 开源免费商用字体**（推荐）：
   ```bash
   python scripts/bootstrap_assets.py --download-fonts
   ```
   将自动拉取：`NotoSerifSC-Regular.otf`、`NotoSerifSC-Bold.otf`、`LXGWWenKai-Regular.ttf`（霞鹜文楷）、`MaShanZheng-Regular.ttf`（马善政毛笔）。

2. **使用本机已安装中文字体快速离线初始化**：
   ```bash
   python scripts/bootstrap_assets.py --copy-system-fonts
   ```

3. **自定义行书/板书封面大字字体**：
   将您喜爱的免费商用书法字体（如 `鸿雷板书简体`）放入本目录，或设置环境变量 `CITY_ARC_FONT_BRUSH=/path/to/brush.ttf`，封面引擎会自动优先采用。
