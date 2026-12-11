# Current plan

## Goal

Add six sourced 48-hour community cases (Qwen4-35B-A3B physics/quant comparisons and MiniMax M4 showdown / playable / cinematic rows), then open a PR against current main. Do not merge.

## This PR

- Window: `WINDOW_HOURS=48`, `APPLY_TO_REPO=true`. No mainstream frontier launch inside the last 24 hours (Gemini 4 Neon 2026-11-18; Hydrogen 2026-11-12). Live stock before this PR: Claude 146 / Gemini 14 / GPT-code 14 / Grok 11 / Qwen 6 / Amazon 4 / DeepSeek 3 / Gemma 3 / MiniMax 6. Empty named version `claude-mythos-5.2` stays empty.
- Add `x-analogalok-qwen4-35b-marble-coaster` — Qwen4-35B-A3B GSQ-RCO vs Unsloth same-seed Three.js marble coaster; published prompt stays source-linked (`source_only`).
- Add `x-ohernandezdev-qwen4-35b-glass-cube-balls` — Qwen4-35B-A3B vs LFM3 1.7B glass-cube physics (LFM3 stays in `model_claim` only).
- Add `x-weschenex1q-qwen4-35b-blender-aqueduct` — Qwen4-35B-A3B quants, Roman aqueduct in headless Blender 5.2 (short published subject; distinct from galaxy-collision).
- Add `x-marcthecreatorr-minimax-m4-vs-neon-kingdom` — MiniMax M4 vs Gemini 4 Neon floating kingdom; published prompt stays source-linked (`source_only`). Neon stays in the claim.
- Add `x-cfenghub-minimax-m4-celluloid-racer` — MiniMax M4 one-shot celluloid Three.js racer + Web Audio; published prompt stays source-linked (`source_only`).
- Add `x-meishengsimon-minimax-m4-walking-block` — MiniMax M4 walking megastructure; published prompt stays source-linked (`source_only`).
- Default `media_storage=source_link_only`. No local stills for these six (unknown reuse permission). Official identification stills unchanged. MIT covers source code only.
- Main catalog 207 → 213. Appendix / GPT Image counts unchanged.
- Deduped against main and open PRs #19, #22, #27, #28, #29. Did not add analogalok’s same-prompt IQ-trio post, exploraX_ comic-ink (same HALFTONE RALLY work as main), or Wesche voxel-island (#27).

## Boundary

Separate PR only; no merge or deployment. Do not touch open PRs #19, #22, #27, #28, or #29. AI translations are not human-reviewed.
