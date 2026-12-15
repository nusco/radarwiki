- **Blip:** [GitLab CI/CD](https://www.thoughtworks.com/radar/platforms/gitlab-ci-cd)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** March 2022 and April 2025
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what a CI/CD pipeline is, for example from [[Build pipelines]], and that you can use Git. The exercise needs a GitLab account.

---

## Current state (late 2026)

GitLab CI/CD is the pipeline system built into GitLab, the DevOps platform that competes with GitHub. Pipelines are defined in a `.gitlab-ci.yml` file in the repository and run on "runners", which can be GitLab's hosted machines or your own servers, a popular choice for on-premise setups. Since the 2022 blip, it has grown into a full delivery platform: reusable CI/CD components in a shared catalog (generally available since 2024), built-in security scanning such as SAST and DAST, and compliance features that the Radar highlighted in 2025. For teams already on GitLab, it's the obvious choice. For teams on GitHub, the equivalent is GitHub Actions.

## Level 1 — What it is (~15 min)

Know the main parts of GitLab CI/CD.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/gitlab-ci-cd) (~2 min) — read both versions: self-hosted runners and services in 2022, security and compliance in 2025.
- [ ] **~10 min** · Read: [Get started with GitLab CI/CD](https://docs.gitlab.com/ci/) (GitLab docs, ~4 min) — the vocabulary: pipelines, stages, jobs, runners, variables and components.

## Level 2 — Build a pipeline (~55 min)

Build a pipeline with several stages, and add security scanning.

- [ ] **~55 min** · **Do:** Follow [Tutorial: Create and run your first GitLab CI/CD pipeline](https://docs.gitlab.com/ci/quick_start/) (GitLab docs) on a GitLab.com project. Then adapt the pipeline to a small project of yours: build and test stages, a job that runs only on the default branch, and a cache for dependencies. Finally, add [SAST](https://docs.gitlab.com/user/application_security/sast/) (GitLab docs) to the pipeline, and look at what it reports. Done when your pipeline runs green, and you can explain each job and when it runs.

## Wrap-up

This plan covers it for a generalist. To share pipeline configuration across many projects, read about [CI/CD components](https://docs.gitlab.com/ci/components/) (GitLab docs).

## Review the blip

- [ ] **~5 min** · Re-read [GitLab CI/CD](https://www.thoughtworks.com/radar/platforms/gitlab-ci-cd) now that you know the topic.

## Related blips

- **[[GitHub Actions]]**: the equivalent CI/CD system for repositories hosted on GitHub.
- **[[Testcontainers]]**: GitLab CI/CD services can run Testcontainers for integration and end-to-end tests, as the 2022 blip notes.
