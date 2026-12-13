# Current plan

## Goal

Fold unmerged daily-collection cases from PRs #27–#32 into one review branch, add sourced GPT-6.3 Astra / MiniMax M4 cases covering 2026-12-07 through 2026-12-13, regenerate catalogs, and open a PR against current main. Do not merge.

## This PR

- Base: current `main` (`15440229`). `WINDOW_HOURS` covers 2026-12-07 after the last merged intake through 2026-12-13. `APPLY_TO_REPO=true` for this authorized write. GPT-6.3 Astra launched 2026-12-11 (https://openai.com/index/introducing-gpt-6-3-astra/).
- Live stock on `main` before this PR: Claude 146 / Gemini 14 / GPT-code 14 / Grok 11 / Qwen 6 / MiniMax 6 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Take **case records only** from open daily PRs #27 #28 #29 #30 #31 #32 (32 ids, no id/url overlap). Do not overlay those PRs' generated README/catalog files. Re-run `write_community_catalog.py`.
- Do **not** keep #32's six ungranted `assets/thumbs/` JPEGs. New rows stay `media_storage=source_link_only`; Image cells stay source-link. No new `public-media-rights.json` grants.
- Add slug `gpt-6.3-astra` (version order: Astra → GPT-6.2 Sol → GPT-6.1 Sol), matching the sourced #31/#32 review. Family section label remains GPT-6.2 Sol plus the new Astra version heading.
- Add six more sourced cases after those PRs: drawbridge showdown, Garden of Daylight, Vivarium, OhMyUnicorn cartoon-planet bench, MiniMax sky islands, Aftershock.
- Main catalog **207 → 245**. Appendix / GPT Image counts unchanged. Minigame type count is **18** after adding a source-bound override for `x-cfenghub-minimax-m4-celluloid-racer` (title/pipeline call it a racing minigame; without the override it was HTML/3D).
- Do not merge this PR, and do not merge or close #19 / #22 / #27–#32. #19 leftovers are official-blog splits already represented on main; #22 has no cases.

## Boundary

Separate PR only; no merge or deployment. AI translations are not human-reviewed.
