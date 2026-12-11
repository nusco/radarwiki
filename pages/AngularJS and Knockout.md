- **Blip:** [AngularJS and Knockout](https://www.thoughtworks.com/radar/languages-and-frameworks/angularjs-and-knockout)
- **Time:** ~35 minutes
- **Radar edition:** October 2012
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan: both frameworks are history today. It builds on [[JavaScript MV-star frameworks]], which covers the wider family of frameworks and how AngularJS ended.

---

## Current state (late 2026)

In 2012, the Radar picked two front-runners among the JavaScript frameworks for single-page applications. Both were built around two-way data binding: you declare in the HTML which part of the page shows which value, and the framework keeps the page and the data in sync in both directions. Knockout (2010), by Steve Sanderson, was a small library built on the Model-View-ViewModel pattern from Microsoft's desktop frameworks. AngularJS (2010), from Google, was a full framework, and it won by a wide margin. Then React (2013) showed that one-way data flow was easier to reason about in large applications, and both faded. Google replaced AngularJS with the incompatible Angular, and AngularJS reached end of life in 2021. Knockout still gets occasional releases, mostly for older applications. Two-way binding lives on in a gentler form in frameworks like Vue and Svelte.

## Level 1 — Two-way data binding (~35 min)

How data binding made the page update itself.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/angularjs-and-knockout) (~1 min).
- [ ] **~30 min** · **Do:** Work through the five steps of the [Introduction tutorial](https://learn.knockoutjs.com/#/?tutorial=intro) (Knockout project, ~10 min), which runs in the browser with nothing to install. Done when the page updates the full name as you type the first name, and you can say what code you didn't have to write to make that happen.

## Wrap-up

This plan covers it. AngularJS has its own blip in later editions, [[AngularJS]], and the frameworks that replaced it have their own plans, such as [[React JS]].

## Review the blip

- [ ] **~5 min** · Re-read [AngularJS and Knockout](https://www.thoughtworks.com/radar/languages-and-frameworks/angularjs-and-knockout) now that you know the topic.

## Related blips

- **[[JavaScript MV-star frameworks]]**: the earlier blip on the whole family of frameworks, which named AngularJS and Knockout among others.
- **[[AngularJS]]**: the later blip on AngularJS alone, which became the most popular of these frameworks.
- **[[Backbone.js]]**: the framework that the same edition put on Hold, in favor of these two.
