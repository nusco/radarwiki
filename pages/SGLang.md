- **Blip:** [SGLang](https://www.thoughtworks.com/radar/tools/sglang)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know roughly how an LLM generates text, token by token.

---

## Current state (late 2026)

SGLang came out of the LMSYS research group (UC Berkeley and Stanford, among others) in January 2024, as a serving engine for LLMs. Its key idea, RadixAttention, keeps the model's intermediate results (the KV cache) for prompt prefixes, and reuses them across requests, so prompts that share a long beginning, like an agent's system prompt or few-shot examples, get much cheaper. It has since become one of the two main open-source serving engines, with [[vLLM]], and is used in production by large companies. The April 2026 Radar put it in Assess for teams that self-host models, especially for agentic workloads. It isn't in the November 2026 Radar.

## Level 1 — What it is (~10 min)

Know what SGLang is for, and who needs it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/sglang) (~1 min) — RadixAttention, and the workloads where it shines: long shared prompts and few-shot examples.
- [ ] **~5 min** · Skim: [SGLang](https://github.com/sgl-project/sglang) (README) — the features list and the adoption claims, to place it among serving engines.

## Level 2 — How it works (~30 min)

Explain why reusing the KV cache across requests saves so much work.

- [ ] **~30 min** · Read: [Fast and Expressive LLM Inference with RadixAttention and SGLang](https://lmsys.org/blog/2024-01-17-sglang/) (Lianmin Zheng, Ying Sheng and others, LMSYS, Jan 2024, ~8 min) — the launch post by its creators. Focus on RadixAttention: how a radix tree of shared prefixes lets the engine skip recomputing them. The benchmark numbers are from 2024, and both SGLang and its competitors have improved since.

## Level 3 — Would it help you? (~25 min)

Estimate how much your own workload would gain from prefix caching.

- [ ] **~25 min** · **Do:** Take an LLM-based application or agent you know, and look at the prompts it sends: how much of each prompt is the same across calls (system prompt, tool definitions, examples), and how much is new? Estimate the shared fraction. If you have access to a GPU, serve a small open model with SGLang and send the same batch of shared-prefix requests twice, noting the speedup. Either way, write down whether self-hosting with SGLang would pay off, compared with a hosted API that offers prompt caching.

## Wrap-up

This plan covers it for a generalist. Deploying SGLang at scale on Kubernetes is the territory of tools like [[llm-d]] and [[KServe]].

## Review the blip

- [ ] **~5 min** · Re-read [SGLang](https://www.thoughtworks.com/radar/tools/sglang) now that you know the topic.

## Related blips

- **[[vLLM]]**: the other main open-source serving engine, which SGLang is usually compared with.
- **[[LiteLLM]]**: a gateway that can route requests to models served by SGLang and other engines.
- **[[MLX]]**: Apple's framework for running models locally, another way to serve open models.
