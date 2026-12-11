- **Blip:** [Lua](https://www.thoughtworks.com/radar/languages-and-frameworks/lua)
- **Time:** ~1 hour
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

---

## Current state (late 2026)

Lua (1993) was created at the Pontifical Catholic University of Rio de Janeiro as a small language to embed inside other programs. It has very few concepts, a tiny and fast interpreter written in portable C, and a clean API for the host program. That made it the scripting language of choice for games, from World of Warcraft's add-ons to Roblox, whose Luau dialect is used by millions of young programmers. Since the blip, it also became the configuration and plugin language of Neovim, and it's still the way to run scripts inside Redis and the Nginx-based OpenResty. Lua doesn't compete with general-purpose languages, but in its niche, embedding, it has no real rival.

## Level 1 — Mechanisms, not policies (~30 min)

The design ideas that keep Lua small.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/lua) (~1 min) — the May 2013 version. Note the variety of places it lists.
- [ ] **~25 min** · Read: [A Look at the Design of Lua](https://www.lua.org/doc/cacm2018.pdf) (Roberto Ierusalimschy, Luiz Henrique de Figueiredo and Waldemar Celes, Communications of the ACM, Nov 2018, ~8 min for the part) — read the introduction, "Design Goals" and "Tables". Note how a single data structure, the table, stands in for arrays, records, objects and modules.

## Level 2 — Try it (~30 min)

Get a feel for the language.

- [ ] **~30 min** · **Do:** Open one of the online interpreters listed on the [Lua demo page](https://www.lua.org/demo.html) (Lua.org). Write a small "object" with a table and a function stored in it, such as a bank account with a deposit method, and call it with the `:` syntax. Done when you can explain how your object works using only tables and functions.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Lua](https://www.thoughtworks.com/radar/languages-and-frameworks/lua) now that you know the topic.

## Related blips

- **[[Polyglot programming]]**: Lua is the typical language to embed in an application written in another language.
- **[[NoSQL]]**: the blip notes that Lua is used to extend NoSQL databases.
