- **Blip:** [Emergent design](https://www.thoughtworks.com/radar/techniques/emergent-design)
- **Time:** ~1 hour
- **Radar edition:** January 2010 to March 2012 (six editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you know what refactoring and test-driven development are.

---

## Current state (late 2026)

Emergent design (also called evolutionary design) means letting a program's design grow from the code, through refactoring, instead of drawing it up front. In 2010, it was still controversial. Today it's how most agile teams work, at least in principle, and the debate has moved on to its limits: without tests and steady refactoring, "emergent" design becomes no design at all. The idea scaled up to whole systems as [[Evolutionary architecture]], and coding agents, which can refactor quickly but tend to pile up code, give its old disciplines a new relevance.

## Level 1 — What it is (~20 min)

Design grows from working code, guided by simple rules.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/emergent-design) (~2 min) — read the March 2012 and July 2011 versions. Note the two facets in 2012: deciding at the last responsible moment, and harvesting patterns from existing code.
- [ ] **~15 min** · Read: [Beck Design Rules](https://martinfowler.com/bliki/BeckDesignRules.html) (Martin Fowler, Mar 2015, ~5 min) — Kent Beck's four rules of simple design. They are the "how" of emergent design: each refactoring moves the code toward them.

## Level 2 — When it works (~40 min)

Know what emergent design needs, and where planning still has a place.

- [ ] **~40 min** · Read: [Is Design Dead?](https://www.martinfowler.com/articles/designDead.html) (Martin Fowler, 2000, updated May 2004, ~35 min) — the classic essay on planned versus evolutionary design. Read up to and including "Growing an Architecture". Take note of the "enabling practices" that make evolutionary design work, and of what Fowler still designs up front.

## If you have extra time

- [ ] **~15 min** · Read: [Emergent Design & Evolutionary Architecture at DeveloperWorks](https://memeagora.blogspot.com/2009/02/emergent-design-evolutionary.html) (Neal Ford, Feb 2009, ~4 min) — the announcement of Ford's IBM article series from the blip's time, which explains how he connected the two ideas. The IBM articles themselves are no longer online.

## Wrap-up

This plan covers it. The lean idea of the last responsible moment comes from [[Lean software development]], and the same thinking applied to architecture is [[Evolutionary architecture]].

**Left out from the blip:** set-based design, which the July 2011 version mentions. It's a lean product development technique that rarely shows up in software today.

## Review the blip

- [ ] **~5 min** · Re-read [Emergent design](https://www.thoughtworks.com/radar/techniques/emergent-design) now that you know the topic.

## Related blips

- **[[Evolutionary architecture]]**: emergent design applied to the architecture of whole systems.
- **[[Lean software development]]**: the source of the last responsible moment, and of set-based design.
