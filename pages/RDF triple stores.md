- **Blip:** [RDF triple stores](https://www.thoughtworks.com/radar/tools/rdf-triple-stores)
- **Time:** ~55 minutes
- **Radar edition:** August 2010 and January 2011
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-09
- **Status:** #undone

This plan builds on [[RDFa]], which introduces the RDF model of subject, predicate and object. Here, you query a large store of RDF data.

---

## Current state (late 2026)

A triple store is a database for RDF data: every fact is a triple, like "Ada Lovelace — occupation — mathematician", and you query it with SPARQL, a query language that matches patterns of triples. In 2010, the Radar was cautious about them, because the products varied wildly in features and performance. Triple stores never went mainstream: when developers adopted graph databases, they mostly chose property graphs like Neo4j, which are easier to learn. But RDF found solid niches in publishing, life sciences, government data and enterprise knowledge graphs, with products like GraphDB, Stardog and Amazon Neptune. Its largest public example is Wikidata, the structured database behind Wikipedia, with billions of triples. Knowledge graphs are getting new attention as a way to give language models reliable facts, which has revived interest in RDF's strength: shared vocabularies that link data across organizations.

## Level 1 — What it is (~5 min)

The Radar's view in 2011.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/rdf-triple-stores) (~1 min) — note the advice to test any triple store extensively before you commit to it.

## Level 2 — Query a real triple store (~50 min)

Ask questions of Wikidata, one of the largest RDF datasets in the world.

- [ ] **~50 min** · Read: [Wikidata:SPARQL tutorial](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial) (Wikidata community, ~12 min for the sections below) — read from "SPARQL basics" through "ORDER and LIMIT", and run every example in the [Wikidata Query Service](https://query.wikidata.org/). Then do the tutorial's "Exercise". Done when you've also written one query of your own, such as programming languages and the people who designed them.

## Wrap-up

This plan covers it. The property-graph alternative is in [[Neo4J]], and using knowledge graphs with language models is in [[GraphRAG]].

## Review the blip

- [ ] **~5 min** · Re-read [RDF triple stores](https://www.thoughtworks.com/radar/tools/rdf-triple-stores) now that you know the topic.

## Related blips

- **[[RDFa]]**: the same editions are bullish on RDFa, while guarded on triple stores.
- **[[Neo4J]]**: a graph database from the same editions, based on property graphs instead of RDF.
- **[[GraphRAG]]**: a recent technique that uses knowledge graphs to ground language models.
