# Current plan

## Goal

Add four sourced 48-hour MiniMax M4 community cases (one playable single-file ride, two same-prompt showdowns, one playable Christmas game), then open a PR against current main. Do not merge.

## This PR

- Window: `WINDOW_HOURS=48`, `APPLY_TO_REPO=true`. Nano Banana 3 (image) launched 2026-12-08; it is not a homepage coding-family slug, so this round stays on the 48h window rather than a 24h first-wave lock. Live stock before this PR: Claude 146 / Gemini 14 / GPT-code 14 / Grok 11 / Qwen 6 / MiniMax 6 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Add `x-maxq5xs-minimax-m4-neon-coast-pelican` — MiniMax M4 single-file Three.js Neon Coast Turbo Pelican; published prompt stays source-linked (`source_only`).
- Add `x-haleeeemahh-minimax-m4-vs-opus55-voxel-pagoda` — MiniMax M4 vs Opus 5.5 same-prompt voxel turtle-island pagoda; prompt unpublished (`空`).
- Add `x-farrux-hewson-minimax-m4-vs-opus55-weather-widget` — MiniMax M4 vs Opus 5.5 same-prompt 3D Notion weather widget; short published prompt (`短/部分`).
- Add `x-cranefomo-minimax-m4-last-sleigh` — MiniMax M4 playable Last Sleigh present-drop game. Author published the starting prompt on PR #28 with a grant to reproduce it here (`有`); follow-up rounds stay in notes. Reviewed `minigame` override.
- Default `media_storage=source_link_only`. No local stills for these four (unknown reuse permission). Official identification stills unchanged. MIT covers source code only.
- Main catalog 207 → 211. Appendix / GPT Image counts unchanged.

## Boundary

Separate PR only; no merge or deployment. Do not touch open PRs #19, #22, or #27. AI translations are not human-reviewed.
