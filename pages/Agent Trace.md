- **Blip:** [Agent Trace](https://www.thoughtworks.com/radar/platforms/agent-trace)
- **Time:** ~40 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know [[Git]], and that you use a coding agent.

---

## Current state (late 2026)

`git blame` tells you who committed a line, but not whether a person, an agent or both wrote it. In January 2026, Cursor proposed Agent Trace, an open specification for recording that: which contributions came from humans or AI, which model, and which conversation, at the level of files and lines, independent of the version control system and of where the traces are stored. The April 2026 Radar put it in Assess, noting early support from tools like Cline, OpenCode and [[Git AI]]. The specification is still a draft (version 0.1, status "RFC"), and its GitHub repository was no longer reachable in December 2026. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what Agent Trace records, and what it deliberately leaves out.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/agent-trace) (~1 min) — the gap in `git blame`, the contributor types (human, AI, mixed, unknown), and the early adopters.
- [ ] **~15 min** · Read: [Agent Trace](https://agent-trace.dev/) (specification, Jan 2026, ~5 min for these sections) — read "Motivation", "Goals", "Non-Goals" and "Terminology", and skim the core specification to see what a trace record contains.

## Level 2 — What would your team need? (~20 min)

Decide whether AI attribution matters for your code, and what you'd record.

- [ ] **~20 min** · **Do:** Pick a recent change you made with a coding agent. Write, by hand, what a trace record for it would say: which files and lines came from the agent, which you edited, which model, and where the conversation lives. Then list the questions your team would want such records to answer, like "which code did an agent write without review?" or "why was this line written this way?". Done when you can say whether your team needs a tool like Git AI now, or whether it can wait for the standard to settle.

## Wrap-up

This plan covers the specification. A working implementation, with a hands-on exercise, is covered in [[Git AI]].

## Review the blip

- [ ] **~5 min** · Re-read [Agent Trace](https://www.thoughtworks.com/radar/platforms/agent-trace) now that you know the topic.

## Related blips

- **[[Git]]**: Agent Trace adds AI attribution to version control systems such as Git.
- **[[Mercurial]]**: another version control system the specification supports.
- **[[Jujutsu]]**: a newer, Git-compatible version control system that the specification also supports.
- **[[Git AI]]**: an implementation that records AI attribution line by line, following the specification.
