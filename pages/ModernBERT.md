- **Blip:** [ModernBERT](https://www.thoughtworks.com/radar/tools/modernbert)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you can run Python and a Jupyter notebook, and that you know what fine-tuning a model means. A free GPU, such as Google Colab's, makes the exercise faster.

---

## Current state (late 2026)

BERT (Google, 2018) is an "encoder-only" transformer: instead of generating text, it turns text into representations that are good for classification, search and entity extraction. It and its descendants still power a huge share of production NLP, because they're small, fast and cheap. ModernBERT, released in December 2024 by Answer.AI and LightOn, rebuilt BERT with six years of improvements from LLM research: a context of 8,192 tokens instead of 512, training on 2 trillion tokens including code, and faster attention. It quickly became a new default base model for encoder tasks, and a family grew around it, such as the multilingual mmBERT. The blip's point still holds: for many NLP tasks, a fine-tuned encoder beats prompting a big generative model on cost and speed.

## Level 1 — What it is (~30 min)

Know what encoder models are for, and what ModernBERT improved.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/modernbert) (~1 min) — a drop-in replacement for BERT, and the advice to consider it before a generative model.
- [ ] **~25 min** · Read: [Finally, a Replacement for BERT: Introducing ModernBERT](https://huggingface.co/blog/modernbert) (Benjamin Warner, Antoine Chaffin, Benjamin Clavié et al., Hugging Face blog, Dec 2024, ~8 min for these sections) — the announcement by its authors. Read the TL;DR and the three sections of the introduction ("Introduction", "Decoder-only models", "Encoder-only models"), and skim "Performance". The rest goes deep into architecture and training.

## Level 2 — Fine-tune it (~1 hour)

Fine-tune ModernBERT for a classification task, and compare it with an LLM.

- [ ] **~1 hour** · **Do:** Run the notebook [Fine-tune ModernBERT on GLUE](https://github.com/AnswerDotAI/ModernBERT/blob/main/examples/finetune_modernbert_on_glue.ipynb) (ModernBERT's examples) on one of its smaller tasks, such as sentiment classification. Then take ten test sentences and classify them with your fine-tuned model and with an LLM through a prompt. Done when you can compare the two on accuracy, speed and cost per thousand sentences, and say which you'd deploy.

## Wrap-up

This plan covers it for a generalist. Encoders also power semantic search through embedding models, many of which are now built on ModernBERT.

## Review the blip

- [ ] **~5 min** · Re-read [ModernBERT](https://www.thoughtworks.com/radar/tools/modernbert) now that you know the topic.

## Related blips

- **[[BERT]]**: the model that ModernBERT replaces, with longer context and better performance.
- **[[Overenthusiastic LLM use]]**: ModernBERT is an alternative to defaulting to a general-purpose generative model.
