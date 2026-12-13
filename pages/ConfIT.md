- **Blip:** [ConfIT](https://www.thoughtworks.com/radar/tools/confit)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you write API tests. A short plan: ConfIT is a small, .NET-only library, and the idea behind it matters more than the tool.

---

## Current state (late 2026)

Rahul Garg, a Thoughtworks engineer, created ConfIT in 2022 as an open-source .NET library: API tests are defined in JSON (and now YAML) instead of code, and the same definitions run as component tests, with dependencies mocked, or as integration tests against a real environment. The April 2026 Radar put it in Assess because declarative tests are easier for both people and AI agents to generate and maintain, but warned that its community is small. The library is still maintained, and now ships with skills and plugins for coding agents. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what declarative API tests buy you, and why AI makes them more attractive.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/confit) (~1 min) — the benefits of a declarative layer, and the warning about the small ecosystem.
- [ ] **~15 min** · Read: [ConfIT — A Declarative Way to Define Your Integration Tests](https://www.linkedin.com/pulse/confit-declarative-way-define-your-integration-tests-rahul-garg/) (Rahul Garg, Mar 2022, ~5 min) — the author's motivation: the same test definitions for component and integration tests, and less boilerplate.

## Level 2 — Try the idea (~25 min)

Rewrite an API test declaratively, and judge the result.

- [ ] **~10 min** · Skim: [ConfIT](https://github.com/techygarg/ConfIT) (README) — what a test definition looks like, and the two levels it runs at.
- [ ] **~15 min** · **Do:** Take one API test from a project of yours. If it's .NET, rewrite it as a ConfIT test definition. Otherwise, write the same test as a JSON or YAML definition of your own design: the request, the mocked dependencies and the expected response. Then ask a coding agent to generate three more test cases in the same format. Done when you can say whether the declarative version is easier to read and to extend than the original.

## Wrap-up

This plan covers it. Before you adopt ConfIT in a .NET codebase, check its maintenance and community, as the blip advises.

## Review the blip

- [ ] **~5 min** · Re-read [ConfIT](https://www.thoughtworks.com/radar/tools/confit) now that you know the topic.

## Related blips

- **[[Component testing]]**: ConfIT runs the same test definitions as component tests, with external dependencies mocked.
