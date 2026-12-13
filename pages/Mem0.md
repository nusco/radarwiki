- **Blip:** [Mem0](https://www.thoughtworks.com/radar/languages-and-frameworks/mem0)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you've built an LLM agent or chatbot in Python, and know what a vector store is.

---

## Current state (late 2026)

LLMs forget everything between conversations, and the naive fix, replaying the whole chat history, wastes tokens and doesn't scale. Memory layers extract what's worth remembering and bring back only what's relevant. Mem0, an open-source library with a hosted platform, does this for agents: it pulls salient facts and relationships out of conversations, stores them in a vector store and optionally a knowledge graph, and retrieves them when needed, which keeps context small while letting an agent personalize over time. The November 2025 Radar put it in Assess. Agent memory is still an open design space, with alternatives like Letta and Zep, and memory features built into frameworks and model providers. It isn't in the 2026 Radars.

## Level 1 — Agent memory (~20 min)

Know the kinds of memory an agent can have, and where Mem0 fits.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/mem0) (~1 min) — short-term and long-term memory, and the vector store with a knowledge graph.
- [ ] **~15 min** · Read: [Memory for agents](https://blog.langchain.com/memory-for-agents/) (Harrison Chase, LangChain, Oct 2024, ~5 min) — a short map of memory types for agents, borrowed from psychology, and the trade-offs of updating memory during or after a conversation.

## Level 2 — Give an agent memory (~40 min)

Add long-term memory to a chatbot, and inspect what it keeps.

- [ ] **~40 min** · **Do:** Follow the [Python SDK Quickstart](https://docs.mem0.ai/open-source/python-quickstart) (Mem0 docs) to add memory to a simple chatbot. Have two conversations that mention a few personal preferences, then start a third and check whether the bot uses them. List the stored memories, and compare them with what you said. Done when you can say what it chose to remember, what it got wrong, and how many tokens it saved over replaying the history.

## Wrap-up

This plan covers it for a generalist. The broader practice of deciding what goes into an agent's context is covered in [[Context engineering]].

## Review the blip

- [ ] **~5 min** · Re-read [Mem0](https://www.thoughtworks.com/radar/languages-and-frameworks/mem0) now that you know the topic.

## Related blips

- **[[Context engineering]]**: memory is one of the sources that context engineering curates for an agent.
