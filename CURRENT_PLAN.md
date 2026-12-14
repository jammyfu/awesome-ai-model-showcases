# Current plan

## Goal

Daily collection for 2026-12-14: add sourced GPT-6.3 Astra and Qwen4-35B-A3B cases that current main still misses after #33, regenerate catalogs, and open a PR. Do not merge.

## This PR

- Base: current `main` (`cecef83`, #33 already merged). `WINDOW_HOURS` covers 2026-12-13 after the last merged intake through 2026-12-14, plus missed first-wave / thin-family rows still absent from main. `APPLY_TO_REPO=true` for this authorized write.
- Live stock on `main` before this PR: Claude 148 / GPT-code 29 / MiniMax 17 / Qwen 15 / Gemini 14 / Grok 12 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Do not overlay open daily PRs #19 / #22 / #27–#32. Re-run `write_community_catalog.py`.
- New rows stay `media_storage=source_link_only`. Harvest may record poster/OG URLs with `download=missing`. No new `assets/thumbs/` files. No new `public-media-rights.json` grants. Do not restore #32's six ungranted JPEGs.
- Main catalog **245 → 251**. Appendix / GPT Image counts unchanged.
- Do not merge this PR, and do not merge or close #19 / #22 / #27–#32.

## Boundary

Separate PR only; no merge or deployment. AI translations are not human-reviewed.
