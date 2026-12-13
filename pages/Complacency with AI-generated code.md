- **Blip:** [Complacency with AI-generated code](https://www.thoughtworks.com/radar/techniques/complacency-with-ai-generated-code)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** October 2024 to November 2025 (three editions)
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use an AI coding assistant or agent.

---

## Current state (late 2026)

After a few good experiences with an AI assistant, it's tempting to review its code less carefully. The Radar has warned against this complacency in three editions in a row, from October 2024 to November 2025, each time with more evidence: GitClear's analysis of commit histories showed more duplicated code and less refactoring, and a Microsoft study found that confidence in AI goes with less critical thinking. Coding agents made it worse, by producing larger changes that are harder to review. The Radar's answer isn't to stop using AI, but to reinforce quality practices like TDD and static analysis inside the AI workflow. The blip isn't in the 2026 Radars, but newer blips like [[Codebase cognitive debt]] pick up the same worry.

## Level 1 — What it is (~10 min)

Know the warning signs, and how the Radar's concern evolved.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/complacency-with-ai-generated-code) (~5 min for all versions) — read all three. The October 2024 version names the biases (automation bias, sunk cost, anchoring, review fatigue), and the later ones add the evidence and coding agents.

## Level 2 — The evidence, and an experienced view (~45 min)

See what the data shows, and where AI help tends to fall short.

- [ ] **~10 min** · Read: [AI Copilot Code Quality: 2025 Data Suggests 4x Growth in Code Clones](https://www.gitclear.com/ai_assistant_code_quality_2025_research) (GitClear, 2025, ~3 min) — the summary of the commit-history research the blip cites. GitClear sells code analysis, so read the findings as one source, not the final word.
- [ ] **~35 min** · Read: [The 70% problem: Hard truths about AI-assisted coding](https://addyo.substack.com/p/the-70-problem-hard-truths-about) (Addy Osmani, Dec 2024, ~10 min) — an experienced engineer on why AI gets you most of the way quickly, and why the last 30% (edge cases, maintainability, understanding) is where non-experts get stuck and experts quietly fix things.

## Level 3 — Check your own habits (~25 min)

Notice complacency in your own work, and set up a guard against it.

- [ ] **~25 min** · **Do:** Take the last five changes you made with AI help. For each, ask: did I read every line, did I understand why it works, did I check the tests it wrote? Mark where you skimmed. Then pick one guard to add to your workflow, like requiring a failing test before the agent writes code, or a static analysis check before each commit. Done when the guard is in place.

## Wrap-up

This plan covers it. One practical guard is covered in [[Feedback sensors for coding agents]], and the team-level version of the problem in [[Codebase cognitive debt]]. For a framework on when to trust an assistant, Birgitta Böckeler's [How to tackle unreliability of coding assistants](https://martinfowler.com/articles/exploring-gen-ai/08-how-to-tackle-unreliability.html) (Nov 2023), linked from the 2024 blip, is still useful.

## Review the blip

- [ ] **~5 min** · Re-read [Complacency with AI-generated code](https://www.thoughtworks.com/radar/techniques/complacency-with-ai-generated-code) now that you know the topic.

## Related blips

- **[[Curated shared instructions for software teams]]**: the blip recommends embedding quality practices into the team's shared AI instructions.
