# -*- coding: utf-8 -*-
"""Antigravity Dynamic Multi-Agent Workflow (`run_workflow`) for Batch City Arc Film Production.

Usage inside Antigravity `run_workflow`:
  Args:
    {
      "cities": [
        {"ep_id": "EP19", "slug": "guilin-opus55", "city_display": "桂林", "spec_path": "examples/specs/ep19_guilin.py"},
        {"ep_id": "EP20", "slug": "lijiang-opus55", "city_display": "丽江", "spec_path": "examples/specs/ep20_lijiang.py"}
      ],
      "mode": "full"
    }

Stage 1 (Parallel Fan-out): Dedicated agents author & validate V5 city specs (`--check`) concurrently.
Stage 2 (Sequential GPU Pipeline): Serialized local GPU rendering to prevent VRAM contention,
         running 6-Gate Hard QA Audit and visually inspecting contact sheets per city.
"""

cities = args.get("cities", [])
mode = args.get("mode", "full")

if not cities:
    raise ValueError("Pass args['cities'] = [{'ep_id': 'EP19', 'slug': '...', 'city_display': '...', 'spec_path': '...'}]")

phase("Stage 1: Parallel V5 City Spec Authoring & Validation")
spec_results = await parallel(
    cities,
    lambda c: agent(
        prompt=(
            f"为城市「{c['city_display']}」（{c['ep_id']}）编写或校验 V5 标准城市分镜配置文件 `{c['spec_path']}`。\n"
            "必须严格遵循 `skills/city-arc-film/SKILL.md` 与 `templates/city_config_template.py`：\n"
            "1. 33 镜 = 480 帧，至少 28/32（87.5%）明亮白昼或暖玉宣纸亮景，仅 s06/s09/s11/s24 为璀璨夜灯；\n"
            "2. 所有底图提示词强制上半屏 Y=0%..48% 纯净无杂物留白，主体收束于下半屏；窄高居中尖塔标注 split_spire=True；\n"
            "3. s32 默认 vpush=0.035，配置 31 镜双语弧形字幕（caption_cn / caption_en）与 <=30 字抖音标题及 5 标签；\n"
            f"4. 运行 `python templates/city_config_template.py --spec {c['spec_path']}` 确认返回 ok=true。"
        ),
        schema={
            "type": "object",
            "properties": {
                "ep_id": {"type": "string"},
                "spec_path": {"type": "string"},
                "valid": {"type": "boolean"},
                "notes": {"type": "string"},
            },
            "required": ["ep_id", "spec_path", "valid"],
        },
        role=f"Spec Author ({c['city_display']})",
    ),
)
for r in spec_results:
    log(f"[Spec] {r['ep_id']} -> valid={r['valid']} ({r.get('notes', '')})")

phase("Stage 2: Serialized Zero-Cost GPU Production & 6-Gate Audit")
prod_results = await pipeline(
    cities,
    lambda c: agent(
        prompt=(
            f"按 `workflows/pipeline/city_episode_workflow.yaml` 执行「{c['city_display']}」({c['ep_id']}) 的零成本制片：\n"
            f"1. 运行 `python scripts/run_city_pipeline.py --spec {c['spec_path']} --mode {mode}`；\n"
            "2. 若 Gate 4 或 Gate 6 未通过，严格按 `skills/city-arc-film/references/troubleshooting-playbook.md` 定向重抽失败镜头并重跑锁弧渲染硬审；\n"
            "3. 用 `read_file` 复核 `contact_sheet.jpg`、`key_transitions_strip.jpg`（含 f398 与 f436）及封面预览图，确认零遮挡后返回报告。"
        ),
        schema={
            "type": "object",
            "properties": {
                "ep_id": {"type": "string"},
                "all_pass": {"type": "boolean"},
                "min_wcag": {"type": "number"},
                "max_p95_edge": {"type": "number"},
                "master_mp4": {"type": "string"},
            },
            "required": ["ep_id", "all_pass"],
        },
        role=f"Producer & QA ({c['city_display']})",
    ),
)

for pr in prod_results:
    log(f"[Delivered] {pr['ep_id']} all_pass={pr['all_pass']} min_wcag={pr.get('min_wcag')} max_p95_edge={pr.get('max_p95_edge')}")
