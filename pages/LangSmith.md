- **Blip:** [LangSmith](https://www.thoughtworks.com/radar/platforms/langsmith)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you've built an application on an LLM, ideally with [[LangChain]] or [[LangGraph]].

---

## Current state (late 2026)

LangSmith is the LangChain team's hosted platform for tracing, debugging and evaluating LLM applications: it records every chain, tool call and prompt, and manages datasets and experiments for evaluation. The November 2025 Radar put it in Trial, noting that its prompt evaluation and experimentation are more polished than open-source alternatives like Langfuse, but that it's proprietary SaaS and works best with LangChain and LangGraph. It has since leaned into agents and broader framework support. Choosing between it and an open-source tool usually comes down to how invested a team is in the LangChain ecosystem, and whether data can leave its infrastructure. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what LangSmith traces and evaluates.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/langsmith) (~1 min) — tracing and evaluation, and the trade-off of a proprietary, LangChain-centered platform.
- [ ] **~10 min** · Skim: [LangSmith Observability](https://docs.langchain.com/langsmith/observability) (LangChain docs) — what a trace contains, and how projects, runs and feedback fit together.

## Level 2 — Trace and evaluate (~40 min)

Trace an application, then run an evaluation over a small dataset.

- [ ] **~40 min** · **Do:** Follow the [Tracing quickstart](https://docs.langchain.com/langsmith/observability-quickstart) (LangChain docs) to send traces from a small LLM application to LangSmith. Then create a dataset of five inputs with expected outputs, and run an evaluation with one evaluator, following the [Evaluation quickstart](https://docs.langchain.com/langsmith/evaluation-quickstart). Change the prompt and compare the two experiments. Done when you can say whether the comparison would change how your team iterates on prompts.

## Wrap-up

This plan covers it for a generalist. The open-source alternative is covered in [[Langfuse]], and evaluation frameworks you run yourself in [[DeepEval]].

## Review the blip

- [ ] **~5 min** · Re-read [LangSmith](https://www.thoughtworks.com/radar/platforms/langsmith) now that you know the topic.

## Related blips

- **[[Langfuse]]**: an open-source, self-hostable alternative for tracing and evaluating LLM applications.
