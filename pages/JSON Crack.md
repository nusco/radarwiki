- **Blip:** [JSON Crack](https://www.thoughtworks.com/radar/tools/json-crack)
- **Time:** ~30 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

---

## Current state (late 2026)

JSON Crack is an open-source tool by Aykut Saraç, started in 2022, that turns structured data (JSON, YAML, TOML, XML, CSV) into an interactive graph you can pan, collapse and search. It comes as a web app and as a Visual Studio Code extension, which the Radar recommends because it keeps your data on your machine. Large files hit a node limit, and the tool points you to ToDiagram, its commercial sibling, for those. It's a small, stable utility that's still actively maintained.

## Level 1 — What it is (~10 min)

Know what JSON Crack does, and where to run it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/json-crack) (~1 min) — how it differs from diagrams-as-code tools, and the caution about online services.
- [ ] **~5 min** · Skim: [JSON Crack](https://github.com/AykutSarac/jsoncrack.com) (README) — the formats it supports, and the screenshots of its graphs.

## Level 2 — Use it (~20 min)

Explore an unfamiliar data file as a graph.

- [ ] **~20 min** · **Do:** Install the [JSON Crack extension](https://marketplace.visualstudio.com/items?itemName=AykutSarac.jsoncrack-vscode) (Visual Studio Marketplace) in VS Code. Open a large, nested JSON or YAML file you work with, such as an API response, a Kubernetes manifest or an OpenAPI spec, and visualize it. Collapse the branches you don't need, and search for a key. Done when you've found something in the data's structure that you hadn't noticed in the text, or decided that the text view is better for this file.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [JSON Crack](https://www.thoughtworks.com/radar/tools/json-crack) now that you know the topic.

## Related blips

- **[[Mermaid]]**: a text-to-diagram tool where the text is written to produce a specific picture, unlike JSON Crack.
- **[[Online services for formatting or parsing code]]**: the reason to prefer JSON Crack's VS Code extension over its web version for sensitive data.
