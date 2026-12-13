- **Blip:** [On-device information retrieval](https://www.thoughtworks.com/radar/techniques/on-device-information-retrieval)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know how [[Retrieval-augmented generation (RAG)]] works, and that you can write Python.

---

## Current state (late 2026)

Retrieval for RAG usually runs in the cloud: an embedding API turns text into vectors, and a vector database searches them. Two releases made it practical to do all of it on a phone or a laptop instead: sqlite-vec (2024), an extension that adds vector search to SQLite, the database already embedded in most devices, and EmbeddingGemma (September 2025), Google's small embedding model built to run on-device. The November 2025 Radar put the combination in Assess, for applications where privacy, data sovereignty or latency matter, like local-first apps. Small embedding models trade some quality for size, so test them on your own data. It isn't in the 2026 Radars.

## Level 1 — The building blocks (~25 min)

Know what each piece does, and why both had to be small.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/on-device-information-retrieval) (~1 min) — the pairing of sqlite-vec and EmbeddingGemma, and the use cases.
- [ ] **~10 min** · Read: [Introducing EmbeddingGemma](https://developers.googleblog.com/en/introducing-embeddinggemma/) (Google Developers Blog, Sep 2025, ~5 min) — a 300-million-parameter embedding model for on-device use: what it's good at, and how it shrinks its vectors when space is tight.
- [ ] **~10 min** · Skim: [Introducing sqlite-vec v0.1.0](https://alexgarcia.xyz/blog/2024/sqlite-vec-stable-release/index.html) (Alex Garcia, 2024, ~10 min) — the author's announcement: vector search inside SQLite, with no server, on any platform. Skim the examples and the limitations.

## Level 2 — Build local search (~40 min)

Build a small RAG retrieval step that never leaves your machine.

- [ ] **~40 min** · **Do:** Following [sqlite-vec in Python](https://alexgarcia.xyz/sqlite-vec/python.html) (sqlite-vec docs), create a SQLite database with a vector table. Embed a few hundred short texts of your own, like notes or support answers, with EmbeddingGemma running locally (for example through Sentence Transformers or Ollama), and store them. Search with a few questions, and turn off your network to make sure it all still works. Done when you can say whether the results are good enough for your use, and how big the database and model are.

## Wrap-up

This plan covers it. Applications that keep data on the device by design are covered in [[Local-first application]].

## Review the blip

- [ ] **~5 min** · Re-read [On-device information retrieval](https://www.thoughtworks.com/radar/techniques/on-device-information-retrieval) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: the technique that on-device retrieval runs locally.
- **[[Local-first application]]**: applications that keep data on the user's device, where this technique fits best.
