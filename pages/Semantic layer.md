- **Blip:** [Semantic layer](https://www.thoughtworks.com/radar/techniques/semantic-layer)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know basic SQL, and what a data warehouse is.

---

## Current state (late 2026)

BI tools like Business Objects had semantic layers in the 1990s, but they were locked inside each tool. Around 2021, the modern data stack revived the idea as code, under names like "metrics layer" (dbt MetricFlow, Cube). Then AI agents made it urgent: an LLM that writes SQL straight against raw tables gets plausible but wrong numbers, while one that queries defined metrics doesn't. In 2025–2026 the warehouses built semantic layers in (Snowflake Semantic Views, Databricks Metric Views), and vendors launched the Open Semantic Interchange (OSI) to make definitions portable. The technique isn't in the November 2026 Radar, but the trend is still growing.

## Level 1 — What it is (~40 min)

Explain why metric definitions drift without a semantic layer, and what the layer centralizes.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/semantic-layer) (~2 min) — what a semantic layer centralizes, why text-to-SQL gets it wrong, and the advice to start with one domain.
- [ ] **~35 min** · Read: [The missing piece of the modern data stack](https://benn.substack.com/p/metrics-layer) (Benn Stancil, Apr 2021, ~11 min) — the essay that started the modern revival. It explains, with examples, why metrics defined separately in every tool drift apart, and what a shared layer would look like. It predates AI agents, but the argument is the same.

## Level 2 — Semantic layers and AI (~25 min)

See how much a semantic layer changes the accuracy of an LLM that answers questions about data.

- [ ] **~25 min** · Read: [Semantic Layer vs. Text-to-SQL: 2026 Benchmark Update](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026) (dbt Labs, Apr 2026, ~8 min) — a benchmark of frontier models answering business questions, writing SQL directly or querying through the dbt Semantic Layer. It comes from a vendor, so read it for the failure modes: text-to-SQL gives plausible wrong answers, while a semantic layer fails loudly on questions it can't answer.

## Level 3 — Model one domain (~25 min)

Find where your metrics are defined today, and design the first few definitions.

- [ ] **~25 min** · **Do:** Pick one business domain you know, like orders or subscriptions, and three metrics that people ask about. For each metric, find every place it's currently computed: dashboards, SQL views, spreadsheets, application code. Write down where they disagree. Then write each metric's single definition: the tables, the joins, the filters and the business rules (for example, how refunds count). That's the model you'd put in a semantic layer.

Trying a semantic layer hands-on is covered in [[Cube Core]].

## If you have extra time

- [ ] **~25 min** · Read: [The Semantic Layer Is Back. Here's What We're Doing About It.](https://preset.io/blog/semantic-layer-is-back/) (Maxime Beauchemin, Preset, Jan 2026, ~8 min) — the creator of Apache Superset and Airflow on why semantic layers keep coming back, and how a BI tool can work with an external one. It's partly a product announcement, but the history is worth it.

## Wrap-up

This plan covers the technique for a generalist. The next step would be a specific tool, such as dbt MetricFlow, Cube or your warehouse's built-in layer.

## Review the blip

- [ ] **~5 min** · Re-read [Semantic layer](https://www.thoughtworks.com/radar/techniques/semantic-layer) now that you know the topic.

## Related blips

- **[[Metrics store]]**: the code-first approach that renewed interest in semantic layers.
- **[[Model Context Protocol (MCP)]]**: a common way to expose a semantic layer to AI agents, so they query defined metrics instead of raw tables.
