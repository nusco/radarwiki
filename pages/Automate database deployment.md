- **Blip:** [Automate database deployment](https://www.thoughtworks.com/radar/techniques/automate-database-deployment)
- **Time:** ~1 hour
- **Radar edition:** January 2011 to March 2012 (three editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

This plan builds on [[Evolutionary database]], which covers migrations and how to write them. Here, the focus is on deploying them safely, together with the application.

---

## Current state (late 2026)

In 2011, many teams automated the deployment of their code, but still waited for a DBA to apply database changes by hand. The blip argued that the database had to follow the application through the same pipeline. That's now the norm: pipelines run the migrations of tools like Flyway and Liquibase, or of the application's own framework, on every deployment. The hard part moved elsewhere. When an application deploys many times a day with no downtime, old and new versions run side by side against the same database, so every change must work with both. Teams handle this with the "expand and contract" pattern, with online schema change tools like GitHub's gh-ost for big tables, and with databases that can branch like code, such as Neon and PlanetScale.

## Level 1 — The database in the pipeline (~20 min)

Why database changes must deploy with the code, and the pattern that makes it safe.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/automate-database-deployment) (~2 min) — read the January 2011 and March 2012 versions. Note how the blip ties the practice to continuous delivery.
- [ ] **~15 min** · Read: [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) (Danilo Sato, martinfowler.com, May 2014, ~5 min) — the "expand and contract" pattern for breaking changes: expand to support both old and new, migrate the clients, then contract. It applies to schemas as much as to code.

## Level 2 — Changing data without downtime (~40 min)

How a company that can never go down changes its data model.

- [ ] **~25 min** · Read: [Online migrations at scale](https://stripe.com/blog/online-migrations) (Stripe, Feb 2017, ~7 min) — Stripe moves millions of subscriptions to a new table while the system runs, in four phases: dual writes, switching reads, switching writes, and removing old data.
- [ ] **~15 min** · **Do:** Look at how database changes reach production in a project of yours. Note who or what runs the migrations, when, and what happens if one fails halfway. Done when you've written down the riskiest step, and how expand and contract would make it safer.

## Wrap-up

This plan covers it. The pipeline that runs these migrations is in [[Build pipelines]], and deploying without a manual gate is in [[Continuous deployment]].

## Review the blip

- [ ] **~5 min** · Re-read [Automate database deployment](https://www.thoughtworks.com/radar/techniques/automate-database-deployment) now that you know the topic.

## Related blips

- **[[Evolutionary database]]**: the March 2012 version says the two techniques together give teams a path to continuous delivery.
- **[[Continuous deployment]]**: the January 2011 version of this blip starts from teams moving to continuous delivery, where every change can reach production.
- **[[Flyway]]**: a migration tool that runs database changes as part of a deployment.
