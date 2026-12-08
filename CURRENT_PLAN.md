# Current plan

## Goal

Add six sourced 48-hour community cases (Qwen4-35B-A3B, MiniMax M4, Grok 4.7), then open a PR against current main. Do not merge.

## This PR

- Window: `WINDOW_HOURS=48`, `APPLY_TO_REPO=true`. No mainstream frontier launch inside the last 24 hours (Qwen4-35B-A3B / MiniMax M4 launched 2026-12-03; Gemini 4 Neon 2026-11-18). Live stock before this PR: Claude 146 / Gemini 14 / GPT-code 14 / Grok 11 / Qwen 6 / MiniMax 6 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Add `x-weschenex1q-qwen4-35b-voxel-island` — same-prompt four-quant Qwen4-35B-A3B voxel island; short published prompt.
- Add `x-nahid-pro09-minimax-m4-kitchen-explorer` — MiniMax M4 single-file kitchen; published prompt stays source-linked (`source_only`).
- Add `x-leo114119-minimax-m4-word-was-code` — MiniMax M4 64s typographic zoom + Web Audio; published prompt stays source-linked (`source_only`).
- Add `x-sahilpanhotra-minimax-m4-koi-lantern` — MiniMax M4 one-shot 2D anime short; published prompt stays source-linked (`source_only`).
- Add `x-nexuslab-grok47-vs-opus55-ski` — Grok 4.7 vs Opus 5.5 same-prompt ski game; published prompt stays source-linked (`source_only`). Reviewed as `minigame` in `data/work-type-overrides.json`.
- Add `x-boxwrenchx-qwen4-35b-crystal-pass` — Qwen4-35B-A3B playable 3D tower-defense; prompt unpublished. Reviewed as `minigame` in `data/work-type-overrides.json`.
- Default `media_storage=source_link_only`. No local stills for these six (unknown reuse permission). Official identification stills unchanged. MIT covers source code only.
- Main catalog 207 → 213. Appendix / GPT Image counts unchanged.

## Boundary

Separate PR only; no merge or deployment. Do not touch open PRs #19 or #22. AI translations are not human-reviewed.
