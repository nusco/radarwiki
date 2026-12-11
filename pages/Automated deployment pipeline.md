- **Blip:** [Automated deployment pipeline](https://www.thoughtworks.com/radar/techniques/automated-deployment-pipeline)
- **Time:** ~30 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan. It builds on [[Build pipelines]], which covers what a deployment pipeline is, and on [[Continuous Delivery (CD)]].

---

## Current state (late 2026)

By 2012, the deployment pipeline from Jez Humble and Dave Farley's *Continuous Delivery* was spreading, and this blip adds one point to the earlier [[Build pipelines]] blip: use a CI server that understands pipelines, instead of chaining separate jobs together in one that doesn't. Thoughtworks' own Go (later GoCD, open-sourced in 2014) was built around pipelines, and so were a few competitors. That battle was won so thoroughly that it's hard to see today. GitHub Actions, GitLab CI and most other CI services model stages and dependencies natively, and teams describe them in configuration files stored with the code. What remains hard is the part the blip mentions last: tracing one build artifact across many pipelines and teams, all the way to production.

## Level 1 — Pipelines as a first-class feature (~30 min)

What a pipeline-aware CI server gives you over a chain of jobs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/automated-deployment-pipeline) (~1 min) — the May 2013 version. Note the warning about shoehorning a pipeline into a tool.
- [ ] **~10 min** · Read: [How do I do CD with Go?: Part 2: Pipelines and Value Streams](https://www.thoughtworks.com/insights/blog/how-do-i-do-cd-go-part-2-pipelines-and-value-streams) (Sriram Narayan, Thoughtworks, Nov 2012, ~2 min) — a post from the same weeks as the blip: why a realistic delivery process spans several pipelines owned by different teams.
- [ ] **~15 min** · Read: [Getting Started with GoCD, Part Three](https://www.gocd.org/getting-started/part-3/) (GoCD docs, ~5 min for the section) — read only the "Value Stream Map" section: how GoCD shows one commit's path across all pipelines to production, and how its terms map to the book's. Compare it with the CI service you use: can it show you the same thing?

## Wrap-up

This plan covers it. How teams define pipelines in code today is in [[Pipelines as code]].

## Review the blip

- [ ] **~5 min** · Re-read [Automated deployment pipeline](https://www.thoughtworks.com/radar/techniques/automated-deployment-pipeline) now that you know the topic.

## Related blips

- **[[Build pipelines]]**: the earlier blip that introduced the deployment pipeline.
- **[[Continuous Delivery (CD)]]**: the practice whose adoption, the blip says, drives teams to build these pipelines.
- **[[GoCD]]**: a CI server designed around pipelines, of the kind the blip recommends.
- **[[Pipelines as code]]**: how teams define their deployment pipelines today.
