- **Blip:** [GraphQL as data access pattern for LLMs](https://www.thoughtworks.com/radar/techniques/graphql-as-data-access-pattern-for-llms)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the basics of GraphQL (if not, start with [Learn](https://graphql.org/learn/) on graphql.org), and what [[Model Context Protocol (MCP)]] is.

---

## Current state (late 2026)

Agents that answer questions about a company's data need a way in. Direct SQL access is risky, and REST APIs tend to return too much, or need a new endpoint for every question. In 2025 GraphQL found a new audience: its typed schema tells a model which entities and relationships exist, and a query fetches exactly the fields needed, which saves tokens. Vendors like Apollo built MCP servers that expose GraphQL APIs to agents. The November 2025 Radar put the pattern in Assess, with caveats: it only works with well-designed schemas, large schemas eat context, and GraphQL's usual problems (abuse, caching, versioning) still apply. It isn't in the 2026 Radars.

## Level 1 — What it is (~10 min)

Explain why a GraphQL schema suits an LLM, and where it doesn't.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/graphql-as-data-access-pattern-for-llms) (~2 min) — the middle ground between REST and SQL, and the warnings.
- [ ] **~5 min** · Read: [GraphQL: Supercharging AI](https://graphql.org/blog/2025-07-03-graphql-supercharging-ai/) (Stephen Spalding, GraphQL Foundation blog, Jul 2025, ~2 min) — the case for GraphQL's typed, introspectable contract as context for AI systems.

## Level 2 — The context problem (~20 min)

See how a big schema can flood the context, and how tools work around it.

- [ ] **~20 min** · Read: [Smart Schema Discovery](https://www.apollographql.com/blog/apollo-mcp-server/smart-schema-discovery-how-apollo-mcp-server-maximizes-ai-context-efficiency) (Apollo GraphQL blog, 2025, ~9 min) — why sending a whole schema to a model wastes context, and how an MCP server can let the agent search the schema instead. It's from a vendor selling the server, so read it for the problem and the technique.

## Level 3 — Try it (~35 min)

Let an agent query data through GraphQL, and compare it with a REST API.

- [ ] **~35 min** · **Do:** Take a GraphQL API you have access to, or a public one like the GitHub GraphQL API. Expose it to your coding agent, through an MCP server or a simple tool that runs queries. Ask three questions that need related data, like "which of my open pull requests have failing checks?". Look at the queries the agent writes and the tokens they use, then answer one of the questions through a REST API instead. Done when you can say what the schema made easier, and what it made harder.

## Wrap-up

This plan covers it. Deciding what data an agent needs, and how much, is the broader subject of [[Context engineering]].

## Review the blip

- [ ] **~5 min** · Re-read [GraphQL as data access pattern for LLMs](https://www.thoughtworks.com/radar/techniques/graphql-as-data-access-pattern-for-llms) now that you know the topic.

## Related blips

- **[[Context engineering]]**: GraphQL lets a model fetch only the data it needs, a way to keep its context relevant.
- **[[GraphQL for data products]]**: an earlier use of GraphQL as a uniform way to access data products.
