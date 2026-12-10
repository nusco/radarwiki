- **Blip:** [Agile analytics](https://www.thoughtworks.com/radar/techniques/agile-analytics)
- **Time:** ~25 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This is a quick plan: other plans already cover its main ideas, and it ties them together. It builds on [[Iterative data warehousing]].

---

## Current state (late 2026)

The blip applies agile methods to data warehousing and business intelligence, and adds a technical twist: move data in near real time, through lightweight services, instead of nightly batches, and feed what you learn about customers back into the applications. Ken Collier's book *Agile Analytics* (2011) described the method side. Both halves became normal. Data teams now work in short iterations, with version control and automated tests for their pipelines, a practice sometimes called DataOps, and tools such as dbt brought software engineering habits to SQL. Streaming platforms made near-real-time data ordinary, and recommendations or personalization that feed analytics back into the product are everywhere.

## Level 1 — Analytics as an agile product (~25 min)

Put the pieces together for a system you know.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/agile-analytics) (~1 min) — the October 2012 version. Note the three ideas it combines: agile methods, near-real-time data, and feedback into the applications.
- [ ] **~20 min** · **Do:** Pick a product you know, and one question about its users that the business would like answered, such as "which features do new users try first?". Sketch the smallest end-to-end slice that would answer it: where the data comes from, how fresh it needs to be, who looks at the answer, and how the product could react to it. Done when the slice fits in one or two weeks of work.

## Wrap-up

This plan covers it. The incremental approach to data warehouses is in [[Iterative data warehousing]], starting from the business decision is in [[Decision driven BI]], and fresher data is in [[Real-time business intelligence]].

## Review the blip

- [ ] **~5 min** · Re-read [Agile analytics](https://www.thoughtworks.com/radar/techniques/agile-analytics) now that you know the topic.

## Related blips

- **[[Iterative data warehousing]]**: the earlier blip on building data warehouses in small, useful steps.
- **[[Decision driven BI]]**: another technique for driving BI work from the business's needs.
- **[[Real-time business intelligence]]**: the move from nightly batches to fresh data that the blip describes.
