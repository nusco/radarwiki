- **Blip:** [Mermaid](https://www.thoughtworks.com/radar/tools/mermaid)
- **Time:** ~1.5 hours
- **Radar edition:** November 2018 and September 2023
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

No time budget was given. A single tool usually gets an hour or less, but Mermaid has become the default way to put diagrams in Markdown, and the format coding agents reach for when they draw.

---

## Current state (late 2026)

Knut Sveidqvist created Mermaid in 2014, to keep diagrams as up to date as the docs around them. It's still open source and actively developed (version 12 in 2026), with a commercial editor, Mermaid Chart, from a company that its creator co-founded in 2022. The blip has been off the Radar since it reached Adopt in 2023, because there was nothing left to say: GitHub, GitLab, Obsidian, Notion and many other tools render Mermaid out of the box. Since then, coding agents have made it even more common. Agents write plans, specs and docs in Markdown, and when they need a diagram, they usually write Mermaid.

## Level 1 — What it is (~10 min)

Mermaid turns a few lines of text in a Markdown file into a diagram.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/mermaid) (~2 min). Read both editions: the 2018 one describes the tool, the 2023 one explains why it moved to Adopt.
- [ ] **~5 min** · Read: [Include diagrams in your Markdown files with Mermaid](https://github.blog/developer-skills/github/include-diagrams-markdown-files-mermaid/) (Martin Woodward and Adam Biagianti, GitHub, Feb 2022, 2 min) — the announcement that made Mermaid mainstream. Look at the example: a code block marked `mermaid` becomes a diagram.

## Level 2 — Write diagrams (~45 min)

Learn the syntax of the most common diagram types, and draw a system you know.

- [ ] **~20 min** · Read: [How to Create Diagrams as Code with Mermaid, GitHub, and Visual Studio Code](https://www.freecodecamp.org/news/diagrams-as-code-with-mermaid-github-and-vs-code/) (Zaira Hira, freeCodeCamp, Sep 2023, 6 min) — a beginner tutorial with one worked example for each common diagram type: flowchart, sequence, class, Gantt and pie. Focus on flowcharts and sequence diagrams, which you'll use most.
- [ ] **~25 min** · **Do:** Open the [Mermaid Live Editor](https://mermaid.live/edit), and draw a system you know: a flowchart of its main components, and a sequence diagram of one request through them. Use [Flowcharts Syntax](https://mermaid.js.org/syntax/flowchart.html) as a reference for shapes, arrows and subgraphs. You're done when both diagrams render, and someone who doesn't know the system could follow them.

## Level 3 — Mermaid and coding agents (~30 min)

Agents and humans can both read and write Mermaid, so it's a good format for diagrams in agent-written docs.

- [ ] **~10 min** · Read: [Why Mermaid is the Best Way to Document Your Architecture in the AI Era](https://dev.to/darkmavis1980/why-mermaid-is-the-best-way-to-document-your-architecture-in-the-ai-era-2dgb) (Alessio Michelini, DEV, Feb 2026, 4 min) — a short opinion piece on why Mermaid beats ASCII art for both reviewers and LLMs. Take its token count as an illustration from one toy diagram, not a measurement.
- [ ] **~20 min** · **Do:** In one of your own projects, ask your coding agent to write a Markdown file that explains one module, with a Mermaid diagram of how its parts fit together. Render it on GitHub, GitLab or in your editor, and compare it with your Level 2 diagrams and with the code. Fix one thing the agent got wrong, or too detailed, by editing the Mermaid text directly. Keep the file: [[FluxMarkdown]] previews it.

## If you have extra time

- [ ] **~10 min** · Skim: [mermaid-cli](https://github.com/mermaid-js/mermaid-cli) (Mermaid project) — the command-line tool that the 2018 blip mentions. It turns Mermaid files into SVG, PNG or PDF, for places that can't render Mermaid. Try it on your Level 2 diagrams.

## Wrap-up

This plan covers it. To see where Mermaid renders, skim the [list of integrations](https://mermaid.js.org/ecosystem/integrations-community.html) that the 2023 blip links. The 2018 blip's links to specific plugins (Confluence, Visual Studio Code, Jekyll) are left out: they're outdated, and that list replaces them.

## Review the blip

- [ ] **~5 min** · Re-read [Mermaid](https://www.thoughtworks.com/radar/tools/mermaid) now that you know the topic.

## Related blips

- **[[Diagrams as code]]**: the technique that Mermaid is one of the main tools for.
- **[[D2]]**: another diagrams-as-code tool, which uses the same layout engine as Mermaid.
- **[[CALM]]**: supports diagrams as code, where CALM provides a model to validate against.
- **[[JSON Crack]]**: renders graphs from text too, but to explore data rather than to draw a specific diagram.
