- **Blip:** [Logic-free markup](https://www.thoughtworks.com/radar/tools/logic-free-markup)
- **Time:** ~30 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

Template languages let a view mix HTML with code, and many views ended up full of conditions, loops and database calls. "Logic-less" templates like Mustache (2009) and its extension Handlebars allow almost no logic: just tags that a model fills in. That forces the logic back into code, where it can be tested. Mustache is still used, especially for configuration files and code generators, and Handlebars lived on in Ember. In web user interfaces, the trend went the opposite way: React's JSX mixes markup into full JavaScript. The principle behind the blip survived as advice, though: keep components that display data separate from the logic that computes it.

## Level 1 — Templates with no logic (~30 min)

What a logic-less template looks like, and what it forces you to do.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/logic-free-markup) (~1 min) — the October 2012 version. Note the three consequences it lists of putting logic in views.
- [ ] **~25 min** · Read: [mustache(5)](https://mustache.github.io/mustache.5.html) (Mustache manual, ~8 min) — the whole language fits in one page: variables, sections and a few other tags. Note how sections replace both `if` and loops, and where the logic has to go instead.

## Wrap-up

This plan covers it. The client-side frameworks that used templates like these are covered in [[JavaScript MV-star frameworks|JavaScript MV* frameworks]].

## Review the blip

- [ ] **~5 min** · Re-read [Logic-free markup](https://www.thoughtworks.com/radar/tools/logic-free-markup) now that you know the topic.

## Related blips

- **[[Client-side MVC]]**: logic-free templates are a strict form of the separation between view and model that MVC asks for.
- **[[HAML]]**: a template language that changes the syntax of HTML, but still allows logic in the view.
- **[[Jade]]**: another template language from the same edition, which also allows logic in the view.
