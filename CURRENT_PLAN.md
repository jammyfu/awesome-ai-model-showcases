# Current plan

## Goal

Add seven sourced 24-hour first-wave GPT-6.3 Astra community cases after the official OpenAI launch, then open a PR against current main. Do not merge.

## This PR

- Window: `WINDOW_HOURS=24`, `APPLY_TO_REPO=true`. Mainstream frontier launch: OpenAI GPT-6.3 Astra, official page 2026-12-11 (`https://openai.com/index/introducing-gpt-6-3-astra/`). Live stock before this PR: Claude 146 / Gemini 14 / GPT-code 14 / Grok 11 / Qwen 6 / MiniMax 6 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Add slug `gpt-6.3-astra` under `gpt-code` and prepend it in `data/discovery-order.json` after an explicit version-order review. Family label stays GPT-6.2 Sol. Official tennis/marketing stills are identification only, not case result previews.
- Add `x-tokengremlin-gpt63astra-vespers-requiem` — playable Three.js dark-fantasy RPG; published prompt stays source-linked (`source_only`).
- Add `x-semichenkko-gpt63astra-vs-fable52-penguin` — same-prompt Blender penguin vs Fable 5.2; published prompt stays source-linked (`source_only`).
- Add `x-mrtacticalx-gpt63astra-vs-fable52-glass-pool` — same-prompt Three.js glass pool vs Fable 5.2 High; prompt unpublished.
- Add `x-athensxbt-gpt63astra-christmas-train` — Three.js Christmas train vs Opus 5.6; short published prompt; Opus 5.6 stays in the claim only.
- Add `x-viktorkav-gpt63astra-uno-mille` — playable HTML driving game vs Fable; prompt unpublished.
- Add `x-0xmurasame-gpt63astra-vs-neon-tall-ship` — same-prompt tall ship vs Gemini 4 Neon; short published prompt; Neon stays in the claim only.
- Add `x-lateascent-gpt63astra-vs-62-isometric-phone` — same-prompt isometric phone UI vs GPT-6.2 Sol; short published prompt.
- Default `media_storage=source_link_only`. No local stills for these seven (unknown reuse permission). Official identification stills unchanged. MIT covers source code only.
- Main catalog 207 → 214. Appendix / GPT Image counts unchanged.

## Boundary

Separate PR only; no merge or deployment. Do not touch open PRs #19, #22, #27, #28, #29, or #30. AI translations are not human-reviewed.
