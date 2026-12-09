- **Blip:** [Concurrency abstractions and patterns](https://www.thoughtworks.com/radar/techniques/concurrency-abstractions-and-patterns)
- **Time:** ~1.5 hours
- **Radar edition:** January 2011 and July 2011
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

This plan builds on [[Concurrent languages]], which covers the ideas of message passing and the difference between concurrency and parallelism. Here, the focus is on why concurrency became unavoidable, and on designs that avoid threads and locks.

---

## Current state (late 2026)

Around 2005, processors stopped getting faster and started getting more cores, so programs had to do several things at once to get faster. Threads, locks and semaphores were the standard tools, and they made code hard to test and full of subtle bugs. The blip pointed to higher-level models: Clojure's immutable data and software transactional memory, Erlang's actors, message-passing libraries like Retlang for .NET, and event-driven designs. Many of these became mainstream in some form. Actors spread to the JVM with Akka (forked as Apache Pekko after Akka changed its license in 2022), async/await reached most languages, Go made channels popular, Java 21 added virtual threads, and Rust made data races a compile-time error. Most developers today use concurrency through these abstractions, rarely through raw threads.

## Level 1 — Why concurrency became unavoidable (~50 min)

The change in hardware that forced the change in software.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/concurrency-abstractions-and-patterns) (~1 min) — note the models it names as alternatives to threads and locks.
- [ ] **~45 min** · Read: [The Free Lunch Is Over](http://www.gotw.ca/publications/concurrency-ddj.htm) (Herb Sutter, Dr. Dobb's Journal, Mar 2005, ~15 min) — the essay that told developers that faster processors would no longer speed up their programs for free. Note his predictions, and check which ones came true.

## Level 2 — Avoiding shared state (~45 min)

A famous design that got its speed by avoiding locks altogether.

- [ ] **~45 min** · Read: [The LMAX Architecture](https://martinfowler.com/articles/lmax.html) (Martin Fowler, Jul 2011, ~12 min for the sections below) — a trading platform that processes millions of orders per second on a single thread, surrounded by lock-free queues. Read the introduction, "Overall Structure", "Business Logic Processor" and "Should you use this architecture?", and skim the rest. Note how the design keeps concurrency at the edges, where it's easy to reason about.

## Wrap-up

This plan covers the ideas. To go further, study the concurrency model of the language you use most, or one of the languages with their own blips, such as [[Clojure]], [[Elixir]] and [[Go language]].

**Left out from the blip:** Retlang, a .NET library for message passing, which has had no release since 2011.

## Review the blip

- [ ] **~5 min** · Re-read [Concurrency abstractions and patterns](https://www.thoughtworks.com/radar/techniques/concurrency-abstractions-and-patterns) now that you know the topic.

## Related blips

- **[[Concurrent languages]]**: languages built around the same models, such as Erlang.
- **[[Clojure]]**: the blip names Clojure's model as one of the more reliable alternatives to threads and locks.
- **[[GPGPU]]**: another way, from the same editions, to use massively parallel hardware.
