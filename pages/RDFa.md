- **Blip:** [RDFa](https://www.thoughtworks.com/radar/platforms/rdfa)
- **Time:** ~30 minutes
- **Radar edition:** January 2010 to January 2011 (four editions)
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you know HTML. RDFa itself is a minor format today, so the plan is short.

---

## Current state (late 2026)

RDFa is a way to add machine-readable meaning to HTML, with attributes that say, for example, that a piece of text is a person's name or a product's price. It was the Semantic Web's first mainstream success, as the blip says. In 2011, Google, Bing and Yahoo launched schema.org, a shared vocabulary for this kind of markup, and since then most sites publish it as JSON-LD, a separate block of JSON that Google recommends, rather than as RDFa attributes. The idea won, even if the format didn't: structured data powers search results, link previews and knowledge graphs, and it's useful again now that AI agents read web pages.

## Level 1 — Meaning inside HTML (~30 min)

Add structured data to a web page, and see how it's built on RDF.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/rdfa) (~2 min) — read the January 2011 and April 2010 versions. The 2010 version introduces RDF and SPARQL.
- [ ] **~25 min** · Read: [RDFa 1.1 Primer](https://www.w3.org/TR/rdfa-primer/) (W3C, third edition, Mar 2015, ~30 min) — the official introduction, short and example-driven. Read sections 1 and 2.1 ("The Basics of RDFa: RDFa Lite"), and section 3, which explains the RDF model underneath. Skip "Going Deeper".

## Wrap-up

This plan covers it. If you need structured data for a site today, look at schema.org and its JSON-LD examples. Storing and querying RDF data is covered in [[RDF triple stores]].

## Review the blip

- [ ] **~5 min** · Re-read [RDFa](https://www.thoughtworks.com/radar/platforms/rdfa) now that you know the topic.

## Related blips

- **[[RDF triple stores]]**: databases for the RDF data that RDFa embeds in pages, queried with SPARQL.
- **[[Non-relational databases]]**: the January 2010 versions of the two blips share the same text, about the semantic web and graph databases.
