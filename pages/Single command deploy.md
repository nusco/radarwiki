- **Blip:** [Single command deploy](https://www.thoughtworks.com/radar/techniques/single-command-deploy)
- **Time:** ~30 minutes
- **Radar edition:** March 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This is a quick plan, because the practice is now part of continuous delivery. It builds on [[Continuous Delivery (CD)]].

---

## Current state (late 2026)

The blip sets a simple goal: deploying the software should take a single command. Reaching it forces a team to automate everything upstream: builds, tests, environments, and the deployment itself. Joel Spolsky had asked the same of builds in 2000, in his famous "Joel Test". Today, deployment usually takes zero commands: a merge to the main branch triggers the pipeline, or a tool like Argo CD notices a change in a Git repository and applies it. The goal is still a useful test of a team's automation, though. If a deployment needs a wiki page of manual steps, the rest of continuous delivery isn't there yet.

## Level 1 — One step (~30 min)

Why a single command is a powerful goal.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/single-command-deploy) (~1 min) — note the side effect it describes: the goal pushes automation "upstream".
- [ ] **~15 min** · Read: [The Joel Test: 12 Steps to Better Code](https://www.joelonsoftware.com/2000/08/09/the-joel-test-12-steps-to-better-code/) (Joel Spolsky, Aug 2000, ~12 min) — read the introduction and steps 2 and 3, about making a build in one step and building daily. Skim the rest, a classic checklist that shows what was considered good practice before continuous delivery.
- [ ] **~10 min** · **Do:** Write down every step that a deployment of an application you know takes, from a merged change to running in production. Done when you've counted the manual steps, and picked the one to automate first.

## Wrap-up

This plan covers it. The pipeline that turns the single command into an automatic process is in [[Build pipelines]].

## Review the blip

- [ ] **~5 min** · Re-read [Single command deploy](https://www.thoughtworks.com/radar/techniques/single-command-deploy) now that you know the topic.

## Related blips

- **[[Continuous Delivery (CD)]]**: the blip calls single command deploy a key step in continuous delivery.
- **[[Automate database deployment]]**: database changes are often the last manual step in a deployment.
- **[[Build pipelines]]**: the pipeline that automates the steps behind a single command.
