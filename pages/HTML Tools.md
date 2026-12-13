- **Blip:** [HTML Tools](https://www.thoughtworks.com/radar/techniques/html-tools)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

---

## Current state (late 2026)

Simon Willison coined the term in December 2025, after building over 150 small utilities as single HTML files, almost all of them written by LLMs. The idea isn't new (people have shared single-file web pages forever), but coding agents made such tools cheap to build, so sharing them became the bottleneck, and a single file is the easiest thing to share. The April 2026 Radar put the approach in Assess. It isn't in the November 2026 Radar. It's a habit more than a technology: the only question is whether it fits the tool you want to build.

## Level 1 — What it is (~10 min)

See what an HTML tool looks like, and why it's easier to share than a CLI or a web app.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/html-tools) (~1 min) — the trade-off: easier to share than a CLI, simpler than a hosted web app, with the browser sandbox as a partial security net.
- [ ] **~5 min** · **Do:** Browse [tools.simonwillison.net](https://tools.simonwillison.net/), the collection behind the blip, and try two tools that catch your eye. Then use "view source" on one of them and notice that the whole tool is one file.

## Level 2 — Build one (~1 hour)

Build a small HTML tool with a coding agent, and share it.

- [ ] **~30 min** · Read: [Useful patterns for building HTML tools](https://simonwillison.net/2025/Dec/10/html-tools/) (Simon Willison, Dec 2025, ~14 min) — the post that coined the term, cited by the blip. It covers the anatomy of a tool, prototyping in chat, loading libraries from CDNs, hosting, and patterns like copy-and-paste and keeping state in the URL.
- [ ] **~30 min** · **Do:** Think of a small task you do by hand every week, like reformatting some data or checking a file. Ask your coding agent or chat assistant to build it as a single HTML file, with no build step. Open it in a browser, fix what's wrong, then share it with a colleague by sending them the file or hosting it somewhere static. Done when someone else has used it.

## Wrap-up

This plan covers it. Before you open an HTML tool that someone else wrote, read its source: the browser sandbox limits what it can do, but it can still send data you paste into it to a server.

## Review the blip

- [ ] **~5 min** · Re-read [HTML Tools](https://www.thoughtworks.com/radar/techniques/html-tools) now that you know the topic.

## Related blips

- **[[Self-serve UI prototyping with GenAI]]**: another way that generative AI lets people produce small, working web artifacts without a full development setup.
