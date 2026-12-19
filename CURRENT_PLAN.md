# Current plan

## Goal

Add the 2026-12-19 first-wave sourced cases for Gemini Helium, Mistral 5 Flash/Nano, and DeepSeek-V4.1-Flash-1214, regenerate catalogs, and open one PR against current main. Do not merge.

## This PR

- Base: current `main` (`cecef83`). `WINDOW_HOURS` covers the 2026-12-17 Mistral 5 launch through 2026-12-19 Helium first-wave posts. `APPLY_TO_REPO=true` for this authorized write.
- Live stock on `main` before this PR: Claude 148 / Gemini 14 / GPT-code 29 / Grok 12 / Qwen 15 / MiniMax 17 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- All 12 pre-verified candidates opened HTTP 200 on 2026-12-19 (Beijing) via x.com / threejseval / official blogs. Content matched the briefing. Deduped against this checkout’s `id` / `source_url` (no overlap with main or the listed unmerged PRs). None dropped.
- New slugs: `gemini-helium` (before Carbon/Argon); `deepseek-v4.1-flash-1214` (before 1017 / Flash); new family `mistral` with `mistral-5-flash` then `mistral-5-nano`, appended after Amazon Ergo in `data/discovery-order.json`.
- Gemini 4 Hydrogen stays author-labeled in `model_claim` only (no invented slug). New rows stay `media_storage=source_link_only`; source poster/OG URLs are recorded in `data/case-images.json` with `download=missing` and no local archive; no new `assets/thumbs/` files; no new `public-media-rights.json` grants. Official Helium / Mistral 5 stills are not case result previews.
- Reply-thread demo/play URLs that were claimed but not captured (0xBakeer, cclainstone, superalesha, cfenghub full prompt) stay unpublished rather than invented.
- Main catalog **245 → 257**. Appendix / GPT Image counts unchanged. Minigame type count is **21** after source-bound overrides for the Helium celluloid racer, Mistral 5 Nano parkour, and DeepSeek 1214 demolition game.
- Do not merge this PR, and do not merge or close #19 / #22 / #27–#32 / #34 / #35.

## Boundary

Separate PR only; no merge or deployment. AI translations are not human-reviewed.
