- **Blip:** [Drizzle](https://www.thoughtworks.com/radar/languages-and-frameworks/drizzle)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know TypeScript and SQL.

---

## Current state (late 2026)

TypeScript developers often choose between ORMs that hide SQL behind their own abstractions and raw queries with no type safety. Drizzle, an open-source TypeScript ORM, stays close to SQL: you define tables in TypeScript, then write queries with an API that reads like SQL, or with a more traditional relational API, and get fully typed results. It can generate a schema from an existing database as well as migrations from code, and it was designed for serverless, with a small bundle and prepared statements. The November 2025 Radar put it in Assess, as a simpler alternative to Prisma. It supports PostgreSQL, MySQL, SQLite and several serverless databases. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know how Drizzle differs from other TypeScript ORMs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/drizzle) (~1 min) — the SQL-like and ORM-style APIs, database-first and code-first, and serverless support.
- [ ] **~10 min** · Read: [Why Drizzle?](https://orm.drizzle.team/docs/overview) (Drizzle docs, ~5 min) — the project's philosophy of staying close to SQL.

## Level 2 — Use it on a database (~40 min)

Query an existing database with types, without writing the schema by hand.

- [ ] **~40 min** · **Do:** Following [Get started](https://orm.drizzle.team/docs/get-started) (Drizzle docs) for your database, point Drizzle at an existing database, even a small SQLite file, and generate the schema with [`drizzle-kit pull`](https://orm.drizzle.team/docs/drizzle-kit-pull). Write the same query with both APIs, and look at the SQL Drizzle produces. Make a query with a typo in a column name and see the compiler catch it. Done when you can say whether you'd pick it over the ORM you use now.

## Wrap-up

This plan covers it for a generalist.

## Review the blip

- [ ] **~5 min** · Re-read [Drizzle](https://www.thoughtworks.com/radar/languages-and-frameworks/drizzle) now that you know the topic.

## Related blips

- **[[Prisma ORM]]**: the TypeScript ORM Drizzle is usually compared with, which hides SQL behind its own query API.
