- **Blip:** [Require.js](https://www.thoughtworks.com/radar/languages-and-frameworks/require-js)
- **Time:** ~40 minutes
- **Radar edition:** October 2012
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan: Require.js is history, but the problem it solved still shapes JavaScript.

---

## Current state (late 2026)

Until 2015, JavaScript had no module system of its own: scripts shared one global namespace, and you had to order the `<script>` tags by hand. Require.js (2010), by James Burke, implemented AMD, a format for modules that declare their dependencies and load asynchronously in the browser, plus an optimizer that bundled them for production. Node.js had chosen a different format, CommonJS, and the two competed for years. Bundlers like Browserify and webpack then let developers write CommonJS-style code for the browser too, and ES2015 finally gave the language standard `import` and `export`, which browsers and Node now support. Require.js is rarely used in new projects, and AMD survives mostly in old codebases, but the bundlers that replaced it, from webpack to Vite, still do what its optimizer did.

## Level 1 — Modules before JavaScript had them (~40 min)

How AMD worked, and why it lost.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/require-js) (~1 min).
- [ ] **~35 min** · Read: [Writing Modular JavaScript With AMD, CommonJS & ES Harmony](https://addyosmani.com/writing-modular-js/) (Addy Osmani, 2012, ~12 min for the part) — read the introduction, the AMD sections up to "Loading AMD Modules Using require.js", and the CommonJS sections up to "Basic consumption of exports". Note why the browser needed asynchronous loading while Node didn't.

## If you have extra time

- [ ] **~1.5 hours** · Read: [ES modules: A cartoon deep-dive](https://hacks.mozilla.org/2018/03/es-modules-a-cartoon-deep-dive/) (Lin Clark, Mozilla Hacks, Mar 2018, ~25 min) — how the standard modules that replaced AMD and CommonJS actually work, in illustrated form.

## Wrap-up

This plan covers it. The bundlers that took over its job have their own blips, such as [[Webpack]] and [[Vite]].

## Review the blip

- [ ] **~5 min** · Re-read [Require.js](https://www.thoughtworks.com/radar/languages-and-frameworks/require-js) now that you know the topic.

## Related blips

- **[[JavaScript tooling]]**: the earlier blip on the tools that came with larger JavaScript codebases.
- **[[Backbone.js]]**: the kind of client-side framework whose growing codebases needed modules.
- **[[Webpack]]**: the bundler that replaced Require.js in most projects.
