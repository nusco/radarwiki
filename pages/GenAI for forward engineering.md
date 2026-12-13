- **Blip:** [GenAI for forward engineering](https://www.thoughtworks.com/radar/techniques/genai-for-forward-engineering)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan builds on [[Using GenAI to understand legacy codebases]], and assumes that you know what [[Spec-driven development]] is.

---

## Current state (late 2026)

A common way to modernize a legacy system with AI is to translate its code into a new language, which tends to carry the old design over with it. Forward engineering adds a step in between: first have AI describe *what* the old system does, as a functional specification that deliberately leaves out *how*, then design and build the new system from that description. Thoughtworks teams used this in 2025 to rewrite legacy systems, including some where even the source code was missing. The November 2025 Radar put it in Assess, as spec-driven development applied to modernization. It isn't in the 2026 Radars.

## Level 1 — What it is (~10 min)

Explain why separating "what" from "how" helps a rewrite.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/genai-for-forward-engineering) (~2 min) — the reverse-engineering, design and forward-engineering loop, and why hiding the implementation for a while helps.

## Level 2 — A real case (~30 min)

See how a team reconstructed a specification from a legacy system.

- [ ] **~30 min** · Read: [From Black Box to Blueprint](https://martinfowler.com/articles/black-box-to-blueprint.html) (Thiyagu Palanisamy and others, martinfowler.com, Aug 2025, ~20 min in full, ~10 min for the approach) — a Thoughtworks team rebuilt the functional specification of a legacy system from its screens, binaries and data lineage, and validated it with its users. Read the approach and the lessons, and skim the details.

## Level 3 — Try it (~30 min)

Reverse-engineer one feature into a specification, and see what it reveals.

- [ ] **~30 min** · **Do:** Pick one feature of an old codebase you know, like how an order is priced. Ask your coding agent to describe what it does as a functional specification: inputs, outputs, business rules and edge cases, without mentioning classes or functions. Check the result against the code, and add what's missing. Then ask the agent to sketch a fresh design from the specification alone, and compare it with the existing one. Done when you've found at least one rule or edge case you hadn't noticed.

## Wrap-up

This plan covers it. Using AI just to understand a legacy system is covered in [[Using GenAI to understand legacy codebases]], and incremental migrations in [[AI for code migrations]].

## Review the blip

- [ ] **~5 min** · Re-read [GenAI for forward engineering](https://www.thoughtworks.com/radar/techniques/genai-for-forward-engineering) now that you know the topic.

## Related blips

- **[[Spec-driven development]]**: forward engineering applies the same spec-first idea to legacy modernization.
