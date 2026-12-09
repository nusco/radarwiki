- **Blip:** [HAML](https://www.thoughtworks.com/radar/languages-and-frameworks/haml)
- **Time:** ~20 minutes
- **Radar edition:** January 2011 and July 2011
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

Haml is still around, but it stayed a niche of the Ruby world, so this is a quick plan. It assumes that you know HTML.

---

## Current state (late 2026)

Hampton Catlin created Haml in 2006, for Ruby on Rails: you write the structure of an HTML page with indentation instead of closing tags, and Ruby code mixed in. Sass, the CSS language, started life as part of the Haml project. Haml was popular among Rails developers in the early 2010s, and inspired similar languages, like Slim in Ruby and Jade (now Pug) in JavaScript. It's still maintained, but most Rails projects stayed with ERB templates, which are plain HTML, and front-end developers moved to JSX and component frameworks, where markup lives next to JavaScript. The lasting lesson is the trade-off the blip hints at: a terser syntax is nicer to write, but plain HTML is easier for everyone else to read.

## Level 1 — HTML by indentation (~20 min)

What Haml looks like, and why people liked it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/haml) (~1 min) — note that the Radar doesn't see it as a general replacement for HTML.
- [ ] **~15 min** · Read: [Haml Tutorial](https://haml.info/tutorial.html) (Haml project, ~3 min) — the official tutorial, which converts an ERB template to Haml step by step. Compare each Haml example with the HTML it produces, and decide which one you'd rather maintain.

## Wrap-up

This plan covers it. Haml's sibling for stylesheets is in [[SASS, SCSS, LESS, and Stylus]].

## Review the blip

- [ ] **~5 min** · Re-read [HAML](https://www.thoughtworks.com/radar/languages-and-frameworks/haml) now that you know the topic.

## Related blips

- **[[SASS, SCSS, LESS, and Stylus]]**: languages that do for CSS what Haml does for HTML, from the same editions. Sass started as part of the Haml project.
- **[[Ruby]]**: Haml was born in the Ruby on Rails world, and its templates embed Ruby code.
