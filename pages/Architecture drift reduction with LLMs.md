- **Blip:** [Architecture drift reduction with LLMs](https://www.thoughtworks.com/radar/techniques/architecture-drift-reduction-with-llms)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan builds on [[Feedback sensors for coding agents]].

---

## Current state (late 2026)

Coding agents copy the patterns they find in a codebase, including the bad ones, so architecture drifts faster than before. In early 2026, teams started running scheduled agents that scan for deviations and open small fixes, which OpenAI's Codex team compared to garbage collection. The April 2026 blip combines that idea with older architecture tests like ArchUnit, and uses LLMs both to catch violations that rules can't express and to fix them. The technique isn't in the November 2026 Radar. It's still young, and the main open question is how to review a steady stream of agent-made fixes.

## Level 1 — What it is (~15 min)

Explain why agents make drift worse, and the idea of continuous "garbage collection".

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/architecture-drift-reduction-with-llms) (~2 min) — the combination of deterministic tools and LLM evaluation, and the lessons learned: triage the first scan, keep fixes small, verify them.
- [ ] **~10 min** · Read: [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/) (Ryan Lopopolo, OpenAI, Feb 2026, ~3 min for this section) — read only "Entropy and garbage collection", cited by the blip. A team that spent every Friday cleaning up after agents switched to background tasks that scan for deviations and open small refactoring pull requests.

## Level 2 — Try it on a codebase (~55 min)

Check a codebase against its intended architecture, with a rule and an LLM, and fix one violation.

- [ ] **~10 min** · Skim: [ArchUnit User Guide](https://www.archunit.org/userguide/html/000_Index.html) (ArchUnit) — skim "Ideas and Concepts" and the examples of layer and dependency checks. If you don't work in Java, look for your stack's equivalent (for example, dependency-cruiser for JavaScript or import-linter for Python).
- [ ] **~45 min** · **Do:** In a codebase of yours, write down two architecture rules: one structural, which a tool can check (like "the domain layer never imports the web layer"), and one semantic, which only a reader can judge (like "services don't contain business rules that belong in the domain"). Check the first with your stack's architecture-test tool, and the second by asking your coding agent to review a module against it. Triage what you find, then ask the agent to fix one violation in a small, focused change, and run your tests to verify it.

## If you have extra time

- [ ] **~35 min** · Read: [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/) (Ryan Lopopolo, OpenAI, Feb 2026, ~12 min) — the rest of the post: how a team built a product with almost no hand-written code, and what it had to build around the agent to make that work.

## Wrap-up

This plan covers it. The technique depends on good feedback loops, so if you haven't built any, start with [[Feedback sensors for coding agents]]. The tools the blip names have their own plans: [[ArchUnit]], [[Spectral]] and [[Spring Modulith]].

## Review the blip

- [ ] **~5 min** · Re-read [Architecture drift reduction with LLMs](https://www.thoughtworks.com/radar/techniques/architecture-drift-reduction-with-llms) now that you know the topic.

## Related blips

- **[[Spectral]]**: a linter for API descriptions, which teams used to enforce API quality guidelines across services.
- **[[ArchUnit]]**: tests for Java architecture rules, one of the deterministic tools the technique builds on.
- **[[Spring Modulith]]**: module boundaries for Spring applications that can be verified, another source of deterministic checks.
- **[[Feedback sensors for coding agents]]**: drift reduction extends feedback sensors to later stages of delivery.
