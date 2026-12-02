- **Blip:** [JavaScript as a first class language](https://www.thoughtworks.com/radar/languages-and-frameworks/javascript-as-a-first-class-language)
- **Time:** ~40 minutes
- **Radar edition:** January 2010 to March 2012 (six editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you've written some JavaScript. The blip's advice is now common sense, so the plan is about why it once needed saying.

---

## Current state (late 2026)

In 2010, many teams treated JavaScript as a toy for small effects on web pages, and wrote it without tests, structure or refactoring. The blip asked them to treat it like Java or C#. That happened, and then some: fast engines like V8, Node.js (2009) on the server, the npm ecosystem, and a big update of the language itself in 2015 made JavaScript one of the most used languages in the world. Most large codebases now use TypeScript, which adds static types on top of it. The blip's concern has moved on, from taking JavaScript seriously to managing the complexity of its tooling and dependencies.

## Level 1 — Why JavaScript was misunderstood (~40 min)

The case for JavaScript as a real language, from its most famous advocate.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/javascript-as-a-first-class-language) (~2 min) — read the March 2012 and July 2011 versions. Note the practices the blip asks for: unit testing and refactoring.
- [ ] **~15 min** · Read: [JavaScript: The World's Most Misunderstood Programming Language](https://crockford.com/javascript/javascript.html) (Douglas Crockford, 2001, ~5 min) — why people dismissed JavaScript: the name, the bad books, the browsers. And why it's a real language with closures and objects underneath.
- [ ] **~20 min** · Read: [The World's Most Misunderstood Programming Language Has Become the World's Most Popular Programming Language](https://crockford.com/javascript/popular.html) (Douglas Crockford, Mar 2008, ~7 min) — the follow-up, written as Ajax made JavaScript essential. Compare his view of the language's future with what actually happened.

## Wrap-up

This plan covers it. What came next is covered by later blips, such as [[JavaScript as a platform]] and [[TypeScript]].

**Left out from the blip:** the July 2011 version's remarks on Flash and Silverlight. They're covered in [[RIA]].

## Review the blip

- [ ] **~5 min** · Re-read [JavaScript as a first class language](https://www.thoughtworks.com/radar/languages-and-frameworks/javascript-as-a-first-class-language) now that you know the topic.

## Related blips

- **[[JavaScript as a platform]]**: the later blip on JavaScript growing from a language into a whole platform.
- **[[TypeScript]]**: the typed version of JavaScript that most large codebases use today.
- **[[RIA]]**: the plugin technologies that, as the July 2011 version says, were losing ground to HTML5 and JavaScript.
