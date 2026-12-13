- **Blip:** [SAIF](https://www.thoughtworks.com/radar/techniques/saif)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you build, or plan to build, applications on top of LLMs.

---

## Current state (late 2026)

Google introduced its Secure AI Framework (SAIF) in 2023, and later published it as an interactive site: a map of the components of an AI system, the risks to each (like data poisoning and prompt injection), and the controls that mitigate them, split between those who train models and those who build on them. It has since added a section on agents, which can take actions on their own. The November 2025 Radar put it in Assess as a concise, practical playbook for securing LLM and agentic applications. It's one of several such frameworks, next to OWASP's lists of LLM risks and MITRE ATLAS. It isn't in the 2026 Radars.

## Level 1 — The map (~20 min)

Know how SAIF organizes AI risks and controls.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/saif) (~1 min) — the risk map, component analysis and mitigations, with a focus on agents.
- [ ] **~15 min** · Skim: [Risks](https://saif.google/secure-ai-framework/risks) (SAIF) — the list of risks, each with its causes, impact, mitigations and real examples. Note which ones fall on *model consumers*, the teams that build applications on someone else's model.

## Level 2 — Agents, and your own system (~45 min)

Apply SAIF's agent risks to a system you know.

- [ ] **~25 min** · Read: [Focus on Agents](https://saif.google/focus-on-agents) (SAIF, ~10 min) — the extension of the map for agents: what changes when a model can act on its own, and the matching controls.
- [ ] **~20 min** · **Do:** Pick an LLM application or agent you work on. Using the Risks page, choose the three risks that apply most, and for each write down the control you have in place, or the one you'd add. Done when you have a short list of gaps, ordered by what you'd fix first.

## Wrap-up

This plan covers it for a generalist. Finding the dangerous combinations of tools in an agent is covered in [[Toxic flow analysis for AI]], and the wider practice in [[Threat modeling]].

## Review the blip

- [ ] **~5 min** · Re-read [SAIF](https://www.thoughtworks.com/radar/techniques/saif) now that you know the topic.

## Related blips

- **[[Toxic flow analysis for AI]]**: a technique for finding one of the main agent risks that SAIF maps, the combination of untrusted input, private data and a way out.
- **[[Threat modeling]]**: the broader practice that a risk map like SAIF's supports.
