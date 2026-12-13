- **Blip:** [AI for code migrations](https://www.thoughtworks.com/radar/techniques/ai-for-code-migrations)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use a coding agent, and that you've done a framework or dependency upgrade by hand.

---

## Current state (late 2026)

Framework upgrades, language migrations and API changes eat months of engineering time. Deterministic tools like OpenRewrite automate the mechanical part with rules, but stall on the cases nobody wrote a rule for. In 2025, teams started combining the two: deterministic tools for what they can do, and coding agents for the rest, in small steps that are checked by the compiler and the tests. Google described doing this at huge scale for internal migrations, and a Thoughtworks team tried it on a .NET upgrade, with mixed results on time saved but clearly less toil. The November 2025 Radar put it in Trial. It isn't in the 2026 Radars, but agents have only gotten better at this kind of work since.

## Level 1 — What it is (~25 min)

Explain why a hybrid of rules and agents beats either alone.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/ai-for-code-migrations) (~1 min) — the hybrid approach, and the advice to break the work into small, verifiable steps.
- [ ] **~20 min** · Read: [Automating framework upgrades: Can a combination of AI and traditional tooling help?](https://www.thoughtworks.com/insights/blog/generative-ai/automating-framework-upgrades-can-combination-of-AI-and-traditional-tooling-help) (Gabriel Sadaka, Thoughtworks, Aug 2025, ~5 min) — the experiment behind the blip: what worked, what didn't, and why AI alone meandered.

## Level 2 — At scale, and on your code (~40 min)

See how a large organization runs AI migrations, and try a small one yourself.

- [ ] **~10 min** · Read: [Google reports halving code migration time with AI help](https://www.theregister.com/2025/01/16/google_ai_code_migration/) (Thomas Claburn, The Register, Jan 2025, ~6 min) — a summary of Google's paper on AI-assisted migrations, including the int32-to-int64 change the blip mentions. Note how much was still done by people and by deterministic tools.
- [ ] **~30 min** · **Do:** Pick a small upgrade that's overdue in a project of yours, like a major version of a library. Run any automated migration tool that exists for it first. Then ask your coding agent to fix what's left, one compiler error or failing test at a time, and commit after each green step. Done when the upgrade builds and the tests pass, and you can say which steps the agent saved you, and which it made harder.

## Wrap-up

This plan covers it. Rule-based refactoring at scale is covered in [[OpenRewrite]], and understanding a legacy codebase before changing it in [[Using GenAI to understand legacy codebases]]. For the details of Google's approach, read the paper [How is Google using AI for internal code migrations?](https://arxiv.org/abs/2501.06972) (Stoyan Nikolov and others, Google, Jan 2025).

## Review the blip

- [ ] **~5 min** · Re-read [AI for code migrations](https://www.thoughtworks.com/radar/techniques/ai-for-code-migrations) now that you know the topic.

## Related blips

- **[[OpenRewrite]]**: the deterministic, rule-based refactoring tool that the hybrid approach combines with AI.
