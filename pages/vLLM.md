- **Blip:** [vLLM](https://www.thoughtworks.com/radar/languages-and-frameworks/vllm)
- **Time:** ~2 hours
- **Radar edition:** April 2024, October 2024 and November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know how LLMs generate text token by token, and have called a model through an API.

---

## Current state (late 2026)

Serving an LLM to many users at once is limited by GPU memory, much of it taken by each request's KV cache, the intermediate results the model keeps while generating. vLLM, which came out of UC Berkeley in 2023, manages that memory in pages, like an operating system's virtual memory (PagedAttention), and batches incoming requests continuously, which together raised throughput many times over. It exposes an OpenAI-compatible API, supports most open models and many kinds of hardware, and became the default engine for self-hosted models, with SGLang as its main open-source rival. The Radar followed it from Assess (April 2024) to Adopt (November 2025). It isn't in the 2026 Radars.

## Level 1 — What it is (~25 min)

Explain why vLLM serves more requests on the same GPUs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/vllm) (~3 min for all versions) — how teams deploy it, and its OpenAI-compatible API. The oldest version introduces continuous batching and deployment options.
- [ ] **~20 min** · Read: [vLLM: Easy, Fast, and Cheap LLM Serving with PagedAttention](https://blog.vllm.ai/2023/06/20/vllm.html) (Woosuk Kwon, Zhuohan Li et al., Jun 2023, ~6 min) — the launch post: the memory problem in LLM serving, and how PagedAttention solves it.

## Level 2 — Batching (~50 min)

Understand the other half of vLLM's speed.

- [ ] **~50 min** · Read: [How continuous batching enables 23x throughput in LLM inference](https://www.anyscale.com/blog/continuous-batching-llm-inference) (Cade Daniel et al., Anyscale, Jun 2023, ~18 min) — why naive batching wastes GPUs, how continuous batching fixes it, and benchmarks comparing vLLM with other engines of the time.

## Level 3 — Serve a model (~45 min)

Run vLLM, and call it like a hosted model.

- [ ] **~45 min** · **Do:** On a machine with a GPU, or a rented cloud GPU, follow the [Quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart.html) (vLLM docs) to serve a small open model with the OpenAI-compatible server. Call it with the OpenAI SDK by changing only the base URL. Then send twenty requests at once, and compare the total time with sending them one by one. Done when you can explain the difference using what you read in Levels 1 and 2.

## Wrap-up

This plan covers it for a generalist. Its main open-source alternative is covered in [[SGLang]], and finding GPUs to run it on across clouds in [[SkyPilot]].

## Review the blip

- [ ] **~5 min** · Re-read [vLLM](https://www.thoughtworks.com/radar/languages-and-frameworks/vllm) now that you know the topic.

## Related blips

- **[[SGLang]]**: the other main open-source serving engine, usually compared with vLLM.
- **[[Ray]]**: the distributed runtime that vLLM can use for serving across several GPUs and machines.
- **[[SkyPilot]]**: a way to deploy vLLM in the cloud, finding the cheapest available GPUs.
- **[[FastChat]]**: a serving platform that can host models with vLLM workers behind one OpenAI-compatible API.
