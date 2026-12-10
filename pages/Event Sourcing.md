- **Blip:** [Event Sourcing](https://www.thoughtworks.com/radar/techniques/event-sourcing)
- **Time:** ~1.5 hours
- **Radar edition:** July 2011, March 2012 and July 2014
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

Event sourcing stores every change to an application's state as an event, in an append-only log, and rebuilds the current state by replaying the events. Accountants have worked this way for centuries: a ledger never erases an entry, it adds a correction. Martin Fowler described the pattern in 2005, and Greg Young made it popular in the following years, together with CQRS (separate models for writing and reading). Since then, it has become a standard tool for domains where history matters, such as finance, logistics and auditing, with dedicated databases like EventStoreDB (now KurrentDB) and frameworks like Axon. It has also earned a reputation for being overused: teams that apply it to a whole system, instead of the few parts that need it, struggle with evolving event formats, slow rebuilds and eventual consistency. Event sourcing is often confused with event-driven architecture, which uses events to communicate between services: the two work together, but they're different ideas.

## Level 1 — What it is (~30 min)

The log of events is the source of truth, and the current state is derived from it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/event-sourcing) (~2 min) — read the July 2014 and March 2012 versions. Note the benefits they list: auditing, past states, replays for debugging, and retroactive changes.
- [ ] **~25 min** · Read: [Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) (Martin Fowler, Dec 2005, ~6 min for the sections) — the classic description of the pattern. Read the introduction, with its ships and ports, and the "When to Use It" section. Skip the C# examples.

## Level 2 — Build one (~1 hour)

Feel how an event-sourced model behaves, by writing a small one.

- [ ] **~1 hour** · **Do:** In any language, write a bank account that stores only events, such as `Deposited` and `Withdrawn`, each with an amount and a date, and computes its balance by replaying them. Add a query that returns the balance on any past date. Then fix a deposit that was recorded with the wrong amount, without changing or deleting any event. Done when you can show the balance before and after the fix, for any date, and explain why the log still tells the whole story.

## If you have extra time

- [ ] **~2.5 hours** · Watch: [Event Sourcing](https://www.youtube.com/watch?v=8JKjvY4etTY) (Greg Young, GOTO 2014, 54 min) — the person who did most to spread the pattern explains it, and spends as much time on when *not* to use it. Watch it before you propose event sourcing for a real system.

## Wrap-up

This plan covers the pattern. Using events to integrate separate services, a different idea, is covered in [[Service choreography]]. Discovering a domain's events with the business is covered in [[Event Storming]].

## Review the blip

- [ ] **~5 min** · Re-read [Event Sourcing](https://www.thoughtworks.com/radar/techniques/event-sourcing) now that you know the topic.

## Related blips

- **[[Capture domain events explicitly]]**: a later blip on modeling the business events that event sourcing stores.
- **[[Event Storming]]**: a workshop technique for finding a domain's events, which is often the first step toward an event-sourced model.
- **[[Event driven business intelligence]]**: the July 2014 version notes that event sourcing helps analytics, and the two blips first appeared together in July 2011.
