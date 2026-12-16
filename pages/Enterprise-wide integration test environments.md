- **Blip:** [Enterprise-wide integration test environments](https://www.thoughtworks.com/radar/techniques/enterprise-wide-integration-test-environments)
- **Time:** ~45 minutes
- **Radar edition:** March 2017, November 2017 and October 2024
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've worked in an organization with shared test or staging environments.

---

## Current state (late 2026)

Many organizations keep one big shared environment, often called SIT or staging, where every team's systems are deployed together for integration testing before release. It made sense when everything was released together every quarter. With continuous delivery, it becomes a bottleneck: teams queue for it, it's fragile and expensive, and its data and configuration never quite match production, so it gives a false sense of safety. The Radar has warned against it since 2017, and repeated the warning in 2024 because the practice persists. The alternatives are ephemeral environments created per change, tests owned by each team with stubs for the systems it depends on, contract tests between services, and careful testing in production. Cloud infrastructure and containers have made ephemeral environments cheap, which leaves fewer excuses.

## Level 1 — The problem (~10 min)

Know why shared integration environments slow everyone down.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/enterprise-wide-integration-test-environments) (~3 min for all versions) — read the 2017 version for the problem, and the 2024 one for the cost argument and the alternatives.

## Level 2 — The alternative (~30 min)

Know what replaces the shared environment, and plan a first step.

- [ ] **~10 min** · Read: [Contract Test](https://martinfowler.com/bliki/ContractTest.html) (Martin Fowler, Jan 2011, ~3 min) — how a team can test its integration with another service without deploying both together.
- [ ] **~20 min** · **Do:** For a system you work on that depends on a shared test environment, list what you actually test there, and for each item, which alternative could cover it: a test with stubs owned by your team, a contract test, an ephemeral environment, or a safe check in production. Done when you can name the first thing you could stop testing in the shared environment, and what would replace it.

## Wrap-up

This plan covers it. The techniques the blip recommends instead have their own plans: [[Consumer-driven contract testing]], [[Decoupling deployment from release]], [[Focus on mean time to recovery]] and [[QA in production]].

## Review the blip

- [ ] **~5 min** · Re-read [Enterprise-wide integration test environments](https://www.thoughtworks.com/radar/techniques/enterprise-wide-integration-test-environments) now that you know the topic.

## Related blips

- **[[Consumer-driven contract testing]]**: tests integration between services without a shared environment.
- **[[Decoupling deployment from release]]**: lets you deploy to production without exposing changes, reducing the need for staging.
- **[[Focus on mean time to recovery]]**: recovering quickly from failures, instead of trying to catch everything before release.
- **[[QA in production]]**: testing in production, as one of the alternatives to a shared test environment.
