# City Arc Film V5 Plugin Rules

When working on《一眼故乡 · 20秒33镜》(City Arc Film) or any AI short-film media generation task in this workspace:

1. **Zero-Cost Media First**: Always prioritize subscription built-in image/video tools (Tier 1) and local ComfyUI (`COMFYUI_URL`, Tier 2). Never invoke paid third-party image or video REST APIs unless the user explicitly approves estimated costs in the current turn.
2. **V5 Visual & Bilingual Subtitle Standard**:
   - Maintain `>= 85%` bright daytime/morning/Xuan-paper scenes (standard `28/32 = 87.5%`, `dark_text=True`) and at most 4 iconic night-light scenes (`s06, s09, s11, s24`, `dark_text=False`).
   - Keep `Y = 0%..48%` 100% pure uncluttered sky/mist/Xuan paper across all 32 plates; enable `split_spire=True` for tall centered towers/pagodas.
   - Render `s01`–`s31` curved bilingual subtitles (`44pt CN / 17.5pt EN`, `NotoSerifSC-Bold`, 3x Lanczos) and `k = 383..415 -> 415..480` two-stage chord-locked outro (`这 里 是 / THIS IS...` -> `<城市名>`).
3. **6-Gate Hard QA & Visual Audit Mandatory**: Every rendered episode MUST pass all 6 automated gates (`qa_gates.json["all_pass"] == True`) AND undergo visual inspection of `contact_sheet.jpg`, `key_transitions_strip.jpg` (`f398` & `f436`), and `_qa_douyin_covers_preview.jpg`.
