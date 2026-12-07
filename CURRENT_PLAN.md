# Current plan

## Goal

Add four sourced 48-hour community cases (MiniMax M4 same-prompt showdowns and a Qwen4-35B-A3B Three.js comparison), then open a PR against current main. Do not merge.

## This PR

- Window: `WINDOW_HOURS=48`, `APPLY_TO_REPO=true`. No mainstream frontier launch inside the last 24 hours (Gemini 4 Neon 2026-11-18; Hydrogen 2026-11-12). Live stock before this PR: Claude 146 / Gemini 14 / GPT-code 14 / Grok 11 / Qwen 5 / Amazon 4 / DeepSeek 3 / Gemma 3 / MiniMax 3. Empty named version `claude-mythos-5.2` stays empty.
- Add `x-markbaii-minimax-m4-vs-opus55-polaroid` — MiniMax M4 vs Opus 5.5 WebGL2 Polaroid; published prompt stays source-linked (`source_only`).
- Add `x-explorax-minimax-m4-vs-opus55-halftone-rally` — MiniMax M4 vs Opus 5.5 Three.js comic-ink rally; published prompt stays source-linked (`source_only`).
- Add `x-weschenex1q-qwen4-35b-galaxy-collision` — same-prompt Qwen3.6 / Qwen3.8-27B / Qwen4-35B-A3B galaxy collision (prompt unpublished; Qwen 3.6 stays in `model_claim` only).
- Add `x-0hearl-minimax-m4-vs-neon-ergo-watch` — MiniMax M4 vs Gemini 4 Neon watch film, short published prompt; Amazon Ergo and GPT-6.2 Astra recorded in the claim / `also_models`.
- Default `media_storage=source_link_only`. No local stills for these four (unknown reuse permission). Official identification stills unchanged. MIT covers source code only.
- Main catalog 203 → 207. Appendix / GPT Image counts unchanged.

## Boundary

Separate PR only; no merge or deployment. Do not touch open PRs #19 or #22. AI translations are not human-reviewed.
