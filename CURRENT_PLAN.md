# Current plan

## Goal

2026-12-15 daily collection from current `main`. DeepSeek-V4.1-Flash-1214 launched 2026-12-14. Add sourced first-wave cases, regenerate catalogs, and open a PR against current main. Do not merge.

## This PR

- Base: current `main`. `WINDOW_HOURS` covers 2026-12-14 after the last daily PR (#34) through 2026-12-15. `APPLY_TO_REPO=true` for this authorized write. DeepSeek-V4.1-Flash-1214 announced 2026-12-14 (https://api-docs.deepseek.com/news/news261214/).
- Live stock on `main` before this PR: Claude 148 / GPT-code 29 / MiniMax 17 / Qwen 15 / Gemini 14 / Grok 12 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Do **not** overlay open daily PRs #19 / #22 / #27–#32 / #34. Deduped against those IDs and source URLs.
- Add slug `deepseek-v4.1-flash-1214` (version order: 1214 → 1017 → Flash). Official identification stills stay source-link only.
- New rows stay `media_storage=source_link_only`. Image cells stay source-link. No new public-embed grants. Do not restore #32's six ungranted thumbs.
- Do not merge this PR, and do not merge, close, comment on, or rebase #19 / #22 / #27–#32 / #34.

## Boundary

Separate PR only; no merge or deployment. AI translations are not human-reviewed.
