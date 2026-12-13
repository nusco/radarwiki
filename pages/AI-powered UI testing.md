- **Blip:** [AI-powered UI testing](https://www.thoughtworks.com/radar/techniques/ai-powered-ui-testing)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2025 and November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you've written automated UI tests, for example with Playwright or Selenium.

---

## Current state (late 2026)

In April 2025, AI-powered UI testing mostly meant tools that let a multimodal model click through an application from natural-language instructions: useful for exploratory testing, but non-deterministic and flaky. By November 2025 the approach had shifted: Playwright and Selenium got MCP servers, so a coding agent could drive a real browser through reliable automation and then write ordinary, deterministic test code. Playwright went further with built-in test agents that plan tests, generate them and repair the ones that break. The Radar kept the technique in Assess, as a fast-moving space without much field experience yet. It isn't in the 2026 Radars.

## Level 1 — What changed (~10 min)

Tell the early AI testing tools apart from the agent-plus-framework approach.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/ai-powered-ui-testing) (~3 min for both versions) — read April 2025 for the first wave of tools, then November 2025 for the move to MCP servers and test agents.

## Level 2 — The tools (~25 min)

Know how an agent drives a browser, and what Playwright's test agents do.

- [ ] **~15 min** · Read: [Agents](https://playwright.dev/docs/test-agents) (Playwright docs, ~5 min) — the three built-in agents: a planner that explores the app and writes a test plan, a generator that turns it into test files, and a healer that repairs failing tests.
- [ ] **~10 min** · Skim: [Playwright MCP](https://github.com/microsoft/playwright-mcp) (README) — how a coding agent controls a browser through the page's accessibility tree rather than screenshots, and how to add it to your agent.

## Level 3 — Generate tests for your app (~40 min)

Let an agent write UI tests, and judge whether you'd keep them.

- [ ] **~40 min** · **Do:** In a web application of yours with Playwright set up, use the test agents or your coding agent with Playwright MCP to plan and generate tests for one user flow, like signing up or checking out. Run the generated tests several times. Then read them as you'd review a colleague's: are the selectors robust, do the assertions check what matters? Done when you've kept, fixed or discarded each test, and you can say how much time it saved.

## Wrap-up

This plan covers it. AI agents that drive browsers for tasks other than testing are covered in [[Browser Use]].

## Review the blip

- [ ] **~5 min** · Re-read [AI-powered UI testing](https://www.thoughtworks.com/radar/techniques/ai-powered-ui-testing) now that you know the topic.

## Related blips

- **[[Model Context Protocol (MCP)]]**: the protocol through which coding agents drive Playwright and Selenium.
- **[[Playwright]]**: the browser testing framework with its own MCP server and test agents.
