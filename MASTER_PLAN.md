# Master plan

## Stage 1 — Catalog positioning

Community collection library, not this-site playbook gallery. Done on PR #2.

## Stage 2 — Local media archive

Download and file the main GPT Image table cases with attribution. Completeness checks. Done on earlier PRs.

## Stage 3 — Model-family rename and restructure (Phase 1)

Rename to `awesome-ai-model-showcases` / AI 模型制作案例集. Organize the catalog by model family; GPT Image becomes one subsection; other families reserved empty. No new cases in this stage.

## Stage 4 — Multi-model case collection (Phase 2)

Add sourced showcases for newest frontier models and mainstream previous-generation models (Claude, Gemini, GPT Sol/Astra, Grok, Qwen, DeepSeek, Gemma, MiniMax, etc.). Source-link by default unless a grant allows local archive.

Collection priorities (see `AGENTS.md` and `playbooks/timed-collection-prompt.md`; recount live stock each round):

1. Reproducible hard currency (verbatim prompt + runnable single-file code or a clear workflow). Strictly limit prompt-less flex videos except rare new-model firsts.
2. Same-prompt multi-model showdowns.
3. Quota tilt toward under-represented hot families and 24h first-wave collection.
4. High-leverage genres: one-shot playable games/physics sandboxes, polished UI/data viz, sprite sheets, Blender/SVG/Manim, WebAudio+visuals.
5. Front-page gate: exact `YYYY-MM-DD`, representative still/thumb only when rights allow, source permalink, author credit. Rank candidates by recent observed engagement; never invent counts. Homepage sort stays source-date order until comparable snapshots exist.

Default scout mode is a candidate pack (`APPLY_TO_REPO=false`). Writes use existing scripts only: generate the catalog, harvest stills from that generated catalog, regenerate, then `verify.py`. Do not force-push or merge to main from a collection run.

## Later

- Watch unwatched X MP4s only when someone actually reviews them
- Pending verification stays out of the main success count
- Do not expand into a generation product
