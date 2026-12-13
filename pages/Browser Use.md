- **Blip:** [Browser Use](https://www.thoughtworks.com/radar/languages-and-frameworks/browser-use)
- **Time:** ~55 minutes
- **Radar edition:** April 2025 and November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know Python, and have built a simple LLM agent.

---

## Current state (late 2026)

Many tasks still live behind web interfaces with no API, so agents that can operate a browser are useful for automation, research and testing. Browser Use, an open-source Python library launched in late 2024, lets an LLM agent navigate pages, fill in forms, extract text and work across tabs, combining screenshots with the page's structure. The Radar put it in Assess in April 2025 and again in November 2025, after a team used it to run natural-language test cases overnight, with the caveat that its failure reports needed custom work. Since then, the agent has been rewritten to drive Chrome directly through its DevTools Protocol, writing Python code for each step, and the company now markets its cloud as "stealth" browser infrastructure that gets past bot defenses, which raises questions about the terms of service of the sites you automate. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what a browser agent does, and how Browser Use works today.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/browser-use) (~2 min for both versions) — what it can do, and the team's experiment with automated testing.
- [ ] **~10 min** · Skim: [Browser Use](https://github.com/browser-use/browser-use) (README) — the current design, with the model writing code in a persistent session, and the demos.

## Level 2 — Automate a task (~40 min)

Give an agent a real task in a browser, and judge its reliability.

- [ ] **~40 min** · **Do:** Follow the [Quickstart](https://docs.browser-use.com/open-source/quickstart) (Browser Use docs) to run the agent. Give it a multi-step task on a site you're allowed to automate, like your own app or a public test site: log in, find a record, change it. Run it three times, and note where it hesitates or fails, and what it reports. Done when you can say whether you'd trust it for the task unattended, and what checks you'd add.

## Wrap-up

This plan covers it for a generalist. Using AI agents for UI testing in particular is covered in [[AI-powered UI testing]].

## Review the blip

- [ ] **~5 min** · Re-read [Browser Use](https://www.thoughtworks.com/radar/languages-and-frameworks/browser-use) now that you know the topic.

## Related blips

- **[[Playwright]]**: the browser automation library that Browser Use was originally built on.
