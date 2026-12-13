- **Blip:** [RelationalAI](https://www.thoughtworks.com/radar/tools/relationalai)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know SQL, and roughly what a data warehouse like Snowflake does. A short plan: RelationalAI runs only inside Snowflake.

---

## Current state (late 2026)

Data warehouses hold huge amounts of data, but the relationships and business rules behind it often live only in people's heads or in scattered queries. RelationalAI runs as an application inside Snowflake, next to the data: you describe business concepts, relationships and rules as a model, written in Python with its PyRel library, and use built-in reasoners, like graph algorithms, to explore them as a knowledge graph. The November 2025 Radar put it in Trial for organizations with large, fast-changing data in Snowflake. Since then, RelationalAI has broadened its pitch to "decision intelligence", adding optimization and prediction to the graph reasoning, and agents that query its models. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what a semantic model and a knowledge graph add on top of warehouse tables.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/relationalai) (~1 min) — models of business concepts, the Graph Reasoner, and the use cases.
- [ ] **~10 min** · Skim: [Meet PyRel](https://docs.relational.ai/build/meet-pyrel) (RelationalAI docs, first sections) — how concepts, relationships and rules are declared over Snowflake tables in Python.

## Level 2 — A worked example (~30 min)

Follow a real graph problem through a RelationalAI model.

- [ ] **~30 min** · **Do:** Read the [BOM Reachability](https://docs.relational.ai/get-started/templates/bom-reachability/) template (RelationalAI docs, ~9 min): which raw materials every product depends on, through a bill of materials. Then sketch how you'd answer the same question with recursive SQL, and compare. If you have a Snowflake account, run the template. Done when you can say for which questions in your own data a graph model would help.

## Wrap-up

This plan covers it for a generalist. Defining business concepts over warehouse tables is also the job of a [[Semantic layer]], which is the more common choice when you only need consistent metrics.

## Review the blip

- [ ] **~5 min** · Re-read [RelationalAI](https://www.thoughtworks.com/radar/tools/relationalai) now that you know the topic.

## Related blips

- **[[Semantic layer]]**: another way to put business concepts and rules on top of warehouse tables, focused on metrics.
