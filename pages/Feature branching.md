- **Blip:** [Feature branching](https://www.thoughtworks.com/radar/techniques/feature-branching)
- **Time:** ~1.5 hours
- **Radar edition:** July 2011 to October 2012 (three editions)
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you use Git branches and pull requests in your daily work.

---

## Current state (late 2026)

The Radar put feature branching on Hold (currently Caution) because a branch that lives for weeks defers integration, and the late merge brings pain and risk. The industry mostly went the other way: GitHub's pull requests made a branch per feature the default way to work, and Gitflow (2010) added long-lived branches on top. Over time the two camps met halfway. Most teams now use short-lived branches that merge within a day or two, which keeps integration frequent while allowing a review before each merge. DORA's research links trunk-based development, with branches that live a few hours at most, to better delivery performance. Coding agents brought the question back, as they work on many branches in parallel and produce large changes that are hard to merge and review.

## Level 1 — The problem (~10 min)

What the Radar objected to.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/feature-branching) (~1 min) — the October 2012 version. Note the two alternatives it recommends.
- [ ] **~5 min** · Read: [Feature Branch](https://www.martinfowler.com/bliki/FeatureBranch.html) (Martin Fowler, May 2020, ~1 min) — the short definition, which points to the long article below.

## Level 2 — Feature branches or continuous integration? (~45 min)

The trade-off, laid out without dogma.

- [ ] **~45 min** · Read: [Patterns for Managing Source Code Branches](https://martinfowler.com/articles/branching-patterns.html) (Martin Fowler, May 2020, ~14 min for the sections) — read only the sections "Feature Branching", "Integration Frequency", "Continuous Integration" and "Comparing Feature Branching and Continuous Integration". Note why the size of a merge grows faster than the time between merges, and where Fowler puts pull requests.

## Level 3 — Working without long branches (~30 min)

The techniques that make long branches unnecessary.

- [ ] **~10 min** · Read: [Trunk Based Development](https://trunkbaseddevelopment.com/) (Paul Hammant, ~3 min) — the introduction to the site that collects the practice. Look at the diagrams of short-lived branches.
- [ ] **~10 min** · Read: [Branch By Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html) (Martin Fowler, Jan 2014, ~2 min) — the blip's alternative for large changes: make them gradually on the mainline, behind an abstraction.
- [ ] **~10 min** · **Do:** Look at the last ten merged pull requests in a repository you work on, and note how many days each branch lived and how many lines it changed. Done when you know your team's typical branch life, and whether the longest branches were also the hardest to merge or review.

## Wrap-up

This plan covers it. Keeping unfinished features on the mainline, hidden from users, is the job of feature toggles, in [[Simplest possible feature toggle]]. Splitting a big change into small pull requests that depend on each other is in [[Stacked pull requests]].

## Review the blip

- [ ] **~5 min** · Re-read [Feature branching](https://www.thoughtworks.com/radar/techniques/feature-branching) now that you know the topic.

## Related blips

- **[[Long-lived branches with Gitflow]]**: a later blip that puts a popular branching workflow on Hold, for the same reasons.
- **[[Simplest possible feature toggle]]**: feature toggles let teams integrate unfinished features without branching.
- **[[Continuous Delivery (CD)]]**: long-lived branches keep the mainline from always being ready to release.
