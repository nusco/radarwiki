- **Blip:** [Thoughtful caching](https://www.thoughtworks.com/radar/techniques/thoughtful-caching)
- **Time:** ~1 hour
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

The blip's point hasn't aged: how long a piece of data can stay cached is a business question, so ask it with the other requirements, instead of adding one cache lifetime for everything at the end. A price can be a few minutes old, an account balance can't. The tools changed around it. HTTP caching is now spelled out in a clean standard (RFC 9111, 2022), CDNs and in-memory stores like Redis put caches everywhere, and new kinds of caches keep appearing, such as caches for the answers and prompts of language models. Each new cache brings back the same old question: how stale is too stale?

## Level 1 — Why caching is hard (~10 min)

Caching is easy to add, and hard to get right.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/thoughtful-caching) (~1 min) — the March 2012 version. Note the "time value" of information.
- [ ] **~5 min** · Read: [Two Hard Things](https://martinfowler.com/bliki/TwoHardThings.html) (Martin Fowler, Jul 2009, ~1 min) — the famous quote about cache invalidation, and its variants.

## Level 2 — Freshness by design (~50 min)

Learn how a cache decides what's fresh, then decide it for real data.

- [ ] **~30 min** · Read: [Caching Tutorial for Web Authors and Webmasters](https://www.mnot.net/cache_docs/) (Mark Nottingham, ~10 min for the sections) — a classic from one of the authors of the HTTP caching standard. Read "How Web Caches Work" and the sections on `Expires`, `Cache-Control` and validators. Some of the examples are dated, but the model of freshness and validation is the one HTTP still uses.
- [ ] **~20 min** · **Do:** Take an application you know, and list five kinds of data it shows, such as a product description, a price, a stock level, or a user's permissions. For each one, write how old it can be before a user or the business is hurt, and who should decide that. Done when you have a table of five rows, with a maximum age and an owner for each.

## Wrap-up

This plan covers it. Putting a cache between your application and the services it calls is covered in [[Caching reverse proxies]].

## Review the blip

- [ ] **~5 min** · Re-read [Thoughtful caching](https://www.thoughtworks.com/radar/techniques/thoughtful-caching) now that you know the topic.

## Related blips

- **[[Caching reverse proxies]]**: a blip from the same edition, which makes caches a first-class part of the design.
- **[[Squid]]**: the caching proxy that the Radar recommended a year earlier.
