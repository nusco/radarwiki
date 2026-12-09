- **Blip:** [ATOM](https://www.thoughtworks.com/radar/platforms/atom)
- **Time:** ~3.5 hours
- **Radar edition:** August 2010 to October 2012 (five editions)
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

Feeds survive, but mostly out of sight. Most of this plan's time goes to one talk on Atom as a way to integrate systems, the use that put it on the Radar. It builds on [[Web as platform]], which the blip calls Atom a foundation of.

---

## Current state (late 2026)

Atom (2005) is an XML format for feeds: a list of entries, each with an ID, a date and some content, that a program can poll over HTTP. It was created as a cleaner alternative to RSS, after years of fighting among RSS's authors. The Atom Publishing Protocol (AtomPub, 2007) added a way to create and edit entries over HTTP. In 2010, Thoughtworks used Atom feeds beyond blogs, to publish events from one system to others, an idea described in the book *REST in Practice* (2010). Feed readers declined after social media took over and Google closed Google Reader in 2013, and AtomPub was all but forgotten. Feeds live on, though: RSS still carries every podcast, and many blogs, package registries and status pages still publish Atom. For events between systems, teams now mostly use message brokers and webhooks, but the idea of a feed of immutable entries that consumers read at their own pace is at the heart of Kafka.

## Level 1 — Syndication, and beyond (~30 min)

Where Atom came from, and what happened to feeds.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/atom) (~1 min) — the October 2012 version. Note the trade-off it ends with: scalability against latency.
- [ ] **~25 min** · Read: [The Rise and Demise of RSS](https://twobithistory.org/2018/12/18/rss.html) (Sinclair Target, Two-Bit History, Dec 2018, ~8 min for two sections) — read "The Great Fork", where Atom is born from the RSS wars, and "Decline". Skim the first half if you want the whole story.

## Level 2 — Feeds between systems (~3 hours)

How Thoughtworks used Atom to connect enterprise systems over plain HTTP.

- [ ] **~3 hours** · Watch: [RESTful Enterprise Development](https://www.infoq.com/presentations/robinson-restful-enterprise/) (Ian Robinson, QCon San Francisco 2008, 59 min) — a Thoughtworker, co-author of *REST in Practice*, shows how to integrate enterprise systems with plain web techniques, including Atom feeds for event notification and AtomPub. Note how consumers read events at their own pace, and compare it with how a Kafka consumer reads a topic.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [ATOM](https://www.thoughtworks.com/radar/platforms/atom) now that you know the topic.

## Related blips

- **[[Web as platform]]**: the blip calls Atom one of its foundational technologies.
- **[[Service choreography]]**: a technique from the same editions, which can use feeds of events to coordinate services.
- **[[Apache Kafka]]**: the log of events that took over much of the role of Atom event feeds between systems.
