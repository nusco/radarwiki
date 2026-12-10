- **Blip:** [Mechanical sympathy](https://www.thoughtworks.com/radar/techniques/mechanical-sympathy)
- **Time:** ~1.5 hours
- **Radar edition:** March 2012
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you know roughly what a CPU cache and a thread are.

---

## Current state (late 2026)

"Mechanical sympathy" is a racing driver's phrase for understanding the car you drive. Martin Thompson borrowed it for software that works with the hardware instead of against it: memory accessed in predictable patterns, data laid out to fit CPU caches, and threads that don't fight over the same data. His work at LMAX, a financial exchange, made the idea famous: its Disruptor library let a single Java thread process millions of events per second. Most developers rarely need this, since cloud machines are cheap and most code waits on the network. It came back with AI, though: inference servers, databases and data platforms live or die by memory bandwidth and cache behavior, and the same principles apply to GPUs.

## Level 1 — Fast code on real hardware (~40 min)

The handful of principles behind mechanically sympathetic code.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/mechanical-sympathy) (~1 min) — note the worry it starts from: developers drifting away from the hardware.
- [ ] **~35 min** · Read: [Principles of Mechanical Sympathy](https://martinfowler.com/articles/mechanical-sympathy-principles.html) (Caer Sanders, martinfowler.com, Apr 2026, ~9 min) — four everyday principles: predictable memory access, cache lines, the single-writer principle and natural batching, with examples from AI inference and data platforms.

## Level 2 — The LMAX story (~45 min)

The system that made the idea famous.

- [ ] **~45 min** · Read: [The LMAX Architecture](https://martinfowler.com/articles/lmax.html) (Martin Fowler, Jul 2011, ~15 min for the sections) — read the introduction and the sections "Overall Structure", "Business Logic Processor", "Keeping it all in memory", "Input and Output Disruptors" and "Queues and their lack of mechanical sympathy". Note why the team chose a single thread, and how that choice depends on keeping everything in memory.

## If you have extra time

- [ ] **~2.5 hours** · Watch: [Mechanical Sympathy](https://www.infoq.com/presentations/mechanical-sympathy) (Martin Thompson, QCon, 2014, 50 min) — the person who brought the phrase to software, on how understanding hardware leads to simpler, faster designs.

## Wrap-up

This plan covers the idea for a generalist. Asynchronous, single-threaded servers, a related idea about not wasting resources, are covered in [[Single threaded servers with asynchronous I-O|Single threaded servers with asynchronous I/O]].

## Review the blip

- [ ] **~5 min** · Re-read [Mechanical sympathy](https://www.thoughtworks.com/radar/techniques/mechanical-sympathy) now that you know the topic.

## Related blips

- **[[Care about hardware]]**: another blip from the same edition that asks software people to pay attention to hardware.
- **[[Single threaded servers with asynchronous I-O|Single threaded servers with asynchronous I/O]]**: like the LMAX design, these servers get more out of the hardware by avoiding thread contention.
