- **Blip:** [Feedback sensors for coding agents](https://www.thoughtworks.com/radar/techniques/feedback-sensors-for-coding-agents)
- **Time:** ~1 hour 35 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a coding agent such as [[Claude Code]] on real projects.

---

## Current state (late 2026)

Compilers, linters and tests have always told developers when something is wrong. By early 2026, practitioners had noticed that agents work much longer and better when they get that feedback themselves, and called it "back pressure". By April 2026 it was part of a bigger idea, the *harness*: everything around the model that steers it, of which feedback sensors are the half that checks the result. Agent tools now support it directly, with hooks that run checks after every edit. The technique isn't in the November 2026 Radar, but several of its newer blips build on it, like [[Habit Hooks]] and [[Production-aware coding agents]].

## Level 1 — What it is (~20 min)

Explain why an agent with automated feedback needs less steering.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/feedback-sensors-for-coding-agents) (~1 min) — note the two ways to wire in the checks (a reviewer agent, or a companion process), and the advice to run them before the commit.
- [ ] **~15 min** · Read: [Don't waste your back pressure](https://banay.me/dont-waste-your-backpressure/) (Moss, Jan 2026, ~3 min) — cited by the blip. A short essay on why agents with automated feedback can take on longer tasks, and on what to give them: build systems, type checkers, tests, linters, even proof assistants.

## Level 2 — Where sensors fit (~35 min)

Place feedback sensors in the wider picture of how you steer an agent.

- [ ] **~35 min** · Read: [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) (Birgitta Böckeler, martinfowler.com, Apr 2026, ~11 min) — a mental model for everything around the agent: *feedforward* (instructions, before it acts) and *feedback* (sensors, after it acts), each either *computational* (deterministic, like a linter) or *inferential* (another model). Read at least up to "Timing: Keep quality left", which is the blip's advice to check during the session, not after the commit.

## Level 3 — Wire one in (~40 min)

Give your agent a sensor that runs on its own.

- [ ] **~40 min** · **Do:** In a project of yours, pick a check that's fast and deterministic: the type checker, the linter, or a focused test suite. Make your coding agent run it automatically after it edits files, for example with a [Claude Code hook](https://code.claude.com/docs/en/hooks-guide) on file edits, and make sure the agent sees the failures. Then give the agent a task that's likely to break the check, and watch whether it fixes the failure without you. Done when the agent has corrected itself at least once.

## Wrap-up

This plan covers it. Sensors that coach an agent on design problems, instead of just reporting rule violations, are covered in [[Habit Hooks]]. Extending the sensors to production signals is covered in [[Production-aware coding agents]], and evaluating the whole harness in [[Harness quality evaluation]].

## Review the blip

- [ ] **~5 min** · Re-read [Feedback sensors for coding agents](https://www.thoughtworks.com/radar/techniques/feedback-sensors-for-coding-agents) now that you know the topic.

## Related blips

- **[[Curated shared instructions for software teams]]**: shared instructions steer the agent before it acts, and feedback sensors check its work after.
