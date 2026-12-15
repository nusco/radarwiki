- **Blip:** [turbopuffer](https://www.thoughtworks.com/radar/platforms/turbopuffer)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what vector search is, and why [[Retrieval-augmented generation (RAG)]] needs it.

---

## Current state (late 2026)

turbopuffer is a commercial search engine for vector and full-text search, built by Simon Eskildsen, a former infrastructure engineer at Shopify, after he saw how much vector search cost a startup he was helping. Its design bet is to keep all data in object storage, like S3, and cache what's used on local SSDs and in memory: storage costs a fraction of a classic vector database, at the price of slower queries on cold data. It became the search engine behind AI products with huge numbers of small indexes, such as Cursor's index of every user's codebase, with Notion, Anthropic and others among its customers. When the blip came out, it was invitation-only. It's now open to anyone, with paid plans only, and it has grown fast while raising little money. Amazon's [[Amazon S3 Vectors]] applies a similar idea inside S3 itself.

## Level 1 — What it is (~25 min)

Know turbopuffer's design, and what it gives up for low cost.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/turbopuffer) (~2 min) — object storage as a write-ahead log, stateless query nodes, caching, and the latency trade-off.
- [ ] **~20 min** · Read: [Tradeoffs](https://turbopuffer.com/docs/tradeoffs) (turbopuffer docs, ~3 min) and [Architecture](https://turbopuffer.com/docs/architecture) (turbopuffer docs, ~6 min) — unusually candid docs about what turbopuffer is bad at, and how a write and a query travel through the system.

## Level 2 — The thinking behind it (~30 min)

Know why its founder designed it this way.

- [ ] **~30 min** · Read: [Pushing software engineering limits with "napkin math"](https://newsletter.pragmaticengineer.com/p/pushing-software-engineering-limits) (Gergely Orosz, The Pragmatic Engineer, Jul 2026, ~10 min for these sections) — an interview with Simon Eskildsen. Read the parts on how turbopuffer started and on using "napkin math", back-of-the-envelope estimates of cost and speed, to design a database from first principles.

## Wrap-up

This plan covers it for a generalist. Trying turbopuffer needs a paid plan: its [Quickstart](https://turbopuffer.com/docs/quickstart) (turbopuffer docs) shows the API, if you want to evaluate it for a project.

## Review the blip

- [ ] **~5 min** · Re-read [turbopuffer](https://www.thoughtworks.com/radar/platforms/turbopuffer) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: one of the AI applications turbopuffer's large-scale retrieval is ideal for.
- **[[Cursor]]**: one of the high-scale production systems that turbopuffer powers.
