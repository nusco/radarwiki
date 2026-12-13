- **Blip:** [Databricks Assistant](https://www.thoughtworks.com/radar/tools/databricks-assistant)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you work with Databricks. A short plan: it's an assistant built into one platform.

---

## Current state (late 2026)

Databricks Assistant is the AI assistant built into the Databricks workspace. Unlike a general-purpose coding assistant, it knows the workspace: the tables and columns in Unity Catalog, their lineage, and the notebook you're in. The November 2025 Radar put it in Trial for teams already on Databricks, as a pair programmer that writes multi-step SQL and Python, diagnoses errors and explains workspace-specific details. Since then, Databricks has renamed it **Genie Code** and made it an autonomous agent: it plans, runs code, reads the output and fixes its own errors, within the user's Unity Catalog permissions, and it's now billed by use. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what the assistant can do, and what has changed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/databricks-assistant) (~1 min) — what sets it apart from general coding assistants: native knowledge of the workspace and Unity Catalog.
- [ ] **~10 min** · Read: [Genie Code](https://docs.databricks.com/aws/en/notebooks/databricks-assistant-faq) (Databricks docs, ~4 min) — what the assistant has become: where it runs, how it acts on its own, how its actions are approved, and how permissions limit what it can touch.

## Level 2 — Try it on your data (~30 min)

Use the assistant on a real task, and check its work.

- [ ] **~30 min** · **Do:** In a Databricks workspace, open a notebook on tables you know, and ask the assistant for an analysis that needs a join and an aggregation, like monthly revenue by customer segment. Let it write and run the code, and check the result by hand. Then break a query on purpose and ask it to fix the error. Done when you can say where its knowledge of your catalog helped, and where it still guessed.

## Wrap-up

This plan covers it. General-purpose coding agents can also work with data, but without the catalog context; how they compare depends on where your data and code live.

## Review the blip

- [ ] **~5 min** · Re-read [Databricks Assistant](https://www.thoughtworks.com/radar/tools/databricks-assistant) now that you know the topic.

## Related blips

- **[[Databricks Agent Bricks]]**: Databricks' platform for building and running agents, from the same ecosystem.
