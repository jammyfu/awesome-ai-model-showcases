# Discovery order / 展示排序

Reviewed: **2026-12-19**. Configuration: [data/discovery-order.json](../data/discovery-order.json). The five README editions and generated version catalogs share that configuration. It is editorial navigation, not a model performance or popularity benchmark.

## Priority contract

1. Honor an explicitly requested topic focus or important new platform/version within the relevant category. Record the reason and source; do not infer official availability from a community label.
2. Where popularity is measured, compare only compatible metrics, sources, observation times, and windows within the same scope. Keep `metric`, `source`, `observed_at`, `window`, and `reason`. Never compare a video's views with a repository's stars as if they were the same measure.
3. Missing popularity is unknown, never zero. Disclose incomplete coverage and fall back to a named editorial order rather than manufacturing a leaderboard.
4. Within a version, use complete source dates newest first, with descending case ID as the same-day tie-breaker. Missing or partial dates go last. A list labeled recent posts remains date-based and is not called a popularity ranking.
5. Timed collection may rank **candidates** by recent observed engagement in the review brief (`unknown` if missing; never invent counts). That briefing order is not homepage sort and must not be written into inventory JSON. See [timed collection prompt](../playbooks/timed-collection-prompt.md).

## Current implementation and limits

Main records still have no comparable engagement metrics or observation timestamps. Family order therefore stays stable: Gemma, MiniMax, and Amazon Ergo remain after the original six families, and Mistral is appended after Amazon Ergo; no family is presented as more popular. Version priorities are explicit. Gemini Helium precedes Gemini 4 Carbon / Argon. DeepSeek V4.1 Flash 1214 precedes Flash 1017 and Flash. Mistral 5 Flash precedes Mistral 5 Nano. Official Qwen4-35B-A3B still precedes author-labeled Qwen 4 Max Preview / Qwen 4.0 Preview and Qwen3.8 27B. Each family example comes from its first populated priority version.

The current renderer **does not calculate popularity scores**. Before enabling a popularity sort, collect compatible source-linked snapshots, define their scope and missing-data treatment, and add comparator/coverage tests. Do not merely change `status` to imply a ranking has been implemented.

## 简体中文

先遵循用户明确指定的专题重点或重要新平台／版本；有可核实且同口径的热度数据时，再在同层级中比较热度。必须记录指标、来源、采样时间、统计窗口和排序理由。缺失不记为零，最新也不等于最热。定时巡检可在审校简报里按近期观察到的互动排序候选，缺数标 `unknown`，不得把热度写入 inventory JSON，也不得把简报排序当成首页排序。

当前主案例仍没有可比互动量，因此不编造模型热度榜。原有六个家族顺序保持稳定，其后仍是 Gemma、MiniMax 与 Amazon Ergo，并再追加 Mistral。版本采用明确的编辑优先级：Gemini Helium 提到 4 Carbon / Argon 前面；DeepSeek V4.1 Flash 1214 提到 1017 与 Flash 前面；Mistral 5 Flash 提到 5 Nano 前面。官方 Qwen4-35B-A3B 仍提到作者标注的 Qwen 4 Preview 与 Qwen3.8 27B 前面。来源日期只用于同版本内排序和明确标为「近期原帖」的列表。日后真正启用热度排序，须先补证据、比较规则与测试。
