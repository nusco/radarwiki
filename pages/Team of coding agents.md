- **Blip:** [Team of coding agents](https://www.thoughtworks.com/radar/techniques/team-of-coding-agents)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** November 2025 and April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what subagents are, as covered in [[Subagents for better context management]].

---

## Current state (late 2026)

In November 2025, a team of coding agents meant a developer orchestrating a few agents with different roles, like an architect, a backend specialist and a tester, mostly through subagents. By April 2026, subagents were standard in coding agents, and Claude Code had added *agent teams*: a lead session that coordinates several teammate sessions, which can also message each other. The Radar keeps teams separate from [[Coding agent swarms]], even though some tools, Claude Code included, use the two terms interchangeably: a team is small and deliberate, while a swarm is large. Claude Code's agent teams are still experimental. The technique isn't in the November 2026 Radar.

## Level 1 — What it is (~10 min)

Tell a team of agents apart from a single agent with subagents, and from a swarm.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/team-of-coding-agents) (~3 min) — read both versions. November 2025 introduces role-specific agents, and April 2026 adds built-in orchestration and the distinction from swarms.

## Level 2 — How agent teams work (~35 min)

Explain how a lead agent coordinates teammates, and when that's worth the cost.

- [ ] **~35 min** · Read: [Claude Code Swarms](https://addyosmani.com/blog/claude-code-agent-teams/) (Addy Osmani, Feb 2026, ~11 min) — a tour of Claude Code's agent teams, written when the feature came out: the lead and its teammates, the shared task list, how teammates talk to each other, and the use cases where parallel agents pay off. Despite the title, it's about the small, coordinated teams this blip describes.

## Level 3 — Try it (~35 min)

Run a small team on a real task, and compare it with a single agent.

- [ ] **~35 min** · **Do:** Pick a pull request of yours, or a recent change. Following [Claude Code's agent teams docs](https://code.claude.com/docs/en/agent-teams), enable the experimental feature and ask the lead for a review by three teammates: one focused on security, one on performance, one on tests. Then ask a single session for the same review. Compare what each found, how long it took, and how many tokens it used. Done when you can say whether the team was worth it for this task.

## Wrap-up

This plan covers it. A single agent working alone in a loop, the simplest alternative, is covered in [[Ralph loop]].

## Review the blip

- [ ] **~5 min** · Re-read [Team of coding agents](https://www.thoughtworks.com/radar/techniques/team-of-coding-agents) now that you know the topic.

## Related blips

- **[[Coding agent swarms]]**: large numbers of agents working in parallel, which the blip deliberately keeps separate from small teams.
