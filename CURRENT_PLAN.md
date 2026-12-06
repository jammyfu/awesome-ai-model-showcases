# Current plan

## Goal

Encode the high-star collection strategy into existing agent, skill, playbook, and rights guidance. Open a PR against current main. Do not merge. Do not ingest new showcase cases in this PR.

## This PR

- Record the five collection priorities in `AGENTS.md`, the curate skill / quality gates, `docs/data/SOURCE_DATA.md`, `CONTRIBUTING.md`, and inventory `meta.rules`.
- Add reusable timed-collection prompt at `playbooks/timed-collection-prompt.md`, aligned with the live frontier schema, family slugs, harvest/verify pipeline, and rights policy. Default `APPLY_TO_REPO=false`. `WINDOW_HOURS` is parameterized (template default 48).
- Restate (not loosen) media-rights rules for collection: official identification stills stay source-link only; harvest still skips no-republication sources; public embeds still need `data/public-media-rights.json`.
- Do not treat historical catalog snapshots as current fact. Count from this checkout of main. Do not mutate GitHub Topics, amend open PRs #19 / #22 / #24, or hand-edit generated catalogs.

## Boundary

Rules and tightly related schema comments only. No bulk collection, no catalog rebalance, no auto-merge. MIT covers source code only.
