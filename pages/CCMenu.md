- **Blip:** [CCMenu](https://www.thoughtworks.com/radar/tools/ccmenu)
- **Time:** ~30 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you practice continuous integration, and use a Mac. The exercise needs a project with a CI pipeline, for example on GitHub Actions.

---

## Current state (late 2026)

A team that practices continuous integration needs to know at once when the build on the main branch breaks, so that someone fixes it before more changes pile up. Teams used to put build dashboards on big screens in the team room; with remote work, the signal has to reach each developer's machine. CCMenu is a small, free Mac app that shows the status of builds in the menu bar. It was written by Thoughtworker Erik Doernenburg in the 2000s as part of the CruiseControl project, which built the first CI server. It reads the cctray format, which most CI servers support, and a rewrite, CCMenu 2, added GitHub Actions. It's still maintained, with regular releases.

## Level 1 — What it is (~10 min)

Know why build status should be visible at a glance.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/ccmenu) (~1 min) — from team-room dashboards to developer workstations, and the cctray format.
- [ ] **~5 min** · Skim: [CCMenu](https://ccmenu.org/) (CCMenu site) — what it shows, and the servers it works with.

## Level 2 — Use it (~15 min)

Watch your team's builds from the menu bar.

- [ ] **~15 min** · **Do:** Install CCMenu, and add the main pipeline of a project you work on, on GitHub Actions or another CI server that supports cctray. Leave it running for a day. Done when you've noticed a build status change from the menu bar without checking the CI server, and you can say whether your team would fix broken builds faster if everyone had it.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [CCMenu](https://www.thoughtworks.com/radar/tools/ccmenu) now that you know the topic.

## Related blips

- **[[GitHub Actions]]**: a CI/CD platform that CCMenu's rewrite added support for.
