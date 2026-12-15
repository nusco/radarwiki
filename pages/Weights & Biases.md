- **Blip:** [Weights & Biases](https://www.thoughtworks.com/radar/platforms/weights-biases)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** October 2021, April 2024 and April 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you can write Python, and that you know roughly how a model is trained or how an LLM application is built. The exercises need a free W&B account, and the second one an LLM API key.

---

## Current state (late 2026)

Weights & Biases (W&B), founded in 2017, made its name with experiment tracking: a few lines of code log every training run's parameters, metrics and outputs to a dashboard, so data scientists can compare runs and reproduce results. It became a standard tool in ML research and industry. As LLM applications took off, it added Weave, a toolkit for tracing, evaluating and monitoring LLM apps and agents, which the 2025 blip focuses on. In May 2025, CoreWeave, a cloud provider for AI workloads, [completed its acquisition](https://coreweave.com/blog/coreweave-completes-acquisition-of-weights-biases) of W&B, which now runs as a product of CoreWeave, with its docs moved to CoreWeave's site. CoreWeave has said it will keep the platform working with any infrastructure.

## Level 1 — What it is (~10 min)

Know the two sides of W&B: experiment tracking and LLM observability.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/weights-biases) (~3 min) — read all three versions: from experiment tracking, to traces, to Weave's evaluations.

## Level 2 — Track experiments (~30 min)

Log training runs, and compare them in the dashboard.

- [ ] **~30 min** · **Do:** Follow the [Weights & Biases Quickstart](https://docs.coreweave.com/products/wandb/quickstart) (CoreWeave docs) to log a simple training run. Then run it three more times with different hyperparameters, such as the learning rate. Done when you can compare the four runs in a chart, and say which setting worked best.

## Level 3 — Trace and evaluate an LLM app (~40 min)

Use Weave to see inside an LLM application, and score it.

- [ ] **~40 min** · **Do:** Follow [Quickstart: Instrument and trace functions](https://docs.coreweave.com/products/wandb/weave/quickstart) (CoreWeave docs) to trace a small LLM application of yours, or the one in the guide. Look at the trace of a call, with its inputs, outputs, tokens and latency. Then build a small evaluation of ten examples with a scoring function, and run it on two versions of your prompt. Done when you can say which prompt is better, and show the evidence in Weave.

## Wrap-up

This plan covers it for a generalist. Other LLM observability platforms have their own plans, such as [[Langfuse]] and [[Arize Phoenix]].

## Review the blip

- [ ] **~5 min** · Re-read [Weights & Biases](https://www.thoughtworks.com/radar/platforms/weights-biases) now that you know the topic.

## Related blips

- **[[Experiment tracking tools for machine learning]]**: the category of tools that Weights & Biases started in.
- **[[Langfuse]]**: another platform for tracing and evaluating LLM applications.
- **[[Arize Phoenix]]**: an emerging open-source platform for LLM observability, in the same space as Weave.
- **[[Helicone]]**: an LLMOps platform focused on costs and monitoring across LLM providers.
