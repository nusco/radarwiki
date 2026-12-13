- **Blip:** [Ralph loop](https://www.thoughtworks.com/radar/techniques/ralph-loop)
- **Time:** ~1 hour 45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a command-line coding agent, such as [[Claude Code]].

---

## Current state (late 2026)

Geoffrey Huntley named the technique after Ralph Wiggum of *The Simpsons* in July 2025: in its purest form, it's a Bash loop that feeds the same prompt to a coding agent forever, with a fresh context each time. It went viral at the turn of 2026, when practitioners such as Matt Pocock published guides, and agent tools added Ralph modes and plugins. The April 2026 Radar put it in Assess, as a simpler alternative to teams and swarms of agents, at a high token cost. It isn't in the November 2026 Radar, but its ideas live on in [[Unattended overnight agentic builds]], which lists what a team needs before it can trust an agent working alone.

## Level 1 — What it is (~25 min)

Explain how a Ralph loop works, and why each iteration starts from a fresh context.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/ralph-loop) (~1 min) — the core idea: a single agent, a fixed prompt, a fresh context window per iteration, and a codebase that converges toward the specification.
- [ ] **~20 min** · Read: [Ralph Wiggum as a "software engineer"](https://ghuntley.com/ralph/) (Geoffrey Huntley, Jul 2025, ~7 min for the first part) — the original post, cited by the blip. Read up to the first examples of prompts: what the loop looks like, why one task per loop, and why its defects are "deterministically bad". The rest is a long, opinionated collection of tuning tips.

## Level 2 — How to run one well (~45 min)

Set up the scope, progress tracking and feedback that keep an unattended loop on track.

- [ ] **~45 min** · Read: [11 Tips For AI Coding With Ralph Wiggum](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum) (Matt Pocock, AI Hero, Jan 2026, 20 min) — a practical guide to running agents in a loop while you're away: how to scope tasks, how the agent tracks progress in files instead of its context, and which feedback loops keep it honest.

## Level 3 — Try it (~35 min)

Run a small loop, and see where it converges and where it goes wrong.

- [ ] **~35 min** · **Do:** In a throwaway repository, write a short specification for a small program, like a command-line to-do list, and a prompt that tells the agent to pick one unfinished item from a plan file, implement it with tests, mark it done, and commit. Run the prompt in a loop with a fresh agent session each time, inside a sandbox (see [[Agent sandboxing]]), and cap the number of iterations. Watch the first few iterations, then look at the result. Done when you can say what kept it on track, what it got wrong, and roughly how many tokens it spent.

## Wrap-up

This plan covers it. The loop depends on good automated feedback, covered in [[Feedback sensors for coding agents]], and on a clear specification. The alternatives the blip contrasts it with have their own plans: [[Team of coding agents]] and [[Coding agent swarms]].

## Review the blip

- [ ] **~5 min** · Re-read [Ralph loop](https://www.thoughtworks.com/radar/techniques/ralph-loop) now that you know the topic.

## Related blips

- **[[Team of coding agents]]**: the orchestrated alternative, with several specialized agents, that the Ralph loop avoids for simplicity.
- **[[Coding agent swarms]]**: the massively parallel alternative, also contrasted with Ralph's single agent.
