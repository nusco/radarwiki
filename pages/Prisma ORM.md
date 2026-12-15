- **Blip:** [Prisma ORM](https://www.thoughtworks.com/radar/languages-and-frameworks/prisma-orm)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know TypeScript and SQL.

---

## Current state (late 2026)

Prisma ORM is the most popular database toolkit for TypeScript. You describe your data model in a Prisma schema file, and it generates a fully typed client, with plain objects instead of classes and decorators, plus migrations from schema changes. Its query API hides SQL behind its own syntax, which is convenient, but can make complex queries awkward. That's why [[Drizzle]], which stays close to SQL, became its main rival. Until 2025, Prisma's queries ran through a separate engine written in Rust, which made bundles large and serverless cold starts slow. [Prisma 7](https://www.prisma.io/blog/announcing-prisma-orm-7-0-0) (November 2025) replaced it with a TypeScript and WebAssembly query compiler, with much smaller bundles and faster queries, according to Prisma's own benchmarks. The company also sells hosted services around it, such as Prisma Postgres.

## Level 1 — What it is (~15 min)

Know how Prisma models data, and what changed in version 7.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/prisma-orm) (~1 min) — type safety, migrations, plain objects instead of decorators, and the fit with functional programming.
- [ ] **~10 min** · Read: [Prisma 7 Release: Rust-Free, Faster, and More Compatible](https://www.prisma.io/blog/announcing-prisma-orm-7-0-0) (Prisma, Nov 2025, ~6 min) — why Prisma dropped its Rust engine, and what that means for bundle size and deployment.

## Level 2 — Use it (~45 min)

Model data with Prisma, migrate a database, and query it with types.

- [ ] **~45 min** · **Do:** Follow [Quickstart: Prisma ORM with SQLite](https://www.prisma.io/docs/v7/prisma-orm/quickstart/sqlite) (Prisma docs). Then add a third model with a relation to the existing ones, create a migration, and write a query that fetches records with their related ones and filters on a field of the relation. Hover over the result in your editor to see its type. Done when the query works, and you can compare it with the SQL you'd have written by hand.

## Wrap-up

This plan covers it. The SQL-first alternative has its own plan, [[Drizzle]].

## Review the blip

- [ ] **~5 min** · Re-read [Prisma ORM](https://www.thoughtworks.com/radar/languages-and-frameworks/prisma-orm) now that you know the topic.

## Related blips

- **[[Drizzle]]**: the TypeScript ORM Prisma is usually compared with, which stays close to SQL.
- **[[TypeScript]]**: the language whose development landscape Prisma aligns with.
