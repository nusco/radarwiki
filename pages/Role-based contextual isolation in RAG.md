- **Blip:** [Role-based contextual isolation in RAG](https://www.thoughtworks.com/radar/techniques/role-based-contextual-isolation-in-rag)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know how [[Retrieval-augmented generation (RAG)]] works.

---

## Current state (late 2026)

Early RAG applications often indexed a whole knowledge base and trusted the prompt, or the application code, to keep users away from documents they shouldn't see. That doesn't work: an LLM has no notion of permissions, so anything that reaches its context can end up in an answer. The fix is old security wisdom applied to retrieval: filter by permission before the model sees anything. As vector databases added fast metadata filtering, this became practical at scale, and the April 2026 Radar put it in Assess. The hard parts are keeping permissions in sync with the source systems, and leaks through metadata like file names. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Explain why access control belongs in the retrieval layer, not in the prompt.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/role-based-contextual-isolation-in-rag) (~1 min) — permissions tagged on every chunk at indexing time, and enforced at query time from the user's identity.
- [ ] **~10 min** · **Do:** Think of an internal assistant that answers questions from a company's documents. List three questions that should get different answers depending on who asks, like questions about salaries, a confidential project, or another team's incident reports. For each, write where the permission lives today: in the document system, in a group membership, or nowhere.

## Level 2 — How to implement it (~50 min)

Design permission-aware retrieval, and know where it can fail.

- [ ] **~30 min** · Read: [Authorizing access to data with RAG implementations](https://aws.amazon.com/blogs/security/authorizing-access-to-data-with-rag-implementations/) (AWS Security Blog, Sep 2025, ~14 min) — cited by the blip. It starts from the right mental model, that any data in a prompt can be returned to the user. Then it compares filtering by metadata in the vector store with checking permissions at the original data source, and explains why metadata alone can fall short: permissions sync late, and users can belong to hundreds of groups. The examples use AWS services, but the patterns apply to any stack.
- [ ] **~20 min** · **Do:** For the assistant from Level 1, sketch the metadata each chunk would carry, and the filter you'd apply at query time. Then list what could still leak: permissions that change after indexing, documents shared with a group the index doesn't know about, file names or tags in the context. For each, write how you'd handle it.

## Wrap-up

This plan covers the technique. It's one application of [[Zero trust architecture]] to AI: never let the model decide who's allowed to see what.

## Review the blip

- [ ] **~5 min** · Re-read [Role-based contextual isolation in RAG](https://www.thoughtworks.com/radar/techniques/role-based-contextual-isolation-in-rag) now that you know the topic.

## Related blips

- **[[Zero trust architecture]]**: the blip calls this technique a zero trust foundation for internal knowledge bases.
- **[[Milvus 2.0]]**: a vector database whose metadata filtering the blip cites as making the technique practical.
