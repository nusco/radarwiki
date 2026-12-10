- **Blip:** [Logic in stored procedures](https://www.thoughtworks.com/radar/languages-and-frameworks/logic-in-stored-procedures)
- **Time:** ~1.25 hours
- **Radar edition:** July 2011 to May 2013 (four editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you know SQL, and roughly what a stored procedure is.

---

## Current state (late 2026)

Stored procedures are programs that run inside the database, in languages like Oracle's PL/SQL or SQL Server's T-SQL. In the client-server era, putting business logic there was normal, and many banks, insurers and government systems still run on millions of lines of it. The Radar put the practice on Hold (currently Caution), because those languages are hard to test, modularize and version. Most new applications since then keep their logic in application code, and use the database for storage and queries. The debate never fully closed, though. PostgreSQL made database functions far more pleasant, platforms like Supabase build whole backends on them, and tools such as pgTAP and utPLSQL made database code testable. Meanwhile, the old stored-procedure codebases are now prime targets for AI-assisted migration.

## Level 1 — Where should the logic live? (~50 min)

The classic trade-offs between logic in SQL and logic in application code.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/logic-in-stored-procedures) (~1 min) — the May 2013 version. Note the one case in which it accepts stored procedures.
- [ ] **~45 min** · Read: [Domain Logic and SQL](https://martinfowler.com/articles/dblogic.html) (Martin Fowler, Feb 2003, ~15 min for the sections) — skim the first sections to see the example query in its three versions. Then read from "Looking at Performance" to "Summing Up", where Fowler weighs performance, modifiability, duplication, encapsulation, portability and testability. Note that he's less categorical than the blip.

## Level 2 — The case for the database (~20 min)

A modern argument for the opposite choice.

- [ ] **~20 min** · Read: [Simplify: move code into database functions](https://sive.rs/pg) (Derek Sivers, May 2015, ~7 min) — a developer explains why he moved all of his application's logic into PostgreSQL functions, and what it simplified. Skim a few of the many replies below the article, which argue both sides. Decide which of the blip's objections apply to his case, and which don't.

## Wrap-up

This plan covers it. Keeping database code under version control and changing it safely is covered in [[Evolutionary database]] and [[Automate database deployment]].

## Review the blip

- [ ] **~5 min** · Re-read [Logic in stored procedures](https://www.thoughtworks.com/radar/languages-and-frameworks/logic-in-stored-procedures) now that you know the topic.

## Related blips

- **[[Evolutionary database]]**: the Radar's technique for evolving database code and schemas with the same discipline as application code.
- **[[Automate database deployment]]**: database code is easier to live with when its deployment is automated.
- **[[Database based integration]]**: another Hold of the time, about letting the database play a role that belongs to applications.
