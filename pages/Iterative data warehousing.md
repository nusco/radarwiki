- **Blip:** [Iterative data warehousing](https://www.thoughtworks.com/radar/techniques/iterative-data-warehousing)
- **Time:** ~30 minutes
- **Radar edition:** January 2010 to July 2011 (four editions)
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-02
- **Status:** #undone

Iterative delivery is now the norm for data work too, so this is a short, mostly historical plan.

---

## Current state (late 2026)

In 2010, data warehouses were usually built as big projects: model the whole enterprise's data first, write the ETL jobs, and deliver reports at the end. The blip proposed to build them like any agile software, one report and one slice of the model at a time. That's how most data teams work today, helped by tools that brought software practices to analytics: cloud warehouses like Snowflake and BigQuery, which made schemas cheap to change, and dbt, which put transformations under version control, tests and CI. At a larger scale, data mesh moved the ownership of analytical data to the teams that produce it.

## Level 1 — Agile data warehousing (~30 min)

Deliver a data warehouse in small slices, driven by the reports users need.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/iterative-data-warehousing) (~2 min) — read the July 2011 and August 2010 versions.
- [ ] **~25 min** · Read: [Agile Data Warehousing and Business Intelligence in Action](https://www.thoughtworks.com/insights/blog/agile-data-warehousing-and-business-intelligence-action) (Mauricio Murillo, Thoughtworks, May 2016, ~8 min) — what the blip looks like in practice: an iteration zero, version control for everything, and a dimensional model that grows one user story at a time, with each change as a migration.

## Wrap-up

This plan covers it. The same ideas applied to operational databases are in [[Evolutionary database]]. If you work with data, the modern successors, such as [[Data mesh]], are worth a plan of their own.

**Left out from the blip:** the near-real-time reporting that the August 2010 version mentions. Streaming analytics is a separate topic today.

## Review the blip

- [ ] **~5 min** · Re-read [Iterative data warehousing](https://www.thoughtworks.com/radar/techniques/iterative-data-warehousing) now that you know the topic.

## Related blips

- **[[Evolutionary database]]**: the two blips once shared the same text, about agile techniques for transactional and analytical data.
- **[[Data mesh]]**: a later approach to analytical data that also breaks up the big, central data project.
