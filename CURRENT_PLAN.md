# Current plan

## Goal

Remove the two ungranted Claude stills that landed in Git on #21, while keeping their verified source URLs.

## This PR

- Delete `assets/thumbs/x-itspsneha-fable52-clip.jpg` and `assets/thumbs/x-tokifyi-fable52-clip.jpg`.
- Keep `image_url` / provenance in `data/case-images.json`; mark `download=not_archived` so catalog Image cells stay source-link-only.
- Do not add a media-rights grant. GPT Image ailingqu embeds from #21 stay as they are.

## Boundary

Follow-up to merged #21 / Codex P1. No merge of this branch unless requested. MIT covers source code only.
