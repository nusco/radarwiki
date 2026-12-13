- **Blip:** [Rhesis](https://www.thoughtworks.com/radar/platforms/rhesis)
- **Time:** ~50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you've built, or worked on, an application or agent that uses an LLM.

---

## Current state (late 2026)

Traditional tests assume that the same input gives the same output, but LLM applications fail in subtler ways: a jailbreak, a policy slip in the fifth turn of a conversation, an answer that's wrong only in some contexts. Rhesis, an open-source platform started in 2024, lets teams describe expected behavior in natural language, generate test scenarios from it (including adversarial ones), simulate multi-turn conversations, and evaluate the results, through a UI that domain experts can use and an SDK for engineers. The April 2026 Radar put it in Assess, with the usual caveats for this space: evaluations cost money, LLM judges have limits, and the platform only helps if requirements are clear. Rhesis now describes itself as a "collaboration layer" for teams building agents. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what a testing platform for LLM applications adds to a set of prompt evaluations.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/rhesis) (~1 min) — natural-language requirements, generated adversarial tests, conversation simulation, and the trade-offs.
- [ ] **~15 min** · Read: [Conversation Simulation](https://docs.rhesis.ai/docs/tests/conversation-simulation) (Rhesis docs, ~5 min) — the feature the blip highlights: a simulated user that pursues a goal over several turns, to find failures a single-prompt test can't.

## Level 2 — Plan your tests (~30 min)

Write the kind of behavior specification that Rhesis turns into tests.

- [ ] **~30 min** · **Do:** Pick an LLM-based application you know, like a support chatbot. Write five expected behaviors in plain language, including two things it must never do, like reveal another customer's data or promise a refund. For each, sketch one multi-turn conversation that tries to make it fail. If you want to go further, run those scenarios in Rhesis, following its [documentation](https://docs.rhesis.ai/docs). Done when you can say which of your behaviors a single-prompt evaluation would miss.

## Wrap-up

This plan covers it for a generalist. The metrics Rhesis uses come from frameworks like [[DeepEval]], and grading with a model is covered in [[LLM as a judge]].

## Review the blip

- [ ] **~5 min** · Re-read [Rhesis](https://www.thoughtworks.com/radar/platforms/rhesis) now that you know the topic.

## Related blips

- **[[DeepEval]]**: an evaluation framework whose metrics Rhesis can use.
- **[[LLM as a judge]]**: the grading approach behind most of Rhesis's evaluations, with its known limits.
