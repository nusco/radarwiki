- **Blip:** [Continuous deployment](https://www.thoughtworks.com/radar/techniques/continuous-deployment)
- **Time:** ~1.5 hours
- **Radar edition:** January 2010 to October 2024 (six editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan builds on [[Build pipelines]]: it assumes you know what a deployment pipeline is.

---

## Current state (late 2026)

The blip is one of the oldest on the Radar. It sat in Assess and Trial from 2010 to 2011, while Thoughtworks promoted continuous delivery instead, and it came back in October 2024, straight into Adopt. What changed is that the practices it depends on (automated tests, trunk-based development, feature toggles, monitoring) are now common, and Valentina Servile's book *Continuous Deployment* (O'Reilly, 2024) maps the way there. Many teams still deploy on demand rather than on every change. With coding agents producing more changes than ever, which of the two should be the default is still debated.

## Level 1 — What it is (~20 min)

Every change that passes the pipeline goes to production, with no manual gate.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/continuous-deployment) (~3 min) — read the October 2024 and July 2011 versions. Notice how both draw the line between continuous delivery and continuous deployment.
- [ ] **~15 min** · Read: [Continuous Deployment at IMVU: Doing the impossible fifty times a day](https://timothyfitz.com/2009/02/10/continuous-deployment-at-imvu-doing-the-impossible-fifty-times-a-day/) (Timothy Fitz, Feb 2009, ~4 min) — the post that made the idea famous, a year before the first blip. Note the safety nets: a large test suite, and automatic rollback when production metrics go bad.

## Level 2 — Delivery or deployment? (~1 hour 10 min)

Decide when deploying every change is right for a team.

- [ ] **~10 min** · Read: [Continuous Delivery](https://martinfowler.com/bliki/ContinuousDelivery.html) (Martin Fowler, May 2013, ~3 min) — the short definition of continuous delivery, and how continuous deployment differs from it.
- [ ] **~1 hour** · Listen: [Continuous delivery vs. continuous deployment: What should be the default?](https://www.thoughtworks.com/insights/podcasts/technology-podcasts/continuous-delivery-vs-continuous-deployment-what-default) (Thoughtworks Technology Podcast, May 2024, 42 min) — Valentina Servile argues for continuous deployment, and Ken Mugrage for continuous delivery. Take notes on what each says a team needs before it can drop the manual gate. The page has a transcript if you prefer to read.

## If you have extra time

- [ ] **~2 hours** · Read: [Continuous Deployment](https://www.oreilly.com/library/view/continuous-deployment/9781098146719/) (Valentina Servile, O'Reilly, 2024) — the book the blip cites, with a roadmap for getting there. Read the first part, on why and when to adopt continuous deployment. It's paid, or included in an O'Reilly subscription.

## Wrap-up

This plan covers the idea and the debate. Deploying without a manual gate depends on a few techniques, such as feature toggles and keeping deployment separate from release (see [[Decoupling deployment from release]]): study them if your team wants to try it.

## Review the blip

- [ ] **~5 min** · Re-read [Continuous deployment](https://www.thoughtworks.com/radar/techniques/continuous-deployment) now that you know the topic.

## Related blips

- **[[Build pipelines]]**: continuous deployment extends the build pipeline into production.
- **[[Continuous Delivery (CD)]]**: the practice the blip contrasts with continuous deployment: always ready to deploy, but deployed on demand.
- **[[Decoupling deployment from release]]**: feature toggles and similar techniques let you deploy every change without releasing it to users.
- **[[Railway]]**: a deployment platform that integrates well with continuous deployment.
