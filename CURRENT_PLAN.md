# Current plan

## Goal

Add 13 sourced 2026-12-28 community cases (Claude Opus 5.6, Gemini Helium, Mistral 5 Flash, plus Astra / Fable / DeepSeek / MiniMax / Qwen4 fills) from current main. Regenerate catalogs. Open one independent PR. Do not merge.

## This PR

- Base: current `main`. `APPLY_TO_REPO=true` for this authorized write. Window covers posts dated 2026-12-26 through 2026-12-28, verified 2026-12-28 via X API and HTTP 200. Deduped against main and open PRs #36/#37.
- New version slugs: `claude-opus-5.6` (before `claude-fable-5.2`), `gemini-helium` (before `gemini-4-carbon`).
- New family: `mistral` / `mistral-5-flash`, after `amazon`. README featured table has this **one** sourced row; extra Mistral rows were not invented.
- All 13 rows: `media_storage=source_link_only`, `prompt_status` empty, `thumb_public_allowed=false`. Poster URLs live only in `data/case-images.json` with `download=missing`. No new `assets/thumbs/`, no `public-media-rights.json` edits, no `harvest_case_images.py`.
- Main catalog **245 → 258**. Appendix / GPT Image counts unchanged. Minigame type count is **22** after source-bound overrides for four playable rows.
- Do not merge this PR, and do not merge or close #19 / #22 / #27–#32 / #34 / #35 / #36 / #37.

## Boundary

Separate PR only; no merge or deployment. AI translations are not human-reviewed.
