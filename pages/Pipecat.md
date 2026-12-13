- **Blip:** [Pipecat](https://www.thoughtworks.com/radar/languages-and-frameworks/pipecat)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you can write Python, and that you know what an LLM agent is.

---

## Current state (late 2026)

A voice agent has to chain several models in real time: speech-to-text (STT), an LLM, and text-to-speech (TTS), plus audio transport, interruptions and turn-taking, all within a few hundred milliseconds. Pipecat, an open-source Python framework started in late 2023 and maintained by the video company Daily, models this as a pipeline of swappable processors, so teams can change providers and iterate on conversations quickly. The April 2026 Radar put it in Assess: flexible and engineer-friendly, but a production deployment, especially self-hosted, still takes significant platform work. Its main competitor, LiveKit Agents, offers a more integrated production path. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain the parts of a real-time voice agent, and how Pipecat wires them together.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/pipecat) (~1 min) — the pipeline model, and the comparison with LiveKit Agents.
- [ ] **~15 min** · Read: [Pipecat Documentation](https://docs.pipecat.ai/getting-started/introduction) (Pipecat docs, introduction, ~5 min) — how a voice agent works, and how frames flow through a pipeline of processors.

## Level 2 — Talk to your own agent (~50 min)

Run a voice agent, swap one of its models, and see what affects latency.

- [ ] **~50 min** · **Do:** Follow the [Pipecat Quickstart](https://docs.pipecat.ai/getting-started/quickstart) (Pipecat docs) to run a voice bot locally and talk to it in your browser. Then change its personality in the system prompt, and swap one service, like the TTS voice or provider. Interrupt it mid-sentence and watch how it reacts. Done when you can say which part of the pipeline adds the most delay, and what you'd need to run it for real users.

## Wrap-up

This plan covers it for a generalist. Open text-to-speech models that a self-hosted pipeline could use are covered in [[Qwen 3 TTS]].

## Review the blip

- [ ] **~5 min** · Re-read [Pipecat](https://www.thoughtworks.com/radar/languages-and-frameworks/pipecat) now that you know the topic.

## Related blips

- **[[Qwen 3 TTS]]**: an open text-to-speech model, one of the components a Pipecat pipeline can use.
