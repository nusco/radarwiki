- **Blip:** [Redactive](https://www.thoughtworks.com/radar/tools/redactive)
- **Time:** ~30 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know how [[Retrieval-augmented generation (RAG)]] works.

---

## Current state (late 2026)

Redactive was an Australian startup, founded by former Atlassian engineers, that prepared an organization's documents for AI assistants: it indexed content platforms like Confluence and served each user only the live data that the source system allowed them to see. In October 2025, RecordPoint, an Australian data governance company, [acquired it](https://www.recordpoint.com/news/recordpoint-acquires-redactive), and the redactive.ai site now redirects to RecordPoint's "Permissions Assurance" product. So Redactive as a standalone product is gone. The problem it addressed is still central: an AI assistant must never surface a document that the user couldn't open, and that's now a technique on the Radar of its own.

## Level 1 — What it was (~15 min)

Know the problem Redactive solved, and what happened to it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/redactive) (~1 min) — secure indices for RAG, live data and real-time permissions.
- [ ] **~10 min** · Read: [RecordPoint Acquires Redactive to Boost AI Safety](https://www.recordpoint.com/news/recordpoint-acquires-redactive) (RecordPoint, Oct 2025, ~3 min) — the acquisition announcement, and how Redactive's technology fits into a data governance product.

## Level 2 — The problem today (~10 min)

Check how an AI assistant you use handles permissions.

- [ ] **~10 min** · **Do:** Think of an AI assistant connected to your organization's documents, such as a chatbot over Confluence or SharePoint. Find out, from its docs or its admins, whether it checks each user's permissions at query time, or indexes everything with one set of credentials. Done when you can say whether a user could get an answer drawn from a document they aren't allowed to open.

## Wrap-up

This plan covers it. How to enforce permissions in your own RAG systems is covered in [[Role-based contextual isolation in RAG]].

## Review the blip

- [ ] **~5 min** · Re-read [Redactive](https://www.thoughtworks.com/radar/tools/redactive) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: the searches that Redactive's secure indices served, with permissions enforced.
