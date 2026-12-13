- **Blip:** [AG-UI Protocol](https://www.thoughtworks.com/radar/platforms/ag-ui-protocol)
- **Time:** ~1 hour
- **Radar edition:** November 2025 and April 2026
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an agent is, and the basics of [[Model Context Protocol (MCP)]].

---

## Current state (late 2026)

AG-UI (Agent-User Interaction protocol) came out in 2025, closely tied to the CopilotKit frontend framework, as an open, event-based protocol between an agent backend and a user interface: the agent streams events, like text, tool calls and state changes, and the frontend renders them. Frameworks such as LangGraph and Pydantic AI support it. The Radar put it in Assess in November 2025 and in Trial in April 2026, but with a caveat: a competing approach was growing fast, where MCP servers ship their own UI components, as in [[MCP Apps]]. That makes a separate UI protocol less necessary for some uses. AG-UI isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Explain where AG-UI sits between the agent and the user, and how it differs from MCP.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/ag-ui-protocol) (~3 min for both versions) — read November 2025 for what it is, then April 2026 for the shift toward UI inside MCP.
- [ ] **~20 min** · Read: [AG-UI Overview](https://docs.ag-ui.com/introduction) (AG-UI docs, ~7 min for the first sections) — how AG-UI relates to MCP (agent to tools) and A2A (agent to agent), and the kinds of events it standardizes. Skip the long lists of integrations.

## Level 2 — See it in action (~35 min)

Watch an agent and a frontend talk through AG-UI events, and compare the two approaches.

- [ ] **~35 min** · **Do:** Open the [AG-UI Dojo](https://dojo.ag-ui.com/), a gallery of working examples, and try two features, such as shared state and generative UI. Look at the events that flow between the agent and the interface. Then, for an agent-based feature you know or can imagine, decide whether you'd build its UI with AG-UI in your own frontend, or ship it inside an MCP server as an MCP App. Write one reason for each side.

## Wrap-up

This plan covers it. The competing approach is covered in [[MCP Apps]], and the related idea of small UIs packaged as single files in [[HTML Tools]].

## Review the blip

- [ ] **~5 min** · Re-read [AG-UI Protocol](https://www.thoughtworks.com/radar/platforms/ag-ui-protocol) now that you know the topic.

## Related blips

- **[[Model Context Protocol (MCP)]]**: AG-UI deliberately sits outside MCP, between the frontend and the agent backend.
- **[[HTML Tools]]**: packaging UI in a single file is part of the trend that makes a separate UI protocol less necessary.
- **[[MCP Apps]]**: UI components served by MCP servers themselves, the approach that challenges AG-UI's role.
