- **Blip:** [Client-side MVC](https://www.thoughtworks.com/radar/tools/client-side-mvc)
- **Time:** ~40 minutes
- **Radar edition:** March 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

The blip has no text of its own, and the frameworks it refers to are covered in [[JavaScript MV-star frameworks|JavaScript MV* frameworks]], so this plan focuses on the pattern behind them.

---

## Current state (late 2026)

Around 2012, JavaScript applications in the browser grew big enough to need structure, and developers borrowed Model-View-Controller (MVC), a pattern from the desktop GUIs of the 1970s and 1980s. Frameworks like Backbone.js, Knockout and AngularJS each implemented their own version of it, and argued about which one was "real" MVC, so the Radar soon called the family "MV*". React (2013) moved away from the pattern: the view is a function of the state, re-rendered when the state changes. MVC's core idea survives in every modern framework, though: keep the data and the rules about it separate from the code that displays them.

## Level 1 — What MVC really meant (~40 min)

The original pattern, which explains much of what the client-side frameworks borrowed and changed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/client-side-mvc) (~1 min) — it only says that the topic was included for visibility.
- [ ] **~35 min** · Read: [GUI Architectures](https://www.martinfowler.com/eaaDev/uiArchs.html) (Martin Fowler, Jul 2006, ~10 min for the section) — read only the "Model View Controller" section. Note the two ideas Fowler says matter most in MVC: separating presentation from the model, and updating views through events, and how often MVC is misunderstood.

## Wrap-up

This plan covers it. The client-side frameworks of the time are covered in [[JavaScript MV-star frameworks|JavaScript MV* frameworks]] and [[Backbone.js]].

## Review the blip

- [ ] **~5 min** · Re-read [Client-side MVC](https://www.thoughtworks.com/radar/tools/client-side-mvc) now that you know the topic.

## Related blips

- **[[JavaScript MV-star frameworks|JavaScript MV* frameworks]]**: the later blip on the same family of frameworks.
- **[[Backbone.js]]**: one of the first client-side MVC frameworks.
- **[[JavaScript tooling]]**: a blip from the same edition, which lists client-side MVC frameworks among the tools that JavaScript codebases need.
