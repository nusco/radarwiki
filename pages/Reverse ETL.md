- **Blip:** [Reverse ETL](https://www.thoughtworks.com/radar/techniques/reverse-etl)
- **Time:** ~45 minutes
- **Radar edition:** April 2025
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what ETL and a data warehouse are.

---

## Current state (late 2026)

Reverse ETL copies data from a central warehouse back into operational tools, such as a CRM, a marketing platform or a support system. It became a product category around 2021, as part of the "modern data stack", with vendors like Hightouch and Census. The idea has real uses, but the Radar put it on Hold (currently Caution) in April 2025 because vendors use it to pull more and more business logic into their central platform. Since then, the category has been folding into bigger platforms: in May 2025, Fivetran, a major ETL vendor, agreed to acquire Census to add reverse ETL ("data activation") to its pipelines. The blip hasn't come back since April 2025.

## Level 1 — What it is (~25 min)

Know what reverse ETL does, and why vendors promote it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/reverse-etl) (~1 min) — the cases where reverse ETL makes sense, and the trend the Radar worries about.
- [ ] **~20 min** · Read: [Understanding Reverse ETL](https://medium.com/event-driven-utopia/understanding-reverse-etl-78939e309207) (Dunith Danushka, Tributary Data, Mar 2022, 6 min) — the case for reverse ETL, as its supporters make it: operational teams get warehouse data in the tools they already use.

## Level 2 — Weigh it (~20 min)

Tell a reasonable use of reverse ETL from one that centralizes business logic.

- [ ] **~20 min** · **Do:** Think of a data flow from an analytics system back to an operational one, in an organization you know, or invent one (for example, a churn score computed in the warehouse and pushed to the CRM). Write down where the business logic lives, who owns it, and what happens to the operational system if the warehouse is late or wrong. Done when you can say whether it's one of the blip's sensible cases (aggregating data from many sources, or a temporary step during a migration) or the trend it warns about, and what you'd do instead.

## Wrap-up

This plan covers it. The alternative that the blip recommends is [[Data mesh]], where the domains own their data.

## Review the blip

- [ ] **~5 min** · Re-read [Reverse ETL](https://www.thoughtworks.com/radar/techniques/reverse-etl) now that you know the topic.

## Related blips

- **[[Data mesh]]**: addresses many shortcomings of centralized data architectures, including the ones reverse ETL makes worse.
- **[[Transitional architecture]]**: one of the cases where moving data back to transaction systems makes sense, during a migration.
