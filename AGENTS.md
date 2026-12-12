# Workspace Agent Instructions — City Arc Film V5 (`city-arc-film-skills`)

This repository is a standardized workflow and multi-agent skill library for producing **《一眼故乡 · 20秒33镜》** (20.000s / 24fps / 480-frame / 33-shot parabolic arc-locked city aesthetic short films) at zero marginal API cost.

## Available Skills

- `skills/city-arc-film/SKILL.md` — End-to-end 8-stage production workflow (landmark planning, V5 spec check, plates, Wan 2.2 I2V, CIE-Lab arc lock, curved bilingual captions, 6-gate QA, Douyin packaging).
- `skills/zero-cost-media/SKILL.md` — Zero-cost multimodal media routing (subscription free quota + local ComfyUI + paid API circuit breaker).
- `skills/poetic-city-covers/SKILL.md` — Bright Oriental morning-light brush-calligraphy 4-ratio covers, nationwide collection covers, and Douyin copy/tag standards.

## Mandatory Guardrails

1. **Zero Paid API Defaults**: Never invoke paid third-party image or video REST APIs unless the user explicitly approves in the current turn.
2. **Portable Paths Only**: All generated episodes go to `./output/<slug>` (or `$CITY_ARC_OUTPUT_DIR`). Never commit binaries (`output/`, `*.mp4`, `*.wav`, `*.otf`, `*.ttf`) or local absolute paths to Git.
3. **Hard QA Verification**: Every production run must pass all 6 automated gates (`qa_gates.json["all_pass"] == True`) and visual audit of `contact_sheet.jpg` & `key_transitions_strip.jpg` (`f398` & `f436`).
