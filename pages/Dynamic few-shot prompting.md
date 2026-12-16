- **Blip:** [Dynamic few-shot prompting](https://www.thoughtworks.com/radar/techniques/dynamic-few-shot-prompting)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** October 2024
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Prompt engineering]], which covers few-shot prompting, and on the embeddings in [[Retrieval-augmented generation (RAG)]]. The exercise needs an LLM API key and an embeddings API.

---

## Current state (late 2026)

Few-shot prompting shows the model a few examples of the task in the prompt. Dynamic few-shot prompting picks those examples for each request: it keeps a larger pool of examples with their embeddings, and puts in the prompt only the ones most similar to the current input, found by nearest-neighbor search. That gives the model the most relevant guidance while keeping the prompt short. It's RAG applied to examples rather than documents, and it's used in tools like Vanna, which turns questions into SQL by retrieving similar past queries. With longer context windows and stronger models, few-shot examples matter less for many tasks, and they can even hurt reasoning models. They still help for narrow, domain-specific tasks like classification or text-to-SQL, where examples of your own data teach the model what words alone can't.

## Level 1 — What it is (~25 min)

Know how dynamic example selection works, and why it beats a fixed set of examples.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/dynamic-few-shot-prompting) (~1 min) — nearest-neighbor selection, shorter prompts, and the libraries that use it.
- [ ] **~20 min** · Read: [Dynamic Few-Shot Prompting: Overcoming Context Limit for ChatGPT Text Classification](https://medium.com/@iryna230520/dynamic-few-shot-prompting-overcoming-context-limit-for-chatgpt-text-classification-2f70c3bd86f9) (Iryna Kondrashchenko, Medium, Jun 2023, 6 min) — the article that the blip links, by the author of scikit-llm. It explains the idea on a text classification task, with a simple implementation.

## Level 2 — Try it (~35 min)

Compare static and dynamic few-shot prompts on a classification task.

- [ ] **~35 min** · **Do:** Collect about 50 labeled examples for a classification task from your work, such as support tickets by category or commit messages by type, and compute their embeddings. Write a prompt with three fixed examples, and a version that picks the three examples closest to each input. Run both on 15 new inputs. Done when you can compare their accuracy, and say whether the dynamic version is worth the extra moving parts for this task.

## Wrap-up

This plan covers it.

The blip also mentions Vanna, an open-source text-to-SQL tool that uses this technique. I left it out: it's one application among many, and the exercise shows the technique itself.

## Review the blip

- [ ] **~5 min** · Re-read [Dynamic few-shot prompting](https://www.thoughtworks.com/radar/techniques/dynamic-few-shot-prompting) now that you know the topic.

## Related blips

- **[[Prompt engineering]]**: covers few-shot prompting, the technique that dynamic few-shot prompting builds on.
- **[[Retrieval-augmented generation (RAG)]]**: uses the same embedding-based retrieval, for documents instead of examples.
