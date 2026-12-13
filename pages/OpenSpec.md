- **Blip:** [OpenSpec](https://www.thoughtworks.com/radar/tools/openspec)
- **Time:** ~50 minutes
- **Radar edition:** April 2026 and November 2026
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what [[Spec-driven development]] is.

---

## Current state (late 2026)

Spec-driven development (SDD) became a trend in 2025: instead of prompting an agent directly, you agree on a written spec first, then let the agent implement it. Tools appeared fast, such as GitHub Spec Kit, Amazon's Kiro and BMAD, and critics noticed that they produce a lot of Markdown to review. OpenSpec is a lightweight, tool-agnostic alternative. Each change is a small set of "deltas" against a persistent spec, which makes it a better fit for existing codebases. It moved from *Assess* to *Trial* in November 2026, after several Thoughtworks teams used it successfully. It's evolving fast, and its docs don't always agree on command names.

## Level 1 — What OpenSpec is (~5 min)

Know what sets OpenSpec apart from other spec-driven tools.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/openspec) (~2 min) — read both versions. Note what sets OpenSpec apart (deltas against a spec that stays current) and the usual warning about documentation sprawl.

The three levels of spec-driven development (spec-first, spec-anchored, spec-as-source) are covered in [[Spec-driven development]]. OpenSpec is spec-anchored.

## Level 2 — Use OpenSpec (~45 min)

Make one change to an existing codebase with OpenSpec's propose, apply and archive cycle.

- [ ] **~10 min** · Skim: [OpenSpec concepts](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md) (OpenSpec docs, ~13 min) — read "Specs", "Changes" and "Delta specs" (added, modified, removed requirements). Check the README for the current command names, because this page uses older ones.
- [ ] **~35 min** · **Do:** Install OpenSpec from the [README](https://github.com/Fission-AI/OpenSpec) in an existing project, and make a small change with it: propose it, review the delta spec, apply it, and archive it. Then look at what's left in the repository. Was the spec worth reviewing, compared with reviewing the code? Note that OpenSpec sends telemetry by default, and the README explains how to opt out.

## Wrap-up

This plan covers OpenSpec. The heavier alternative has its own plan, [[GitHub Spec Kit]].

## Review the blip

- [ ] **~5 min** · Re-read [OpenSpec](https://www.thoughtworks.com/radar/tools/openspec) now that you know the topic.

## Related blips

- **[[AI-driven documentation sprawl]]**: OpenSpec generates Markdown specs, which need discipline to keep current.
- **[[Spec-driven development]]**: the technique OpenSpec implements.
- **[[GitHub Spec Kit]]**: a better-known spec-driven development tool, more suited to greenfield projects.
