- **Blip:** [On-device LLM inference](https://www.thoughtworks.com/radar/techniques/on-device-llm-inference)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** October 2024
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what an LLM is, and that you can write a little JavaScript. The exercise needs a recent desktop browser with WebGPU, such as Chrome.

---

## Current state (late 2026)

Running language models on the user's device, in a browser, on a phone or on a laptop, keeps data private, works offline, responds without network delay and costs nothing per request. It became practical in 2024, as small models got better and runtimes matured: Transformers.js and WebLLM run models in the browser with WebGPU, Apple's MLX runs them on Mac hardware, and mobile frameworks run them on phones. Since then, the platforms themselves have stepped in. Chrome ships a built-in model with APIs that web pages can call, Apple and Google expose on-device models to app developers, and Apple's [[Apple Core AI]] (2026) runs custom models natively on its devices. On-device models are still much weaker than cloud ones, so they fit narrow tasks like summarizing, classifying or extracting, rather than open-ended reasoning.

## Level 1 — What it is (~20 min)

Know the options for running models on the device, and their trade-offs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/on-device-llm-inference) (~1 min) — the benefits, and the tools: MLX, Transformers.js and Chatty.
- [ ] **~15 min** · Read: [Built-in AI](https://developer.chrome.com/docs/ai/built-in) (Chrome for Developers, ~4 min) — how a browser can ship a model for every web page to use, and the task-specific APIs built on it. Compare this with downloading your own model, as Transformers.js does.

## Level 2 — Run a model in the browser (~40 min)

Run an LLM entirely on your machine, and feel its limits.

- [ ] **~40 min** · **Do:** Open [WebLLM Chat](https://chat.webllm.ai/), which runs open models in your browser with WebGPU, with nothing sent to a server. Load a small model and watch how long the download and the first answer take. Turn off your network, and keep chatting. Give it three tasks from your work: a summary, an extraction of fields from a text, and a reasoning question. Done when you can say which tasks a small on-device model handles well enough, and what the first-load cost would mean for your users.

## Wrap-up

This plan covers it for a generalist. To build with it, start from [Transformers.js](https://huggingface.co/docs/transformers.js/index) (Hugging Face docs) for the web, or the platform frameworks for mobile, such as [[Apple Core AI]].

The blip mentions Chatty, a chat interface for in-browser models. I used WebLLM Chat instead, from the team behind the WebLLM engine, which does the same.

## Review the blip

- [ ] **~5 min** · Re-read [On-device LLM inference](https://www.thoughtworks.com/radar/techniques/on-device-llm-inference) now that you know the topic.

## Related blips

- **[[MLX]]**: an open-source framework for efficient machine learning on Apple silicon, highlighted earlier by the Radar.
