# Current plan

## Goal

Add official, independently opened showcases for newly released models (Qwen4-35B-A3B, MedGemma 2, MiniMax M4) and present the catalog in reverse-engineering-atlas–style three-column tables, without merging.

## This PR

- Keep model-family sections (atlas platforms → this repo’s families; versions stay the inner grouping).
- Add Gemma (MedGemma 2) and MiniMax (M4) as new families; keep every previous case.
- Put official Qwen4-35B-A3B first inside Qwen without recategorizing author-labeled preview posts.
- Generate README and catalog tables from data + renderer: Image / Project / What you get (and locale equivalents). Provenance stays in metadata, not as a table column.
- Record official publisher covers with source URL and verification date 2026-12-05 (Beijing). Link those covers on GitHub READMEs only; do not copy bytes into the repo or remote-embed them on Pages.

## Boundary

Separate draft PR only; no merge, deployment, or new media-rights grants. Do not rehost unauthorized media. AI translations are not human-reviewed.
