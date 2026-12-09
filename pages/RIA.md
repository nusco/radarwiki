- **Blip:** [RIA](https://www.thoughtworks.com/radar/platforms/ria)
- **Time:** ~25 minutes
- **Radar edition:** January 2010 to March 2012 (five editions)
- **Quadrant:** Platforms
- **Ring:** Caution
- **Updated:** 2026-12-02
- **Status:** #undone

The technologies in the blip are all gone, so this is a quick historical plan.

---

## Current state (late 2026)

Rich Internet Applications (RIA) were desktop-like apps that ran in the browser through a plugin: Adobe Flash and Flex, Microsoft Silverlight, or JavaFX. Vendors pushed them hard around 2010, and the Radar moved them to Hold (currently Caution), because they were hard to test, locked you into a vendor, and broke basic web features like bookmarks. The end came quickly: Apple refused to put Flash on the iPhone, HTML5 and JavaScript caught up, and the plugins died. Flash reached its end of life in 2020 and Silverlight in 2021. Today, rich apps are written in JavaScript frameworks, and WebAssembly lets other languages run in the browser, without a plugin.

## Level 1 — Why plugins lost (~25 min)

The arguments against RIA plugins, from the Radar and from Apple.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/ria) (~3 min) — read the March 2012 and August 2010 versions. Note the engineering reasons: testing, partitioning, addressability.
- [ ] **~20 min** · Read: [Thoughts on Flash](https://web.archive.org/web/20100501010616/http://www.apple.com/hotnews/thoughts-on-flash/) (Steve Jobs, Apple, Apr 2010, archived copy, ~8 min) — Apple's open letter on why the iPhone would not run Flash. Compare its reasons with the Radar's: which ones are about technology, and which ones about business?

## Wrap-up

This plan covers it. What replaced the plugins is in [[HTML 5]] and [[JavaScript as a first class language]], and the frameworks that followed are in [[JavaScript MV-star frameworks|JavaScript MV* frameworks]].

## Review the blip

- [ ] **~5 min** · Re-read [RIA](https://www.thoughtworks.com/radar/platforms/ria) now that you know the topic.

## Related blips

- **[[HTML 5]]**: the March 2012 version of the blip says modern HTML now handles most cases that used to need RIA.
- **[[JavaScript as a first class language]]**: the July 2011 version of that blip says Flash and Silverlight were losing ground to HTML5 and JavaScript.
