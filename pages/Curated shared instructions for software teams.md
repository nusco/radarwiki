- **Blip:** [Curated shared instructions for software teams](https://www.thoughtworks.com/radar/techniques/curated-shared-instructions-for-software-teams)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** November 2025 and April 2026
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an [[AGENTS-md|AGENTS.md]] is, and that your team uses coding agents.

---

## Current state (late 2026)

The Radar put this technique straight into Adopt in November 2025, and kept it there in April 2026 with a twist: the best place for a team's shared instructions is the service template that new repositories are scaffolded from. It isn't in the November 2026 Radar, which for an Adopt technique most likely means it's now a given. The conversation has moved on to the next layer up: how an organization shares instructions, skills and tools across teams, which is covered in [[Enterprise harness]].

## Level 1 — What it is (~15 min)

Tell a team's shared instructions apart from a developer's personal prompts, and see where your team stands.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/curated-shared-instructions-for-software-teams) (~3 min) — read both versions. November 2025 is about committing instruction files and sharing prompt libraries. April 2026 adds service templates as the way to distribute them.
- [ ] **~10 min** · **Do:** List where your team's AI instructions live today: personal prompt files, chat snippets, a wiki page, files committed to repositories. For each, note who can change it and whether anyone reviews the changes.

## Level 2 — Make instructions a team asset (~1 hour)

Turn a team's tacit standards into reviewed, versioned instructions, and ship them with every new repository.

- [ ] **~30 min** · Read: [Encoding Team Standards](https://martinfowler.com/articles/reduce-friction-ai/encoding-team-standards.html) (Rahul Garg, martinfowler.com, Mar 2026, ~11 min) — the case for treating AI instructions as infrastructure: versioned, reviewed, shared. Pay attention to how it surfaces tacit knowledge from senior engineers, and to "Calibration", on how much to encode.
- [ ] **~30 min** · **Do:** Pick one standard your team applies by habit but has never written down, like how errors are handled or what a good test looks like. Write it as an instruction for your coding agent, and open a pull request to add it to your team's shared instruction file. If your team scaffolds new services from a template repository, add it there too, so new repositories get it by default.

Anchoring agents to a live, compilable reference application, the other practice the April 2026 blip mentions, is covered in [[Anchoring coding agents to a reference application]].

## Wrap-up

This plan covers it. The practice is simple: the hard part is keeping the instructions current and short. Feeding what the team learns back into them is covered in [[Feedback flywheel]], and pruning them in [[Agent instruction bloat]].

## Review the blip

- [ ] **~5 min** · Re-read [Curated shared instructions for software teams](https://www.thoughtworks.com/radar/techniques/curated-shared-instructions-for-software-teams) now that you know the topic.

## Related blips

- **[[AGENTS-md|AGENTS.md]]**: the simplest way to share instructions with a team is to commit an AGENTS.md to the repository.
