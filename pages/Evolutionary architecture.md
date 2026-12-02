- **Blip:** [Evolutionary architecture](https://www.thoughtworks.com/radar/techniques/evolutionary-architecture)
- **Time:** ~2 hours
- **Radar edition:** January 2010 to March 2012 (five editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan builds on [[Emergent design]]: evolutionary architecture applies the same thinking to whole systems.

---

## Current state (late 2026)

The blip left the Radar in 2012, but the idea grew into one of Thoughtworks' best-known contributions. Neal Ford, Rebecca Parsons and Patrick Kua wrote *Building Evolutionary Architectures* (2017, second edition with Pramod Sadalage in 2023), which added the key tool that the blip lacked: fitness functions, automated checks that protect the qualities an architecture must keep while everything else changes. Microservices, continuous delivery and evolutionary databases all fit the same picture. The 2010 version of the blip talks about SOA and enterprise architecture, but the argument against heavy up-front design is unchanged.

## Level 1 — What it is (~15 min)

An architecture that can change in a good direction, even when the changes can't be predicted.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/evolutionary-architecture) (~3 min) — read the July 2011 and January 2011 versions. Note the tools the 2011 version lists: abstractions, database migrations, test suites, continuous integration and refactoring.
- [ ] **~10 min** · Read: [Foreword to Building Evolutionary Architectures](https://www.martinfowler.com/articles/evo-arch-forward.html) (Martin Fowler, Oct 2017, ~3 min) — why architecture can't be planned once and for all, and what "evolutionary" means.

## Level 2 — How it works (~1.5 hours)

Learn the principles, and how fitness functions guide the evolution.

- [ ] **~1.5 hours** · Watch: [How Will Evolutionary Architecture Evolve?](https://www.infoq.com/presentations/evolutionary-architecture-evolve/) (Rebecca Parsons, QCon, published Sep 2023, 37 min) — the principles of evolutionary architecture by one of its authors, from fitness functions to the last responsible moment, and where the ideas are heading. There's a transcript under the video.

## Level 3 — Your system (~25 min)

Find what your architecture must protect.

- [ ] **~25 min** · **Do:** For a system you know, list three architectural characteristics that matter most (for example, response time, the separation between two modules, or how fast you can deploy). For each one, write how you'd check it automatically in the pipeline, and how often. Done when you have three candidate fitness functions, and you've marked which one you could build first.

## If you have extra time

- [ ] **~1 hour** · Read: [Building Evolutionary Architectures, Chapter 1](https://www.thoughtworks.com/content/dam/thoughtworks/documents/books/bk_building_evolutionary_architectures_second_edition_free_chapter.pdf) (Neal Ford, Rebecca Parsons, Patrick Kua and Pramod Sadalage, 2nd edition, 2023, PDF, ~20 min) — the free first chapter of the book, which Thoughtworks hosts. It defines evolutionary architecture and fitness functions more precisely than the talk.

## Wrap-up

This plan covers the idea. Fitness functions have their own blip, [[Architectural fitness function]], which is the natural next step. If you want the full method, the book *Building Evolutionary Architectures* is worth a weekend.

**Left out from the blip:** the January 2010 version's focus on service-oriented architecture and the web as an enterprise platform. SOA is dated, and the web part is covered in [[Web as platform]].

## Review the blip

- [ ] **~5 min** · Re-read [Evolutionary architecture](https://www.thoughtworks.com/radar/techniques/evolutionary-architecture) now that you know the topic.

## Related blips

- **[[Emergent design]]**: the same idea at the level of code: let the design grow, and defer decisions to the last responsible moment.
- **[[Architectural fitness function]]**: the tool that evolutionary architecture later adopted to guide change.
- **[[Evolutionary database]]**: the 2011 blip lists database migrations among the practices that let an architecture evolve.
