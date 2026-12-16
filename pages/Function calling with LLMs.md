- **Blip:** [Function calling with LLMs](https://www.thoughtworks.com/radar/techniques/function-calling-with-llms)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** October 2024
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've called an LLM through an API, and that you can write a little Python or TypeScript. The exercise needs an API key.

---

## Current state (late 2026)

Function calling, also called tool use, lets an LLM ask your code to run a function: you describe the available tools with names and JSON schemas, the model replies with a structured request to call one, your code runs it and sends back the result, and the model continues. OpenAI introduced it in June 2023, and every major model provider soon followed. It's the mechanism under almost everything agentic that came after: agents are function calling in a loop, the [[Model Context Protocol (MCP)]] standardizes how tools are offered to models, and [[Programmatic tool calling]] lets a model write code that calls tools instead of calling them one by one. So it's now less a technique you choose than a foundation you need to understand.

## Level 1 — What it is (~20 min)

Know the round trip between the model and your code.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/function-calling-with-llms) (~2 min) — what function calling adds to LLMs, and its place in RAG and agents.
- [ ] **~15 min** · Read: [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) (Claude docs, ~6 min) — the loop step by step: tool definitions, the model's tool call, your code's result, and the final answer. Other providers work the same way with different names.

## Level 2 — Build the loop by hand (~55 min)

Write the tool loop yourself, without a framework, to see what agents are made of.

- [ ] **~55 min** · **Do:** With the SDK of a model provider you use, define two tools: one that looks up something in a small dictionary you write (for example, product prices) and one that does arithmetic. Write the loop: send the user's question with the tool definitions, run any tool the model asks for, send back the result, and repeat until the model answers. Ask questions that need zero, one and two tool calls, and one that needs a tool you didn't provide. Done when you can explain every message in the conversation, and what the model did when it had no suitable tool.

## Wrap-up

This plan covers it. Where tools come from in practice is covered in [[Model Context Protocol (MCP)]], and the loop that turns tool calls into an agent in [[LLM-powered autonomous agents]].

The blip mentions Gorilla, a research model fine-tuned to generate API calls. I left it out: today's general models call tools reliably, so specialized models like it are mostly of historical interest.

## Review the blip

- [ ] **~5 min** · Re-read [Function calling with LLMs](https://www.thoughtworks.com/radar/techniques/function-calling-with-llms) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: function calling fits within RAG, for example to search a database or the web.
