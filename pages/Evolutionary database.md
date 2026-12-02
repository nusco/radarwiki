- **Blip:** [Evolutionary database](https://www.thoughtworks.com/radar/techniques/evolutionary-database)
- **Time:** ~1.5 hours
- **Radar edition:** January 2010 to March 2012 (six editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you've worked with a relational database. The practice is now mainstream, so this is a short plan, but it keeps a hands-on exercise because migrations are a daily tool.

---

## Current state (late 2026)

When the blip appeared, many teams still designed the database up front and handed schema changes to a DBA. Today, the blip's advice is the default: almost every web framework ships with migrations (Rails, Django, Entity Framework), and tools like Flyway and Liquibase do the same for any stack. The ideas come from Pramod Sadalage, who developed them at Thoughtworks around 2000, and from his book with Scott Ambler, *Refactoring Databases* (2006). What's still hard is changing a schema while old and new versions of the application run side by side, as they do in zero-downtime deployments.

## Level 1 — What it is (~10 min)

Treat the schema like code: change it in small, versioned steps, alongside the application.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/evolutionary-database) (~2 min) — read the March 2012 and January 2011 versions. Note the link to automated deployment and continuous delivery.
- [ ] **~5 min** · Skim: [Getting started with Flyway](https://documentation.red-gate.com/fd/quickstart-how-flyway-works-184127223.html) (Redgate, ~3 min) — what a migration tool looks like: numbered SQL scripts, and a table in the database that records which ones ran.

## Level 2 — The practices (~50 min)

Learn the habits that make a database easy to change.

- [ ] **~50 min** · Read: [Evolutionary Database Design](https://www.martinfowler.com/articles/evodb.html) (Pramod Sadalage and Martin Fowler, updated May 2016, ~40 min) — the reference article. Read the introduction and "The Practices" in full, then skim the rest. Pay attention to "transition phases", where old and new structures live side by side for a while.

## Level 3 — Try it (~30 min)

Apply a change the evolutionary way.

- [ ] **~30 min** · **Do:** In a project with a database, or a new toy project, use your stack's migration tool (Flyway, Liquibase, or your framework's own) to rename a column in three migrations, as the article's transition phases suggest: add the new column and copy the data, switch the code to the new column, then drop the old one. Done when you can run all migrations on an empty database and get the final schema.

## If you have extra time

- [ ] **~1 hour** · Read: [Refactoring Databases](https://www.martinfowler.com/books/refactoringDatabases.html) (Scott Ambler and Pramod Sadalage, 2006) — the book behind the article, with a catalog of database refactorings. Browse the catalog and read the ones that match changes you've made by hand. It's a paid book.

## Wrap-up

This plan covers it. Running migrations automatically as part of every deployment is the subject of [[Automate database deployment]], which has its own blip.

**Left out from the blip:** the January 2011 version's paragraph on separate transactional and analytical schemas. It's about data warehousing, covered in [[Iterative data warehousing]].

## Review the blip

- [ ] **~5 min** · Re-read [Evolutionary database](https://www.thoughtworks.com/radar/techniques/evolutionary-database) now that you know the topic.

## Related blips

- **[[Automate database deployment]]**: the blip says that schema changes should be deployed automatically, together with the application.
- **[[Flyway]]**: one of the tools that brought database migrations to every stack.
- **[[Iterative data warehousing]]**: the January 2011 version of the blip connects the two, as the same agile ideas applied to analytical data.
