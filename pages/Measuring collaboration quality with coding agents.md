- **Blip:** [Measuring collaboration quality with coding agents](https://www.thoughtworks.com/radar/techniques/measuring-collaboration-quality-with-coding-agents)
- **Time:** ~50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a coding agent, and that you know why [[Coding throughput as a measure of productivity]] is misleading.

---

## Current state (late 2026)

As coding agents spread in 2025–2026, organizations reached for the easiest numbers: lines of code generated, tasks completed, time to first output. In April 2026 the Radar suggested measuring how well people and agents work together instead: how often the agent's first attempt is accepted, how many rounds a task takes, how much rework and review it causes. Agent tools have started to help, like Claude Code's `/insights` report. It's still an experimental practice, with no standard set of metrics, and it isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Tell collaboration metrics apart from throughput metrics, and say why they're more useful.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/measuring-collaboration-quality-with-coding-agents) (~2 min) — the list of metrics, and the advice to track them per team, next to the DORA metrics.
- [ ] **~10 min** · Read: [The Speed Trap](https://martinfowler.com/articles/reduce-friction-ai/#TheSpeedTrap) (Rahul Garg, martinfowler.com, Apr 2026, ~3 min) — cited by the blip. Read just this section: why time to first output hides the cost of review and rework, and which metrics show it.

## Level 2 — Measure your own collaboration (~35 min)

Look at your own sessions with an agent, and pick the metrics your team would track.

- [ ] **~35 min** · **Do:** If you use Claude Code, run `/insights` and read the report on your recent sessions ([what it covers](https://code.claude.com/docs/en/costs#analyze-your-usage-patterns)). Otherwise, look back at your last ten tasks with a coding agent. Either way, note for each task whether the first result was accepted, how many rounds of correction it took, and whether the change was reworked later. Then pick the two or three metrics from the blip that your team could track without much effort, and write down what you'd change if they got worse.

## Wrap-up

This plan covers it. Feeding what these metrics reveal back into the team's instructions and tools is covered in [[Feedback flywheel]], and the delivery metrics to track alongside them in [[DORA metrics]].

## Review the blip

- [ ] **~5 min** · Re-read [Measuring collaboration quality with coding agents](https://www.thoughtworks.com/radar/techniques/measuring-collaboration-quality-with-coding-agents) now that you know the topic.

## Related blips

- **[[Coding throughput as a measure of productivity]]**: the speed metrics that this technique is meant to replace.
- **[[DORA metrics]]**: the delivery metrics the blip recommends tracking alongside collaboration quality.
- **[[Feedback flywheel]]**: repeated back-and-forth with agents points to where the flywheel needs work.
- **[[Claude Code]]**: its `/insights` command reports on successes and problems across agent sessions.
