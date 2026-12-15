- **Blip:** [Renovate](https://www.thoughtworks.com/radar/tools/renovate)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2024 and April 2025
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've seen automated dependency update pull requests, for example from Dependabot.

---

## Current state (late 2026)

Renovate is an open-source bot that opens pull requests to update a project's dependencies. It started at the end of 2016 and was acquired in 2019 by WhiteSource (now Mend), which runs a free hosted app and sells enterprise features, while the code stays open source. Compared with GitHub's built-in Dependabot, it works on more platforms (GitLab, Bitbucket, Azure DevOps and others), understands more kinds of dependencies, such as Docker images, Terraform modules and CI tool versions, and is far more configurable: grouping, schedules, automerge rules and shared presets. That flexibility made it the Radar's tool of choice in April 2025. It's actively developed, with frequent major versions.

## Level 1 — What it is (~20 min)

Know what Renovate adds over Dependabot.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/renovate) (~2 min) — read both versions: covering all dependencies, not just code, and the advice on automerging.
- [ ] **~15 min** · Read: [Bot comparison](https://docs.renovatebot.com/bot-comparison/) (Renovate docs, ~5 min) — a fair feature-by-feature comparison with Dependabot, written by the Renovate maintainers.

## Level 2 — Set it up (~55 min)

Run Renovate on a real repository, and tune it so that its pull requests don't become noise.

- [ ] **~10 min** · Skim: [Installing & Onboarding](https://docs.renovatebot.com/getting-started/installing-onboarding/) (Renovate docs) — how the onboarding pull request works, and the options for hosted and self-hosted Renovate.
- [ ] **~45 min** · **Do:** Install Renovate on a repository of yours, and merge the onboarding pull request. Look at the Dependency Dashboard it creates: which dependencies did it find, beyond your package manager's? Then, using [Automerge configuration](https://docs.renovatebot.com/key-concepts/automerge/) (Renovate docs), configure it to group related updates, automerge patch updates when the tests pass, and run on a schedule. Done when Renovate has opened its first grouped pull request, and you can explain each line of your configuration.

## Wrap-up

This plan covers it. Merging dependency updates without human review has its own blip, [[Automatic merging of dependency update PRs]].

## Review the blip

- [ ] **~5 min** · Re-read [Renovate](https://www.thoughtworks.com/radar/tools/renovate) now that you know the topic.

## Related blips

- **[[Dependabot]]**: the safe default for GitHub repositories, which Renovate goes beyond in coverage and configuration.
- **[[Automatic merging of dependency update PRs]]**: reduces the developer fatigue of a constant stream of update pull requests.
