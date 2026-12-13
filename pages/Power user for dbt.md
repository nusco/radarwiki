- **Blip:** [Power user for dbt](https://www.thoughtworks.com/radar/tools/power-user-for-dbt)
- **Time:** ~40 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you work with [[dbt]]. A short plan: it's an editor extension, best learned by using it.

---

## Current state (late 2026)

dbt projects are mostly SQL files with templates, and developers used to jump between the editor, the command line and the dbt docs site to check queries or follow lineage. Power User for dbt, a free VS Code extension from the company Altimate, brings that into the editor: autocompletion for models and columns, previews of query results, and model and column lineage. It works with both dbt Core and dbt Cloud, and has added AI features like generated documentation. The November 2025 Radar put it in Assess, after teams reported fewer pipeline errors and a better developer experience. It isn't in the 2026 Radars.

## Level 1 — What it is (~10 min)

Know what the extension adds to editing a dbt project.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/power-user-for-dbt) (~1 min) — autocompletion, query results and lineage inside VS Code.
- [ ] **~5 min** · Skim: [Power User for dbt](https://marketplace.visualstudio.com/items?itemName=innoverio.vscode-dbt-power-user) (VS Code Marketplace) — the feature list and setup notes.

## Level 2 — Use it on a project (~30 min)

Work on a dbt model with the extension, and see what it changes.

- [ ] **~30 min** · **Do:** Install the extension and open a dbt project you know, or dbt's example project. Preview a model's results without leaving the editor, follow the column lineage of one field back to its sources, and change a model while watching autocompletion and errors. Done when you can say which of your usual steps outside the editor it replaced.

## Wrap-up

This plan covers it. The extension's AI features are optional, so check what data they send before turning them on in your organization.

## Review the blip

- [ ] **~5 min** · Re-read [Power user for dbt](https://www.thoughtworks.com/radar/tools/power-user-for-dbt) now that you know the topic.

## Related blips

- **[[dbt]]**: the data transformation tool that the extension makes easier to work with.
