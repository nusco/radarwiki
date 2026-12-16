- **Blip:** [Instructor](https://www.thoughtworks.com/radar/languages-and-frameworks/instructor)
- **Time:** ~55 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Structured output from LLMs]], including its exercise with Instructor and the talk by its author.

---

## Current state (late 2026)

Instructor is an open-source library, created by Jason Liu, for getting structured data out of LLMs: you describe the output as a Pydantic model, and it returns a validated Python object, retrying the call with the validation errors when the model gets it wrong. Its idea, "Pydantic is all you need", shaped how the field thinks about LLM outputs. It's one of the most widely used LLM libraries, now maintained under 567 Labs, with versions for TypeScript, Go, Ruby and other languages. Since the blip, model providers have added native structured outputs that guarantee valid JSON, which covers part of what Instructor does. Its value now lies in one consistent API across providers and local models, semantic validation and retries, and streaming of partial objects. Agent frameworks like [[Pydantic AI]] build on the same idea.

## Level 1 — What it is (~15 min)

Know what Instructor adds on top of native structured outputs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/instructor) (~1 min) — structured answers from nondeterministic LLMs, validation and retries.
- [ ] **~10 min** · Read: [Retry Logic with Tenacity](https://python.useinstructor.com/concepts/retrying/) (Instructor docs, ~4 min for the first sections) — how validation errors are fed back to the model, and when retrying stops.

## Level 2 — Beyond the basics (~35 min)

Use Instructor with a local model, and stream partial results.

- [ ] **~35 min** · **Do:** Take the script from the [[Structured output from LLMs]] exercise. Run it against a local model, following [Structured outputs with Ollama](https://python.useinstructor.com/integrations/ollama/) (Instructor docs), and compare how often validation fails and retries kick in with a small model. Then extract a longer list, such as all the action items in a meeting transcript, with [Partial streaming](https://python.useinstructor.com/concepts/partial/) (Instructor docs), and watch the object fill in. Done when you can say when you'd use Instructor instead of a provider's native structured output.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Instructor](https://www.thoughtworks.com/radar/languages-and-frameworks/instructor) now that you know the topic.

## Related blips

- **[[Structured output from LLMs]]**: the technique that Instructor helps implement.
