- **Blip:** [CoffeeScript](https://www.thoughtworks.com/radar/languages-and-frameworks/coffeescript)
- **Time:** ~45 minutes
- **Radar edition:** July 2011 to January 2014 (four editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

CoffeeScript is rarely used today, so this is a quick plan. It assumes that you know modern JavaScript.

---

## Current state (late 2026)

Jeremy Ashkenas released CoffeeScript in 2009: a small language with a clean, Ruby- and Python-like syntax that compiles to readable JavaScript, and avoids many of JavaScript's traps. It was hugely popular in the early 2010s. Rails shipped with it, and companies like Dropbox and GitHub wrote large codebases in it. Then JavaScript itself caught up. ES2015 (also called ES6) adopted many of CoffeeScript's ideas, such as arrow functions, classes, destructuring and template strings, and Babel let developers use them right away. Most teams migrated back to plain JavaScript, and later to TypeScript, which compiles to JavaScript too but adds types instead of new syntax. CoffeeScript 2 (2017) still exists, and its biggest legacy is the modern JavaScript it helped shape.

## Level 1 — A better syntax for JavaScript (~45 min)

What CoffeeScript fixed, and why teams left it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/coffeescript) (~2 min) — read the March 2012 and January 2014 versions. Note why the Radar liked CoffeeScript but disliked GWT, although both generate JavaScript.
- [ ] **~10 min** · Skim: [CoffeeScript](https://coffeescript.org/) (CoffeeScript docs) — scroll through the examples, with CoffeeScript on the left and the JavaScript it compiles to on the right. Count how many of the features you now use in plain JavaScript.
- [ ] **~25 min** · Read: [CoffeeScript](https://chadaustin.me/2015/05/coffeescript/) (Chad Austin, May 2015, ~7 min) — an engineer explains why his team at IMVU tried CoffeeScript and went back to JavaScript after a couple of months: it improves the syntax but not the semantics, and some of its syntax is ambiguous. Try a few of his puzzles on the CoffeeScript site, and note his point about the difference between syntax and semantics, which explains why TypeScript won.

## Wrap-up

This plan covers it. The language that took over the job of improving on JavaScript, with types, is covered in [[TypeScript]].

## Review the blip

- [ ] **~5 min** · Re-read [CoffeeScript](https://www.thoughtworks.com/radar/languages-and-frameworks/coffeescript) now that you know the topic.

## Related blips

- **[[TypeScript]]**: a later language that compiles to JavaScript, which took over CoffeeScript's role.
- **[[GWT]]**: the March 2012 version contrasts CoffeeScript with GWT, which hides JavaScript instead of improving it.
- **[[JavaScript as a first class language]]**: CoffeeScript was one way to treat JavaScript code with the care it needed.
