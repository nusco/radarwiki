- **Blip:** [Calatrava](https://www.thoughtworks.com/radar/platforms/calatrava)
- **Time:** ~25 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

Calatrava has been inactive since 2015, so this is a quick, historical plan. It builds on [[Cross-platform mobile toolkits]], which covers why the Radar distrusted "write once, run anywhere" on mobile.

---

## Current state (late 2026)

Calatrava (2012) was an open-source framework from a group of Thoughtworkers. It shared an app's logic across iOS, Android and the mobile web, by writing it in JavaScript or CoffeeScript, while each platform kept its own native user interface. That was the opposite of most cross-platform toolkits of the time, which tried to share the interface too, and that's why the Radar, otherwise skeptical of such tools, thought it worth a look. Calatrava itself never caught on, and its repository went quiet in 2015. Its idea, though, came back strongly: Kotlin Multiplatform shares business logic in Kotlin and leaves the UI native, the same split, and it's now a mainstream choice for mobile teams.

## Level 1 — Share the logic, not the UI (~25 min)

How Calatrava split an app, and why.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/calatrava) (~1 min) — the May 2013 version.
- [ ] **~20 min** · Read: [Announcing Calatrava](http://overwatering.org/blog/2012/10/announcing-calatrava/) (Giles Edwards-Alexander, Oct 2012, ~5 min) — the announcement by its maintainer: how the logic drives native screens through a bridge, and why the framework refuses to abstract the UI. Note what a team still has to write three times.

## Wrap-up

This plan covers it. The idea of sharing logic but not UI is alive in [[Kotlin Multiplatform Mobile]].

## Review the blip

- [ ] **~5 min** · Re-read [Calatrava](https://www.thoughtworks.com/radar/platforms/calatrava) now that you know the topic.

## Related blips

- **[[Cross-platform mobile toolkits]]**: the toolkits that the May 2013 version says the Radar had been skeptical of.
- **[[JavaScript as a platform]]**: the blip from the same edition names Calatrava as an example of JavaScript used for code reuse.
- **[[Kotlin Multiplatform Mobile]]**: a later framework built on the same idea, shared logic with native UI.
