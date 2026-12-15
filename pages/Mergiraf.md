- **Blip:** [Mergiraf](https://www.thoughtworks.com/radar/tools/mergiraf)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've resolved Git merge conflicts.

---

## Current state (late 2026)

Git merges files line by line, so two changes to the same line, or to neighboring lines, become a conflict even when they don't really clash, such as two people adding different imports in the same spot. Mergiraf is an open-source tool, written in Rust, hosted on Codeberg and released in late 2024, that merges by syntax tree instead: it parses the three versions of a file with tree-sitter, and reconciles changes that touch different parts of the code. It supports many languages and formats, and plugs into Git as a merge driver. The Radar's reason to look at it is timely: AI-assisted coding produces bigger change sets, and more conflicts. [[Jujutsu]] can use it too.

## Level 1 — What it is (~20 min)

Know which conflicts a syntax-aware merge can solve, and which it can't.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/mergiraf) (~1 min) — why merges are getting harder, and how Mergiraf works with Git.
- [ ] **~15 min** · Read: [Conflicts solved, limitations](https://mergiraf.org/conflicts.html) (Mergiraf docs, ~5 min) — side-by-side examples of the conflicts that Mergiraf resolves, and of the ones it leaves to you.

## Level 2 — Use it (~30 min)

Set Mergiraf up with Git, and see it resolve a conflict.

- [ ] **~30 min** · **Do:** Install Mergiraf and configure it as a Git merge driver, following [Usage](https://mergiraf.org/usage.html) (Mergiraf docs). In a test repository, create two branches that edit the same function in different ways, such as one that adds a parameter and one that adds a line to the body, or that both add an import at the end of the same list. Merge them with and without Mergiraf. Done when you've seen a conflict that Git reports and Mergiraf resolves, and you've checked that its result is correct.

## Wrap-up

This plan covers it. The deeper fix for painful merges, as the blip says, is continuous integration in its original sense: merging to a shared mainline at least daily.

## Review the blip

- [ ] **~5 min** · Re-read [Mergiraf](https://www.thoughtworks.com/radar/tools/mergiraf) now that you know the topic.

## Related blips

- **[[Long-lived branches with Gitflow]]**: one of the causes of the merge pain that Mergiraf tries to relieve.
