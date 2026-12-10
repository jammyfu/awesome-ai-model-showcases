# Current plan

## Goal

Add three sourced 48-hour community cases (Opus 5.5 same-prompt showdowns and a Qwen4-35B-A3B HTML blind test), then open a PR against current main. Do not merge.

## This PR

- Window: `WINDOW_HOURS=48`, `APPLY_TO_REPO=true`. No mainstream frontier coding-model launch inside the last 24 hours. Nano Banana 3 is an image model and is not a homepage coding-family slug, so this round stayed on the 48h window. Live stock before this PR: Claude 146 / Gemini 14 / GPT-code 14 / Grok 11 / Qwen 6 / MiniMax 6 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Add `x-skyeval-opus55-gingerbread-loading` — Opus 5.5 vs GPT-6.2 Astra vs Gemini 4 Neon, same-prompt 3D Christmas gingerbread loading loop; published prompt stays source-linked (`source_only`). Astra/Neon stay in `model_claim`.
- Add `x-tang43007-opus55-escape-rings` — DeepSeek V4 vs Opus 5.5, same-prompt HTML5 Canvas concentric escape-rings physics; short published prompt. DeepSeek V4 stays in `model_claim` (not remapped to `deepseek-v4.1-flash`).
- Add `x-frankekn-qwen4-35b-html-blind-test` — Qwen4-35B-A3B vs Opus 4.8 vs Opus 5.5, same-prompt HTML animation blind test with a playable GitHub Pages demo; prompts stay source-linked (`source_only`). Opus 4.8 stays in `model_claim`. `also_models`: `claude-opus-5.5`.
- Default `media_storage=source_link_only`. No local stills for these three (unknown reuse permission). Official identification stills unchanged. MIT covers source code only.
- Main catalog 207 → 210. Appendix / GPT Image counts unchanged.

## Boundary

Separate PR only; no merge or deployment. Do not touch open PRs #19, #22, #27, or #28. AI translations are not human-reviewed.
