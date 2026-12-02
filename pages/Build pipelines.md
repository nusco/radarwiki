- **Blip:** [Build pipelines](https://www.thoughtworks.com/radar/techniques/build-pipelines)
- **Time:** ~1 hour
- **Radar edition:** January 2010 to January 2011 (four editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you've used a CI server such as GitHub Actions or Jenkins. Build pipelines are now standard practice, so the plan is short, and it focuses on the idea behind them rather than on any tool.

---

## Current state (late 2026)

In 2010, most CI servers ran one build per commit, and getting that build to production was a separate, often manual, effort. Build pipelines split the work into stages, each giving more confidence than the last, all the way to production. Jez Humble and Dave Farley named the idea the "deployment pipeline" in their 2010 book *Continuous Delivery*, and that's the name that stuck. Thoughtworks' own pipeline tool, Go, became the open-source GoCD, but today most teams describe their pipelines as code in tools like GitHub Actions or GitLab CI. The tools changed, while the idea stayed the same.

## Level 1 — What it is (~15 min)

A pipeline splits the build into stages, so you get fast feedback first and thorough feedback later.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/build-pipelines) (~1 min) — only the January 2011 version has text. Note how it already points to the next step: extending the pipeline into production.
- [ ] **~10 min** · Read: [Deployment Pipeline](https://martinfowler.com/bliki/DeploymentPipeline.html) (Martin Fowler, May 2013, ~2 min) — the definition: stages that trade speed for confidence, from the commit build to production.

## Level 2 — How it works (~45 min)

See where the pattern came from, then look at a real pipeline with its eyes.

- [ ] **~15 min** · Read: [Patterns](https://continuousdelivery.com/implementing/patterns/) (Jez Humble, continuousdelivery.com, ~6 min) — the origin story of the deployment pipeline at Thoughtworks around 2005, and what each stage is for. Read the "Deployment Pipeline" section.
- [ ] **~30 min** · **Do:** Open the CI configuration of a project you work on, and draw its stages as a pipeline, from commit to production. For each stage, write how long it takes and what it tells you. Done when you've marked where the slowest feedback comes from, and where a person still has to do something by hand.

## Wrap-up

This plan covers it. The pipeline is the core tool of [[Continuous Delivery (CD)]], which has its own blip, and drawing the whole route from laptop to production, people included, is covered in [[Path-to-production mapping]]. The blip's last point, deploying every good build, is [[Continuous deployment]].

**Left out from the blip:** distributed builds. Spreading a build across machines is now a built-in feature of CI services, not a technique to learn.

## Review the blip

- [ ] **~5 min** · Re-read [Build pipelines](https://www.thoughtworks.com/radar/techniques/build-pipelines) now that you know the topic.

## Related blips

- **[[Continuous deployment]]**: the blip calls it a natural expansion of build pipelines, where the pipeline goes all the way to production.
- **[[Continuous Delivery (CD)]]**: the practice that turned the build pipeline into its central tool.
- **[[Pipelines as code]]**: how teams describe their build pipelines today.
