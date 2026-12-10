- **Blip:** [HTML5 for offline applications](https://www.thoughtworks.com/radar/languages-and-frameworks/html5-for-offline-applications)
- **Time:** ~50 minutes
- **Radar edition:** July 2011 to May 2013 (four editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

The feature in the blip was replaced years ago, so this is a quick historical plan. It builds on [[HTML 5]].

---

## Current state (late 2026)

The blip pointed out that a web app could work offline, without becoming a native app, thanks to two HTML5 features: storage in the browser, and the Application Cache (AppCache), a manifest file that listed what the browser should keep for offline use. Storage lasted: `localStorage` and the IndexedDB database are standard in every browser. AppCache didn't: it looked simple, but its rules were so surprising that developers struggled to use it. Browser makers replaced it with Service Workers (2015), a script that sits between the page and the network and decides in code what to cache and when, and they removed AppCache from browsers by 2021. Service Workers are the basis of Progressive Web Apps, which can work offline and be installed like native apps.

## Level 1 — Offline web apps, the first time (~50 min)

How the first offline web apps worked, and why their main tool failed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/html5-for-offline-applications) (~2 min) — read the March 2012 and May 2013 versions. Note the "tendency" that the 2013 version argues against.
- [ ] **~45 min** · Read: [Application Cache is a Douchebag](https://alistapart.com/article/application-cache-is-a-douchebag/) (Jake Archibald, A List Apart, May 2012, ~17 min) — a developer who built an offline mobile site with AppCache explains its gotchas, one by one, with humor. Note how many of them come from rules that you couldn't change in code. Archibald later worked on Service Workers, its replacement.

## Wrap-up

This plan covers it. The modern way to build offline web apps is covered in [[Progressive Web Applications]].

## Review the blip

- [ ] **~5 min** · Re-read [HTML5 for offline applications](https://www.thoughtworks.com/radar/languages-and-frameworks/html5-for-offline-applications) now that you know the topic.

## Related blips

- **[[HTML 5]]**: the blip on the whole set of HTML5 features, which this one narrows to offline use.
- **[[HTML5 storage instead of cookies]]**: a later blip on the browser storage that offline apps relied on.
- **[[Progressive Web Applications]]**: the later approach to offline web apps, built on Service Workers.
