# Current plan

## Goal

Add six sourced 48-hour community cases (three Qwen4-35B-A3B productions and three GPT-6.3 Astra same-prompt showdowns), introduce the `gpt-6.3-astra` version slug on current main, then open a PR. Do not merge.

## This PR

- Window: `WINDOW_HOURS=48`, `APPLY_TO_REPO=true`. OpenAI published GPT-6.3 Astra on 2026-12-11; unmerged PR #31 already holds seven first-wave Astra cases. This round does not copy those rows. Live stock before this PR: Claude 146 / Gemini 14 / GPT-code 14 / Grok 11 / Qwen 6 / MiniMax 6 / Amazon 4 / DeepSeek 3 / Gemma 3. Empty named version `claude-mythos-5.2` stays empty.
- Add `x-preverstudio-qwen4-35b-ramen-heist` — local Qwen4-35B one-prompt 20s Three.js ramen-heist episode; short published prompt.
- Add `x-weschenex1q-qwen4-35b-lighthouse-storm` — Qwen4-35B-A3B quant battle, cliffside lighthouse night storm; short task text. Distinct from galaxy-collision on main and aqueduct on PR #30.
- Add `x-peasantsmith-qwen4-35b-blender-planets` — Qwen4-35B-A3B one-shot Blender planetary system; short published instruction.
- Add `x-dilemma017-gpt63astra-vs-neon-night-market` — GPT-6.3 Astra vs Gemini 4 Neon rainy night market; full prompt stays source-linked (`source_only`). Neon stays in `model_claim`. Distinct from PR #31 tall-ship vs Neon.
- Add `x-agostino-gr-gpt63astra-vs-opus55-watch` — GPT-6.3 Astra vs Opus 5.5 one-file HTML mechanical-watch film; short published prompt. Distinct from main MiniMax vs Neon watch.
- Add `x-lateascent-gpt63astra-vs-fable52-v8` — GPT-6.3 Astra vs Fable 5.2 Three.js running V8 cutaway; short published prompt. Distinct from PR #31 isometric-phone row by the same author.
- New slug `gpt-6.3-astra` (version order: Astra → GPT-6.2 Sol → GPT-6.1 Sol). Family column name stays GPT-6.2 Sol.
- Default `media_storage=source_link_only`. No local stills for these six (unknown reuse permission). Official identification stills unchanged. MIT covers source code only.
- Main catalog 207 → 213. Appendix / GPT Image counts unchanged. After this PR: Qwen 9 / GPT-code 17.

## Boundary

Separate PR only; no merge or deployment. Do not touch open PRs #29, #30, or #31. AI translations are not human-reviewed.
