- **Blip:** [AI team assistants](https://www.thoughtworks.com/radar/techniques/ai-team-assistants)
- **Time:** ~1 hour
- **Radar edition:** April 2024 and October 2024
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've used an AI coding assistant or chat assistant at work.

---

## Current state (late 2026)

Most AI tools for software development help one person at a time. The blip argued for assistants that help the whole team: shared prompts that encode the team's practices, such as how to write a user story or run a threat model, plus access to the team's knowledge through RAG, for work beyond coding, such as requirements analysis. Thoughtworks built and open-sourced its own, Haiven, and products like [[Unblocked]] and Atlassian's Rovo moved into the space. The idea won, but its form changed: with coding agents, teams now share instructions, skills and tools in their repositories, as [[Curated shared instructions for software teams]] describes, and Thoughtworks archived Haiven's repository in July 2026.

## Level 1 — What it is (~30 min)

Know what a team assistant adds, through a real case.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/ai-team-assistants) (~2 min) — read both versions: the "10x team" instead of 10x engineers, standardized prompts and knowledge sources.
- [ ] **~25 min** · Read: [Using AI for requirements analysis: A case study](https://www.thoughtworks.com/insights/blog/generative-ai/using-ai-requirements-analysis-case-study) (Birgitta Böckeler et al., Thoughtworks, Sep 2024, ~8 min) — a team that used an assistant with shared prompts and domain context for analysis work, and what they learned about where it helped.

## Level 2 — Assist your team (~30 min)

Turn one of your team's practices into a shared prompt.

- [ ] **~30 min** · **Do:** Pick a recurring team task that isn't coding, such as writing user stories, preparing a retrospective or drafting acceptance criteria. Write a prompt that encodes how your team does it, including your conventions and an example, and give it whatever context it needs, like a glossary of your domain. Try it on two real cases, then share it with a teammate and ask them to try it. Done when a teammate gets a useful result without your help, and you know where the prompt should live so the team can find and improve it.

## Wrap-up

This plan covers it. Sharing instructions with coding agents across a team, today's form of the idea, is covered in [[Curated shared instructions for software teams]].

The blip mentions Haiven, Thoughtworks' open-source team assistant. I left it out, since its repository is archived.

## Review the blip

- [ ] **~5 min** · Re-read [AI team assistants](https://www.thoughtworks.com/radar/techniques/ai-team-assistants) now that you know the topic.

## Related blips

- **[[Unblocked]]**: a platform that pulls together a team's knowledge sources and integrates them into team members' tools.
