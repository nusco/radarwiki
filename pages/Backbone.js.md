- **Blip:** [Backbone.js](https://www.thoughtworks.com/radar/languages-and-frameworks/backbone-js)
- **Time:** ~30 minutes
- **Radar edition:** July 2011, October 2012 and May 2013
- **Quadrant:** Languages & Frameworks
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

Backbone.js is rarely used in new projects, so this is a quick historical plan. It builds on [[JavaScript MV-star frameworks|JavaScript MV* frameworks]], which covers the family of frameworks it belonged to.

---

## Current state (late 2026)

Jeremy Ashkenas, also the creator of CoffeeScript, released Backbone.js in 2010. It was one of the first libraries to give structure to JavaScript-heavy web apps: models that sync with a REST API, collections, views that listen to model events, and a router. It was tiny and unopinionated, and for a few years it was everywhere, from Airbnb to SoundCloud. The Radar went from Assess to Hold (currently Caution), complaining that its data binding blurred the line between framework and model. The industry moved on for a different reason: wiring views to model events by hand got messy in large apps, and React (2013) replaced it with a simpler idea, re-rendering the view from the state. Backbone is still maintained, with a release in 2024, and lives on in many older codebases.

## Level 1 — Structure for JavaScript apps (~30 min)

What Backbone offered, and why teams left it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/backbone-js) (~2 min) — read the July 2011 and May 2013 versions, and note how the opinion changed.
- [ ] **~15 min** · Read: [Backbone.js](https://backbonejs.org/) (Backbone docs, ~5 min for the sections) — read only the "Introduction" and "Models and Views" sections at the top of the page. Note how a view learns that its model changed.
- [ ] **~10 min** · Read: [React: Or, #NoBackbone2018](https://engineering.vinted.com/2017/05/04/react/) (Vinted Engineering, May 2017, ~2 min) — a short account from a company that built its site on Backbone for five years, and decided to move to React.

## Wrap-up

This plan covers it. The framework that replaced Backbone in most teams is covered in [[React JS]].

## Review the blip

- [ ] **~5 min** · Re-read [Backbone.js](https://www.thoughtworks.com/radar/languages-and-frameworks/backbone-js) now that you know the topic.

## Related blips

- **[[JavaScript MV-star frameworks|JavaScript MV* frameworks]]**: the family of client-side frameworks that Backbone belonged to.
- **[[AngularJS and Knockout]]**: the frameworks that the Radar preferred at the time, with data binding of their own.
- **[[CoffeeScript]]**: Jeremy Ashkenas's other project, from the same editions.
