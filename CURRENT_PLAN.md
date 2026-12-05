# Current plan

## Goal

Fill as many catalog Image-cell thumbnails as rights and source matching allow, then open a PR against current main. Do not merge.

## This PR

- Inventory main-catalog Image cells (191) and the GPT Image subproject (51).
- Embed only stills with an exact `data/public-media-rights.json` grant: the eight ailingqu CC BY 4.0 GIFs, now in GPT Image atlas Image cells.
- Keep official Qwen4 / MedGemma 2 / MiniMax M4 identification stills source-link-only. Shared brand frames are not case results.
- Record two newly confirmed X result stills (itspsneha vitamin table, tokifyi Vancouver) in `data/case-images.json` as archive harvest only; do not embed them.
- Leave remaining Image cells as source-link / preview-permission-pending rather than unlicensed or mismatched art.

## Boundary

Separate PR only; no merge, deployment, or new media-rights grants for X/web cases. MIT covers source code only. AI translations are not human-reviewed.
