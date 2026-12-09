- **Blip:** [SASS, SCSS, LESS, and Stylus](https://www.thoughtworks.com/radar/languages-and-frameworks/sass-scss-less-and-stylus)
- **Time:** ~1 hour
- **Radar edition:** January 2011 to October 2012 (four editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you know CSS. CSS has since absorbed the main features of these languages, so the plan ends with what's left for them to do.

---

## Current state (late 2026)

CSS preprocessors add features to CSS, such as variables, nesting, mixins and imports, and compile to plain CSS. Sass came first (2006), with an indented syntax inspired by Haml, and in 2010 added SCSS, a syntax that is a superset of CSS. LESS (2009) and Stylus (2010) followed. In the 2010s, almost every serious front-end project used one of them. Sass won: Bootstrap moved from LESS to Sass in 2018, and LESS and Stylus faded. Then CSS itself caught up. Custom properties (CSS variables) have worked in all major browsers since 2017, and native nesting since 2023. Together with utility-first frameworks like Tailwind and build tools like PostCSS, they mean that many new projects need no preprocessor at all. Sass is still widely used, now as Dart Sass, for its mixins, functions and modules.

## Level 1 — CSS with superpowers (~25 min)

What preprocessors added to CSS.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/sass-scss-less-and-stylus) (~1 min) — the October 2012 version, which moved the blip to Adopt.
- [ ] **~20 min** · Read: [Sass Basics](https://sass-lang.com/guide/) (Sass docs, ~6 min) — a short tour of variables, nesting, modules, mixins, inheritance and operators. Each example is shown in both syntaxes: read the SCSS one.

## Level 2 — CSS catches up (~35 min)

Decide what a preprocessor still adds to a modern project.

- [ ] **~15 min** · Read: [Sass and Native Nesting](https://sass-lang.com/blog/sass-and-native-nesting/) (Natalie Weizenbaum, Sass blog, Mar 2023, ~4 min) — Sass's lead designer on how native CSS nesting differs from Sass's, and what that means for Sass.
- [ ] **~20 min** · **Do:** Take a stylesheet from a project of yours, or one of the examples from Sass Basics. Rewrite it in plain CSS, using custom properties for variables and native nesting. Done when you've listed the features you couldn't translate, and decided whether they're worth a build step.

## Wrap-up

This plan covers it. The utility-first alternative to writing stylesheets is in [[Tailwind CSS]].

## Review the blip

- [ ] **~5 min** · Re-read [SASS, SCSS, LESS, and Stylus](https://www.thoughtworks.com/radar/languages-and-frameworks/sass-scss-less-and-stylus) now that you know the topic.

## Related blips

- **[[HAML]]**: a markup language from the same editions, which does for HTML what these languages do for CSS. Sass started as part of the Haml project.
- **[[Node.js]]**: the January 2014 version of that blip suggests Node.js for development tasks such as compiling SASS and LESS.
- **[[Tailwind CSS]]**: a later approach to styling that sidesteps writing stylesheets.
