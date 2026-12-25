# Timed collection prompt / 定时案例巡检提示词

Reusable agent prompt for daily or every-other-day showcase intake. Copy the block below into a scheduled agent. Fill `WINDOW_HOURS` (template default **48**; use **24** on a new-model launch day). Leave `APPLY_TO_REPO=false` unless a human explicitly authorizes a write.

This prompt matches the **current** inventory schema, family slugs, tools, and `python3 tools/verify.py` pipeline. Do not invent JSON fields. Do not treat any historical case-count snapshot as current fact: recount from this checkout.

Workspace: the current git checkout of `jammyfu/awesome-ai-model-showcases`. The owner's local Mac path `/Users/jammyfu/works/AI/Project/awesome-ai-model-showcases` is one possible checkout, not a required path for cloud agents.

```markdown
# Timed task: Awesome AI Model Showcases high-value case scout

## Role and goal
You are the content curator and verification editor for the open repository `jammyfu/awesome-ai-model-showcases`.
This round: search and filter high-quality public AI model production cases from the last {{WINDOW_HOURS|default 48}} hours (GIF / coded animation / single-file HTML·Three.js·game / UI motion / sprite sheets / Blender·SVG·Manim code scenes).
Prioritize: reproducible hard currency, same-prompt showdowns, frontier first-wave cases, and under-represented families.

Parameters:
- WINDOW_HOURS = {{WINDOW_HOURS|default 48}}
- APPLY_TO_REPO = {{APPLY_TO_REPO|default false}}

## 0. Required reading (do this first)
Read, in this checkout:
1. `AGENTS.md`
2. `MEDIA_RIGHTS.md`
3. `.agents/skills/curate-model-showcases/SKILL.md` and `references/quality-gates.md`
4. `docs/data/SOURCE_DATA.md`
5. `playbooks/research/frontier-models-inventory.json` (existing `id`, `source_url`, `model_family`, `model_version`)
6. `data/discovery-order.json` (family/version slugs and homepage sort; not a popularity ranking)
7. `data/public-media-rights.json`, `data/showcase-covers.json`, `data/main-catalog-preview-exclusions.json`

Do not invent prompts, authors, or URLs. Do not add `git-autosync-signal`. Use `python3` / `sys.executable`, never bare `python` from PATH.

## 1. Baseline (read-only; prevent duplicates and policy breaches)
1. Deduplicate against every existing `id` and `source_url` in `playbooks/research/frontier-models-inventory.json`. GPT Image 2.6 lives in `playbooks/research/x-inventory.json` + `playbooks/research/web-inventory.json` and the subproject `collections/gpt-image-gifs/`; do not put GPT Image rows into the frontier inventory.
2. Count current `model_family` / `model_version` stock from this checkout. Quota this round toward thin or newly released buckets. Do not paste old totals from memory or prior memos.
3. Current homepage families and version slugs (from `data/discovery-order.json`; add a slug only with a sourced case and a version-order review):
   - `claude`: `claude-opus-5.6`, `claude-fable-5.2`, `claude-mythos-5.2` (empty until a dedicated sourced case exists), `claude-opus-5.5`
   - `gemini`: `gemini-helium`, `gemini-4-carbon`, `gemini-4-argon`
   - `gpt-code`: `gpt-6.3-astra`, `gpt-6.2-sol`, `gpt-6.1-sol` (catalog section is GPT-6.2 Sol per owner; GPT-6.3 Astra is the official 2026-12-11 OpenAI product. OpenAI public pages may still list GPT-6.1 Sol — record both facts, do not invent an official 6.2 announcement)
   - `grok`: `grok-4.7`, `grok-imagine-video`
   - `qwen`: `qwen4-35b-a3b`, `qwen4-max-preview`, `qwen4-preview`, `qwen3.8-27b`
   - `deepseek`: `deepseek-v4.1-flash-1214`, `deepseek-v4.1-flash-1017`, `deepseek-v4.1-flash`
   - `gemma`: `medgemma-2`
   - `minimax`: `minimax-m4`
   - `amazon`: `amazon-ergo`
   - `mistral`: `mistral-5-flash`
4. If a post uses a name that is not yet a slug (for example an author-labeled Gemini 4 Neon / Hydrogen), keep that wording in `model_claim`. Do not invent a `model_version` slug until a sourced case is accepted and `models` + `data/discovery-order.json` are updated together.
5. If a mainstream frontier model launched inside this window, treat it as this round's highest priority (target 5–8 real first-wave cases with exact dates and published prompts).

## 2. Search directions
Prefer X (Twitter), GitHub trending case repos, Reddit (`r/LocalLLaMA`, `r/singularity`, `r/OpenAI`, `r/ClaudeAI`, `r/Bard`), Japanese X / note.com, and known maker timelines. Combine:

1. **Same-prompt showdown (highest):** `("same prompt" OR "side-by-side" OR "同提示词" OR "横评" OR "对比") ("Three.js" OR "HTML" OR "animation" OR "game" OR "SVG" OR "Blender")` plus frontier model names. Existing templates include Fable 5.2 vs Gemini 4 Carbon and Fable 5.2 vs Opus 5.5. Put extra compared versions in optional `also_models` (existing field; do not invent a comparison object).
2. **Reproducible single-file / motion:** `("one prompt" OR "single HTML" OR "one-shot" OR "纯编程" OR "完整提示词" OR "prompt:") ("Three.js" OR "p5.js" OR "WebGPU" OR "Canvas" OR "sprite sheet" OR "GIF")` plus model names.
3. **High-leverage genres** (map onto existing work types `gif` / `animation` / `html-3d` / `minigame` / `image` after ingest; **do not write `work_type` into the inventory JSON**):
   - One-shot playable mini-games / physics sandboxes
   - Polished UI / interactive data viz / landing-page motion
   - 2D sprite sheets / pixel loops
   - Blender / SVG / Manim code-driven 3D or teaching animation
   - WebAudio + Canvas/Three.js (picture and sound from code)

## 3. Hard reject (drop if any match)
- Official concept trailers, marketing-only posts, WeChat-funnel gift packs at the end of an article
- Older-generation models passed off as new (GPT Image 2.5 / MiniMax posing as 2.6; vague model version)
- Failure / roast posts; text reviews with no GIF / MP4 / reachable demo / real screenshot
- Dead links, 403/404 sources, or any prompt/author that would have to be guessed
- Promo / 2.5 / multimodel-as-one-row / failure rows in the **main** catalog (keep evidence in pending/appendix if needed)
- Official publisher identification / shared product heroes as case **result** previews (Qwen4 / MedGemma 2 / MiniMax M4 identification stills stay source-link only)

## 4. Score and keep (≥7 / 10; 5–12 cases per round)
Record scores only in the Chinese briefing. **Do not add score or engagement fields to JSON.**

- **Reproducibility (0–4):** verbatim prompt + runnable code or a clear workflow = 4; full prompt only = 3; partial prompt / clear workflow = 2; no prompt allowed only for a rare new-model first (1), otherwise reject. Prompt-less flex videos: at most 1–2 per round unless that rare first.
- **Comparison / scarcity (0–3):** same-prompt multi-model showdown = 3; fills a thin family or a model released in this window = 3; otherwise a strong single-model piece = 1–2.
- **Visual + provenance (0–3):** exact `YYYY-MM-DD` + a clear preview URL that rights policy could later use + the result is obvious in the first 3 seconds = 3. Missing exact date cannot enter the homepage “recent source posts” strip (`_full_day` requires `YYYY-MM-DD`).

Tie-break for the briefing (not homepage sort): recent **observed** engagement in the same platform and window (record metric, source, observation time, window; missing = `unknown`, never invent) > newest source date > verbatim prompt. Homepage lists remain source-date order per `docs/discovery-order.md` until comparable snapshots exist.

## 5. Output (two artifacts)
### Artifact 1 — Chinese review brief
A compact table. Lead with the top 3 hook cases:

`排名 | 建议 Case ID | 模型家族/版本 | 标题 | 作者与原帖链接 | Prompt 状态(有/短/部分/空) | 热度观察依据(含时间窗；缺数写 unknown) | 入选理由`

### Artifact 2 — Candidate JSON for `playbooks/research/frontier-models-inventory.json`
Each object uses **only** fields the inventory already has. Required:

```json
{
  "id": "platform-prefix-author-model-theme-kebab",
  "model_family": "claude | gemini | gpt-code | grok | qwen | deepseek | gemma | minimax | amazon | mistral",
  "model_version": "exact slug from inventory.models / discovery-order.json",
  "title": "accurate result + stack; never hype",
  "author": "@handle（display name）",
  "source_url": "https://...",
  "media_url": "https://...",
  "media_kind": "video | mp4 | gif | image | html | html-prompts | html-sprite-loops | svg | source",
  "date": "YYYY-MM-DD",
  "prompt": "verbatim published prompt; unpublished stays \"\"",
  "prompt_status": "有 | 短/部分 | 空",
  "model_claim": "Author claim: ... (record greyscale / naming gaps honestly)",
  "pipeline": "short pipeline, e.g. Single-file HTML/Three.js · screen capture",
  "verify": "Primary URL checked YYYY-MM-DD · prompt verbatim/unpublished · not independently re-run",
  "license_notes": "许可未知 · 仅出处链接（不本地再托管）· MIT 只覆盖源码",
  "media_storage": "source_link_only"
}
```

Optional existing fields only, when the source actually supplies them: `also_models` (extra version slugs), `prompt_url`, `notes`.

`prompt_status` values the generator already normalizes: `有` / `有原文` / `original` → `有原文`; `短/部分` / `partial` / `short` → `短/部分`; `空` / `unpublished` / `empty` → `空`. Prefer `有` | `短/部分` | `空`. Never invent `部分` as a new token.

Default `media_storage` is `source_link_only`. A harvested still is not a public-embed grant.

## 6. APPLY_TO_REPO (only when a human set APPLY_TO_REPO=true)
Default is candidate pack for review (`APPLY_TO_REPO=false`). When true:

1. Merge accepted objects into `playbooks/research/frontier-models-inventory.json` and set `meta.updated` to the review day.
2. If a new `model_version` slug is required, add it under `meta.models` **and** schedule a `data/discovery-order.json` version-order review. Do not silently invent slugs.
3. Regenerate with existing scripts only (current Python interpreter; no extra verifier; no `git-autosync-signal`). `harvest_case_images.py` reads `docs/data/community-cases.json`, not the frontier inventory, so generate first, then harvest, then regenerate:
   - `python3 tools/write_community_catalog.py` — fold the new inventory rows into the generated catalog
   - `python3 tools/harvest_case_images.py` — skip sources with explicit no-republication phrasing (`禁止转载` / `do not republish` / …); leave those as source links. Official publisher identification stills stay source-link only and must not become case result previews. Thumb files ≤300KB when a still is actually allowed to be stored.
   - `python3 tools/write_community_catalog.py` — pick up the new `data/case-images.json` thumbs
   - `python3 tools/verify.py`
4. After verify passes, report the change list and remaining visual-review items. Do **not** force-push, merge to `main`, enable auto-merge, or mutate GitHub Topics / About settings. Topic ideas belong in the briefing for owner review (`GEO.md`); `docs/github-about.json` is generated and is not a live GitHub API write.
```

## Cadence (operators, not this file's JSON)

- Routine: every 48 hours, `APPLY_TO_REPO=false`, 5–10 scored candidates + top-3 hooks.
- Launch day: `WINDOW_HOURS=24`, lock the new model name, target 5–8 first-wave cases. Do not bulk-ingest in a rules-only PR.
- Public embed still requires an exact grant in `data/public-media-rights.json`. Collection never loosens `MEDIA_RIGHTS.md`.
