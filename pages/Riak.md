- **Blip:** [Riak](https://www.thoughtworks.com/radar/platforms/riak)
- **Time:** ~30 minutes
- **Radar edition:** March 2012 to May 2013 (three editions)
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

Riak is rarely used today, so this is a quick plan. It builds on [[NoSQL]], which covers the consistency trade-offs behind databases like Riak.

---

## Current state (late 2026)

Riak (2009) was a distributed key-value database, written in Erlang by the company Basho, and modeled on Amazon's Dynamo paper. Every node was equal, with no master, data was replicated across the cluster, and the application could tune the balance between consistency and availability. It was respected for its engineering and its reliability. Commercially, it lost to Cassandra, another Dynamo-style database with wider adoption, and to managed cloud databases like DynamoDB. Basho went into receivership in 2017, and the betting company bet365, a large Riak user, bought its assets and open-sourced everything. A small community still maintains Riak.

## Level 1 — A Dynamo-style database, and its fate (~30 min)

What Riak was, and what happened to the company behind it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/riak) (~2 min) — the May 2013 version, with the use cases it suggests.
- [ ] **~25 min** · Read: [Riak, the Dynamo paper and life beyond Basho](https://trifork.com/?p=55900) (Guy Richardson, OpenCredo, Aug 2017, ~8 min) — written weeks after Basho's collapse: the health of Riak's open-source community compared with other projects, the Dynamo design behind it, and the alternatives its users could move to. Note why a well-engineered open-source database can struggle when its company fails.

## Wrap-up

This plan covers it. Choosing different databases for different kinds of data is covered in [[Polyglot Persistence]].

## Review the blip

- [ ] **~5 min** · Re-read [Riak](https://www.thoughtworks.com/radar/platforms/riak) now that you know the topic.

## Related blips

- **[[Polyglot Persistence]]**: the technique of using different databases for different needs, which names Riak as an option.
- **[[NoSQL]]**: the family of databases that Riak belonged to.
