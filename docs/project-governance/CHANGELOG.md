# Changelog

## 2026-12-06

- Documented high-star collection strategy and a reusable timed scout prompt. Default remains candidate pack (`APPLY_TO_REPO=false`). Schema, family slugs, harvest skip rules, and verify pipeline unchanged.

## 2026-11-06

- Hardened local-media validators after Codex P2 review of `7186396`: real format probe, full prompt compare, existing-archive links only, Luffy wording narrowed.
- Archived main-catalog media under `docs/cases/` with author, source, sha256, and full prompts.
- README and site now embed or link local files. Original URLs are citations.
- Added `tools/ingest_local_media.py`, `tools/validate_local_media.py`, `tools/verify.py`.
- Added readme-tech-visualizer PNG header and continuous-project-loop files.
