# Current plan

## Goal

Authorized 2026-12-25 timed collection: add 11 sourced frontier cases from current `main`, regenerate catalogs, and open a separate PR. Do not merge.

## This PR

- Base: current `main`. `WINDOW_HOURS` covers 2026-12-20 through 2026-12-24, plus the official Opus 5.6 launch demos dated 2026-12-21. `APPLY_TO_REPO=true` for this authorized write.
- Live stock on `main` before this PR: Claude 148 / GPT-code 29 / MiniMax 17 / Qwen 15 / Gemini 14 / Grok 12 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Take **11 already-checked source posts** (X permalinks and amplify posters HTTP 200 on 2026-12-25). Do not overlay open PRs #19 / #22 / #27–#32 / #34 / #35 / #36.
- New rows stay `media_storage=source_link_only`; Image cells stay source-link. Poster URLs go in `data/case-images.json` with `download=missing`. No new `assets/thumbs/` files. No new `public-media-rights.json` grants.
- Add slug `claude-opus-5.6` (version order: Opus 5.6 → Fable 5.2 → Mythos 5.2 → Opus 5.5) after the official Anthropic post dated 2026-12-21.
- Add slug `gemini-helium` before Carbon/Argon, matching the PR #36 naming口径 (Helium official 2026-12-18).
- Add slug `deepseek-v4.1-flash-1214` before Flash 1017 / Flash.
- Add family `mistral` with `mistral-5-flash` after Amazon Ergo. This round has one sourced Flash case, so the README featured table shows that one row instead of inventing two more examples. Mistral 5 Nano and GLM 5.4 Max stay source-reported labels in `model_claim`, not new slugs.
- Main catalog **245 → 256**. Appendix / GPT Image counts unchanged. Minigame type count is **19** after adding a source-bound override for `x-vib3coded-gpt63astra-dieselpunk-aerial-shooter`.
- Do not merge this PR, and do not merge or close #19 / #22 / #27–#32 / #34 / #35 / #36.

## Boundary

Separate PR only; no merge or deployment. AI translations are not human-reviewed.
