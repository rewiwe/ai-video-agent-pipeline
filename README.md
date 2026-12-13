# AI Video Agent Pipeline

A practical workflow for planning, generating, stitching, and QA-checking short AI videos with an AI agent.

Built by Redeem ([@chensihao611](https://x.com/chensihao611)) while producing AI short-form video, contest entries, and client-ready creative work. The goal is simple: turn a one-line idea into a consistent, phone-playable video without losing character, style, or story continuity between clips.

Two tracks, one repo:

- **Video generation** — the pipeline below: plan, prompt, generate, stitch, QA.
- **Programming** — the coding-agent workflow used to build the tools: spec → plan → context → small slices → verify in CI → human diff review. See `docs/coding-agent-workflow.md` and `AGENTS.md`.

## What it does

1. **Plan like a small crew** — script, storyboard, art direction, and a shot list before any generation.
2. **Write structured prompts** — every shot uses a six-part template: subject, scene, camera movement, action timeline, light/texture, and sound.
3. **Generate in short segments** — close-ups and quick cuts (3–4 seconds per shot) instead of long empty takes.
4. **Keep continuity** — a written consistency lock for hair, wardrobe, props, and color palette across segments; each new segment continues from the previous segment's end state.
5. **Stitch and export for phones** — FFmpeg concat with `yuv420p` + `faststart`, so the result plays everywhere.
6. **QA by frames** — extract frames after generation and check composition, subject, and continuity before delivery.

## Repository layout

- `docs/prompt-template.md` — the six-part shot prompt template, with a worked example
- `docs/stitch-workflow.md` — segmenting, continuity, FFmpeg stitching, and frame QA checklist
- `docs/consistency.md` — the consistency-lock format used across multi-segment videos
- `docs/coding-agent-workflow.md` — how code is built here with an AI coding agent (spec/plan/verify/review loop)
- `docs/references.md` — public sources studied for both tracks, with attribution
- `AGENTS.md` — durable instructions for coding agents working in this repo
- `tools/shotlist.py` — dependency-free CLI: JSON shot list → six-part prompts + FFmpeg concat list (`python3 tools/shotlist.py examples/shots.json`)
- `tests/` — unit tests (`python3 -m unittest discover -s tests -v`)

## Why Grok

This pipeline is model-agnostic today. With Grok for Builders access, the plan is to:

- Use **Grok Imagine** (image + video) as a generation backend for storyboard frames and video segments
- Use the **Grok API** to automate prompt expansion, shot-list generation, and frame-QA notes
- Use **Grok Build** to turn the current document-based workflow into a small CLI that runs plan → prompt → generate → stitch → QA end to end
- Share results and feedback on **X**, where the work is already published

## Status

Actively used in production for short AI videos and creative contest entries. The workflow documents in this repo are the current, real process — not a mockup.

## Attribution

The workflow was refined by studying and adapting ideas from open-source Muse video skill projects (virtual-crew planning, structured prompt templates, director-interview expansion, and prompt libraries), then rewritten and tuned for this pipeline's own production rules.
