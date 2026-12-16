- **Blip:** [Bruno](https://www.thoughtworks.com/radar/tools/bruno)
- **Time:** ~55 minutes
- **Radar edition:** April 2024 and October 2024
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've used an API client such as Postman or Insomnia.

---

## Current state (late 2026)

Bruno is an open-source API client, started in 2022, as an offline alternative to [[Postman]] and [[Insomnia]], whose move to cloud accounts and syncing worried many teams. Bruno has no cloud: collections are plain-text files in a folder, which you share through Git like code. It became the Radar's default choice in October 2024, and it's grown into one of the most popular API clients on GitHub. It also has a CLI for running collections in CI. Since the blip, it has kept growing: it supports REST, GraphQL and gRPC, its company sells paid editions with team features, and since version 3 it saves collections in YAML, following OpenCollection, an open specification it created, while still reading its original Bru format.

## Level 1 — What it is (~15 min)

Know what makes Bruno different from cloud-based API clients.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/bruno) (~2 min) — read both versions: offline-only design, collections in the file system, and the warning about VPNs and proxies.
- [ ] **~10 min** · Skim: [OpenCollection YAML Format](https://docs.usebruno.com/opencollection-yaml/overview) (Bruno docs) — what a collection looks like on disk, which is what you'll review in pull requests.

## Level 2 — Move a collection to it (~35 min)

Bring an existing collection into Bruno, and add tests to it.

- [ ] **~35 min** · **Do:** Export a collection you use from Postman or Insomnia, and import it into Bruno following [Migrating from Postman](https://docs.usebruno.com/get-started/import-export-data/postman-migration) (Bruno docs). Put the collection in a Git repository, change a request, and look at the diff. Then add assertions to two requests, following [Testing](https://docs.usebruno.com/testing/tests/introduction) (Bruno docs), and run them. Done when the tests pass, and you can say whether your team could drop its current client.

## Wrap-up

This plan covers it. Designing a collection as part of an API product, with Bruno as the example, is covered in [[API request collection as API product artifact]].

## Review the blip

- [ ] **~5 min** · Re-read [Bruno](https://www.thoughtworks.com/radar/tools/bruno) now that you know the topic.

## Related blips

- **[[Postman]]**: one of the API clients that Bruno is an open-source, offline alternative to.
- **[[Insomnia]]**: the other API client that Bruno offers an alternative to.
