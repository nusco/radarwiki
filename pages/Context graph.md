- **Blip:** [Context graph](https://www.thoughtworks.com/radar/techniques/context-graph)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a knowledge graph is, and the basics of how AI agents use context.

---

## Current state (late 2026)

The term took off in December 2025, with an essay by the venture capital firm Foundation Capital arguing that the next big enterprise platforms would capture *why* decisions are made, not just *what* happened. Within weeks, many vendors were selling "context graphs". The idea itself is older: knowledge graphs, decision logs and temporal graph databases have existed for decades, and critics point out that capturing decisions faithfully is the hard part, not storing them. The April 2026 Radar put it in Assess. It isn't in the November 2026 Radar, and it's still more a concept than an established practice.

## Level 1 — What it is (~35 min)

Explain what a context graph adds to a system of record, and why agents need it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/context-graph) (~2 min) — the discount example, and how a context graph differs from [[GraphRAG]]: every edge has a time of validity, so old facts are invalidated rather than overwritten.
- [ ] **~30 min** · Read: [AI's trillion-dollar opportunity: Context graphs](https://foundationcapital.com/ideas/context-graphs-ais-trillion-dollar-opportunity) (Jaya Gupta and Ashu Garg, Foundation Capital, Dec 2025, ~10 min for the first half) — the essay that coined the trend. Read until the argument about *decision traces* is clear: the policies, exceptions, approvals and precedents behind a decision. The second half is about which startups will win, which you can skip. Remember it's written by investors.

## Level 2 — A skeptical view (~35 min)

Separate what's new about context graphs from what isn't, and where they're hard.

- [ ] **~35 min** · Read: [Context Graphs Are A Convergence, Not An Invention](https://www.forrester.com/blogs/context-graphs-are-a-convergence-not-an-invention/) (Charles Betz, Forrester, Apr 2026, ~11 min) — an analyst's answer to the essay: the pieces have existed for decades, and the hard problems are fidelity and governance. Who owns the graph, and how do you know a captured decision trace is true?

## Level 3 — Model a decision (~20 min)

Try the modeling on a real decision.

- [ ] **~20 min** · **Do:** Pick a decision from your work that an agent might have to make, like approving an exception to a policy. Sketch it as a graph on paper: the decision, the policy it applied, the exception granted and who approved it, the precedents it relied on, and the evidence. Mark which nodes and edges have a validity period. Then note where that information lives today (tickets, chat threads, people's heads), and how hard it would be to capture.

## If you have extra time

- [ ] **~15 min** · Skim: [Understanding Context Graphs](https://trustgraph.ai/guides/key-concepts/context-graphs/) (TrustGraph) — linked by the blip. A vendor's guide to the concept, with more on how a context graph is structured for AI consumption.

## Wrap-up

This plan covers the concept. It's young, and most material about it is written by people who sell it. For a concrete building block, look at temporal knowledge graphs for agent memory, such as [[Graphiti]].

## Review the blip

- [ ] **~5 min** · Re-read [Context graph](https://www.thoughtworks.com/radar/techniques/context-graph) now that you know the topic.

## Related blips

- **[[GraphRAG]]**: builds a graph from a static set of documents, while a context graph tracks decisions and keeps every fact's validity over time.
