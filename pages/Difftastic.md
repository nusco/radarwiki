- **Blip:** [Difftastic](https://www.thoughtworks.com/radar/tools/difftastic)
- **Time:** ~35 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you use Git, and that you review other people's changes.

---

## Current state (late 2026)

Difftastic is an open-source diff tool, written in Rust by Wilfred Hughes, that compares files by their syntax instead of line by line. It parses both versions with tree-sitter and shows what changed in the code's structure, so reformatting, reindented blocks and wrapped lines don't show up as changes, and real changes stand out. It supports dozens of languages and formats, and plugs into Git as an external diff tool. It's been developed since 2018. The Radar highlighted it in 2024 because reviewing large changes, increasingly written by AI assistants, has become a bigger part of developers' work. It only displays diffs: for merging by syntax, see [[Mergiraf]].

## Level 1 — What it is (~10 min)

Know what a structural diff shows that a line diff doesn't.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/difftastic) (~1 min) — syntax trees instead of lines, and why it matters for reviewing AI-generated code.
- [ ] **~5 min** · Read: [Introduction](https://difftastic.wilfred.me.uk/introduction.html) (Difftastic manual, ~2 min) — what it does, with an example, and its known limitations.

## Level 2 — Use it (~20 min)

Review real changes with a structural diff.

- [ ] **~20 min** · **Do:** Install Difftastic, and set it up with Git following [Git](https://difftastic.wilfred.me.uk/git.html) (Difftastic manual). In a repository of yours, find a commit that reformatted code or moved blocks around, and compare `git diff` with `git difftool` or `git -c diff.external=difft diff`. Done when you've found a change that's much clearer in Difftastic, and you've decided whether to make it your default diff.

## Wrap-up

This plan covers it. Merging, rather than viewing, by syntax tree is covered in [[Mergiraf]].

## Review the blip

- [ ] **~5 min** · Re-read [Difftastic](https://www.thoughtworks.com/radar/tools/difftastic) now that you know the topic.

## Related blips

- **[[Mergiraf]]**: applies the same syntax-tree approach to resolving merge conflicts.
- **[[Hunk]]**: a terminal diff viewer for reviewing coding agents' changes.
