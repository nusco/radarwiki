- **Blip:** [Replacing pair programming with AI](https://www.thoughtworks.com/radar/techniques/replacing-pair-programming-with-ai)
- **Time:** ~1 hour
- **Radar edition:** October 2024 and April 2025
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-14
- **Status:** #undone

This plan assumes that you use an AI coding assistant or agent, and that you know what pair programming is, even if you don't practice it.

---

## Current state (late 2026)

GitHub Copilot launched in 2021 as "your AI pair programmer", and the idea stuck: if an AI can sit next to you, why pair with a person? Thoughtworks, where pair programming is a default practice, put the idea on *Hold* (currently Caution) twice. Its argument: pairing is a team practice, and an assistant only helps the individual. With coding agents, the question came back with a twist: today the developer often plays the navigator, and the agent drives. The blip isn't in the 2026 Radars, but its argument still holds: an agent doesn't share knowledge across the team, keep work in progress low, or own the code with you.

## Level 1 — What it is (~15 min)

Know why the Radar advises against seeing an assistant as a pair.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/replacing-pair-programming-with-ai) (~2 min) — the two versions are almost identical, so read the April 2025 one. Note the two lists: what an assistant can do for you, and the team benefits it can't give.
- [ ] **~10 min** · Read: [Coding assistants do not replace pair programming](https://martinfowler.com/articles/exploring-gen-ai/05-not-your-pair-programmer.html) (Birgitta Böckeler, martinfowler.com, Aug 2023, ~3 min) — the memo the blip links to. Note which of pairing's goals an assistant helps with, and which it can't touch.

## Level 2 — What pairing gives a team (~25 min)

Know what's at stake when a team stops pairing.

- [ ] **~25 min** · Read: [On Pair Programming](https://martinfowler.com/articles/on-pair-programming.html) (Birgitta Böckeler and Nina Siessegger, martinfowler.com, Jan 2020, ~8 min for this section) — the long guide that the blip links to. Read only the "Benefits" section, from knowledge sharing to fast onboarding: it's the list of what an AI pair can't give you.

## Level 3 — Judge your own setup (~20 min)

Decide what your team would lose, or has lost, by pairing with AI instead of each other.

- [ ] **~20 min** · **Do:** Read [Agentic development is the pair-programming model I actually wanted](https://world.hey.com/johnnybutler/agentic-development-is-the-pair-programming-model-i-actually-wanted-dc1dff65) (Johnny Butler, Mar 2026, ~2 min), a developer who finds an agent a better pair than a person. Answer it with the benefits from Level 2: which ones does he get, and which does he lose? Then look at your own team. For each benefit, write down whether it comes from pairing, from something else (like code review or mob sessions), or from nothing. Done when you've named one benefit your team is missing, and one way to get it back.

## Wrap-up

This plan covers it. The wider risk of trusting an assistant too much is covered in [[Complacency with AI-generated code]].

## Review the blip

- [ ] **~5 min** · Re-read [Replacing pair programming with AI](https://www.thoughtworks.com/radar/techniques/replacing-pair-programming-with-ai) now that you know the topic.

## Related blips

- **[[GitHub Copilot]]**: it calls itself "your AI pair programmer", the framing the blip pushes back against.
