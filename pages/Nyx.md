- **Blip:** [Nyx](https://www.thoughtworks.com/radar/tools/nyx)
- **Time:** ~55 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you use Git, and that you've released versioned software.

---

## Current state (late 2026)

Semantic release tools read a project's commit history, decide the next version number following Semantic Versioning (a breaking change bumps the major version, a feature the minor, a fix the patch), then tag the release and write the changelog. The best known is semantic-release, from the JavaScript world. Nyx, an open-source tool started in 2020, does the same for any language: it's a standalone binary, a Gradle plugin and a GitHub Action, and it understands several commit conventions, such as Conventional Commits. It's a small project, but it's still actively released, with version 3.2 out in November 2026. The blip hasn't come back since April 2025.

## Level 1 — What it is (~20 min)

Know the conventions that Nyx automates.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/nyx) (~2 min) — language-agnostic semantic releases, changelogs, and the caution about long-lived branches.
- [ ] **~15 min** · Read: [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) (~5 min for the summary and examples) — the commit message format that Nyx reads to pick the next version. Read the summary and the examples, and skim the full specification.

## Level 2 — Release with it (~35 min)

Let Nyx version and release a project from its commits.

- [ ] **~35 min** · **Do:** Following the [Quick Start](https://mooltiverse.github.io/nyx/docs/user/quick-start/) (Nyx docs), install Nyx and run it in a test repository with a few commits in the Conventional Commits format: a fix, a feature, and one with a breaking change. Run it in dry-run mode after each commit to see which version it would pick, then let it create the tag and the changelog. Done when Nyx has produced a release whose version and changelog you can explain from the commits.

## Wrap-up

This plan covers it. The workflow that the blip recommends Nyx for is trunk-based development, while it cautions against [[Long-lived branches with Gitflow]].

## Review the blip

- [ ] **~5 min** · Re-read [Nyx](https://www.thoughtworks.com/radar/tools/nyx) now that you know the topic.

## Related blips

- **[[Long-lived branches with Gitflow]]**: a branching style whose problems even powerful tools like Nyx can't fix.
- **[[GitOps]]**: another pattern that the blip warns can rely on long-lived branches.
