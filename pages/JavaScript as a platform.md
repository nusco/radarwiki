- **Blip:** [JavaScript as a platform](https://www.thoughtworks.com/radar/languages-and-frameworks/javascript-as-a-platform)
- **Time:** ~1 hour 50 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[JavaScript as a first class language]].

---

## Current state (late 2026)

In 2012, JavaScript was escaping the browser: Node.js ran it on servers, frameworks like Meteor and Calatrava used it to share code across the client, the server and mobile apps, and languages like CoffeeScript compiled to it. The blip wondered whether JavaScript was becoming a platform rather than just a language, and the answer was yes. JavaScript and its typed superset TypeScript now run servers, desktop apps through Electron, mobile apps through React Native, and serverless functions, and runtimes like Deno and Bun compete with Node. As a compile target, it found a successor: WebAssembly (2017) lets languages like Rust and C++ run in the browser at near-native speed, which is what "JavaScript as assembly language" was reaching for.

## Level 1 — The assembly language of the web (~20 min)

Why people started treating JavaScript as a target, not just a language.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/javascript-as-a-platform) (~1 min) — the May 2013 version. Note the examples it gives.
- [ ] **~15 min** · Read: [JavaScript is Assembly Language for the Web](https://www.hanselman.com/blog/javascript-is-assembly-language-for-the-web-sematic-markup-is-dead-clean-vs-machinecoded-html) (Scott Hanselman, Jul 2011, ~5 min, without the comments) — the post that made the comparison popular, written as compilers to JavaScript multiplied.

## Level 2 — Where it led (~1.5 hours)

A funny and serious look at where JavaScript as a platform could go.

- [ ] **~1.5 hours** · Watch: [The Birth & Death of JavaScript](https://www.destroyallsoftware.com/talks/the-birth-and-death-of-javascript) (Gary Bernhardt, PyCon, 2014, 29 min) — a talk from an imagined 2035, about how JavaScript took over by becoming a compile target for everything else. Note which of its "predictions" WebAssembly has since made real.

## Wrap-up

This plan covers it. The typed language that most JavaScript developers now write is in [[TypeScript]], and compiling other languages for the browser is in [[WebAssembly]].

## Review the blip

- [ ] **~5 min** · Re-read [JavaScript as a platform](https://www.thoughtworks.com/radar/languages-and-frameworks/javascript-as-a-platform) now that you know the topic.

## Related blips

- **[[JavaScript as a first class language]]**: the earlier blip that asked teams to take JavaScript seriously as a language.
- **[[Node.js]]**: the blip names it as the main example of JavaScript leaving the browser.
- **[[Meteor.js]]**: another example in the blip, sharing JavaScript between client and server.
- **[[Calatrava]]**: the blip's example of JavaScript used to share code across mobile platforms.
