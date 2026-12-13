- **Blip:** [Declarative Automation Bundles](https://www.thoughtworks.com/radar/languages-and-frameworks/declarative-automation-bundles)
- **Time:** ~1 hour
- **Radar edition:** April 2024, October 2024 and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you work with Databricks, and that you know what infrastructure as code is.

---

## Current state (late 2026)

Data teams on Databricks long built jobs, pipelines and dashboards by clicking in the workspace, which made them hard to version, review and deploy consistently. Databricks Asset Bundles (DABs), generally available since April 2024, fixed that: a bundle describes a project's resources and code in YAML, and the Databricks CLI deploys it to each environment, like Terraform for Databricks. The Radar followed it from Assess (2024) to Adopt (April 2026), as it grew to cover most platform resources and gained a `bundle plan` command to preview changes. It has since been renamed **Declarative Automation Bundles**, so older material uses the old name. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what a bundle describes, and why it matters for data teams.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/declarative-automation-bundles) (~4 min for all versions) — read the April 2026 version, then the older ones for the warning against productionizing notebooks.
- [ ] **~15 min** · Read: [What are Declarative Automation Bundles?](https://docs.databricks.com/aws/en/dev-tools/bundles/) (Databricks docs, ~5 min) — what a bundle contains, when to use one, and how it fits into CI/CD.

## Level 2 — Build one (~40 min)

Turn a Databricks job into a bundle, and deploy it.

- [ ] **~40 min** · **Do:** Follow [Develop a job with Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/tutorials) (Databricks docs) in a workspace you have access to. Deploy the bundle to a development target, run `databricks bundle plan` after changing something to preview the difference, and then deploy again. If your team has jobs that were built by hand, pick one and write down what it would take to move it into a bundle.

## Wrap-up

This plan covers it. Bundles support custom templates, which is how teams build [[Tailored service templates]] for data projects.

## Review the blip

- [ ] **~5 min** · Re-read [Declarative Automation Bundles](https://www.thoughtworks.com/radar/languages-and-frameworks/declarative-automation-bundles) now that you know the topic.

## Related blips

- **[[Productionizing notebooks]]**: the anti-pattern the blip warns about, even though bundles can deploy notebooks.
- **[[Tailored service templates]]**: bundles' custom templates make it easy to give data teams their own project templates.
