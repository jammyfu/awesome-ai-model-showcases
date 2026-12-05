# Current plan

## Goal

Fill main-catalog Image cells with already-archived result stills under the 2026-12-05 owner authorization, then open a PR against current main. Do not merge.

## This PR

- Record owner authorization (「补吧」, 2026-12-05) in `data/public-media-rights.json` for embedding already-archived stills into **main catalog** Image cells only.
- Public `<img>` in README / `docs/catalog.*.md` atlas tables and the showcase index, using repo-hosted `assets/thumbs/` files that match the case.
- Keep official Qwen4 / MedGemma 2 / MiniMax M4 identification stills source-link-only.
- Leave shared Fable 5.2 launch banners, the Halil article hero, and blank/loading posters unembedded.
- Leave rows with no usable result still empty. GPT Image appendix public embeds stay the existing eight ailingqu CC BY 4.0 thumbs.

## Boundary

Separate PR only; no merge or deployment. MIT covers source code only. AI translations are not human-reviewed. Do not reopen or amend merged PR #21.
