- **Blip:** [SetFit](https://www.thoughtworks.com/radar/languages-and-frameworks/setfit)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what embeddings are, and that you can write a little Python. A free GPU, such as Google Colab's, makes the exercise faster.

---

## Current state (late 2026)

SetFit is an open-source framework from Hugging Face and Intel Labs, released in 2022, for training text classifiers with very few labeled examples, often 8 to 25 per class. It fine-tunes a small sentence-embedding model with contrastive learning, pulling examples of the same class together and pushing different classes apart, and then trains a simple classifier on top. The result is a small, fast model that classifies text without prompts or an LLM. LLMs can classify text out of the box, but SetFit models are far cheaper and faster to run at volume, and keep data in house. It's a stable, maintained library, a good companion to encoder models like [[ModernBERT]].

## Level 1 — What it is (~20 min)

Know how SetFit learns from so few examples.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/setfit) (~1 min) — sentence transformers for classification and intent, and contrastive learning with 25 examples or fewer.
- [ ] **~15 min** · Read: [SetFit: Efficient Few-Shot Learning Without Prompts](https://huggingface.co/blog/setfit) (Unso Eun Seo Jo, Lewis Tunstall, Luke Bates, Daniel Korat, Oren Pereg and Moshe Wasserblat, Hugging Face blog, Sep 2022, ~5 min) — the two training steps, and how it compares with much larger models on few examples.

## Level 2 — Train a classifier (~35 min)

Train a classifier from a handful of examples, and compare it with an LLM.

- [ ] **~35 min** · **Do:** Following the [Quickstart](https://huggingface.co/docs/setfit/quickstart) (Hugging Face docs), train a SetFit model on 8 to 16 examples per class for a task from your work, such as routing messages into three or four categories. Test it on 20 new examples, then ask an LLM to classify the same 20 with a prompt. Done when you can compare their accuracy, and the time each takes per message.

## Wrap-up

This plan covers it. Routing requests by intent with embeddings, without training, is covered in [[Semantic Router]].

## Review the blip

- [ ] **~5 min** · Re-read [SetFit](https://www.thoughtworks.com/radar/languages-and-frameworks/setfit) now that you know the topic.

## Related blips

- **[[ModernBERT]]**: another non-generative model family for classification, a newer base for the same kind of task.
- **[[Overenthusiastic LLM use]]**: SetFit is one of the cheaper alternatives to reaching for an LLM by default.
