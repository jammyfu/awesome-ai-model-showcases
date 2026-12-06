# Current plan

## Goal

Add the 2026-12-06 (Beijing) official Amazon Ergo and Gemini 4 Carbon showcase apps to the main catalog, then open a PR against current main. Do not merge.

## This PR

- Add four official Amazon Ergo one-prompt HTML demos from https://www.aboutamazon.com/amazon-ergo (opened 2026-12-06, Beijing). New family `amazon` / version `amazon-ergo` appended after the existing editorial family_order.
- Add eight official Gemini 4 Carbon apps from https://aistudio.google.com/learn/gemini-4-carbon-showcase (opened 2026-12-06, Beijing) to the existing `gemini` / `gemini-4-carbon` family. Distinct from community case `x-coodddaaaa-gemini-carbon-pelican-bike`.
- Default `media_storage=source_link_only`. Official About Amazon and AI Studio heroes are recorded for provenance only and are not used as case-result previews. MIT covers source code only. The Amazon physics-lab prompt is `source_only` with a source link; it is not copied or translated here because reuse permission is unknown.
- Regenerate catalogs with existing tools. Main catalog 191 → 203. Appendix / GPT Image counts unchanged.

## Boundary

Separate PR only; no merge or deployment. Do not touch open PRs #19 or #22. No new third-party media ingest. AI translations are not human-reviewed.
