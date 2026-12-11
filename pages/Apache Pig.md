- **Blip:** [Apache Pig](https://www.thoughtworks.com/radar/tools/apache-pig)
- **Time:** ~40 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

Pig is rarely used today, so this is a quick plan.

---

## Current state (late 2026)

Pig was built at Yahoo! in 2006 and became an Apache project in 2007. It let you write a data-processing job as a short script of steps in a language called Pig Latin, and compiled it into the MapReduce jobs that Hadoop ran. Writing MapReduce by hand in Java was slow and error-prone, so Pig, and Hive with its SQL-like language, were how many teams actually used Hadoop. Since about 2015, Apache Spark replaced MapReduce as the engine of choice, and cloud data warehouses and SQL took over most of what Pig did. Pig is still an Apache project with rare releases, but almost nobody starts with it today. Its idea, a high-level language that a system compiles into distributed jobs, lives on in Spark's DataFrames and in SQL engines.

## Level 1 — A scripting language for MapReduce (~40 min)

What Pig was, and what replaced it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/apache-pig) (~1 min) — the May 2013 version.
- [ ] **~20 min** · Read: [Pig Latin: A Not-So-Foreign Language for Data Processing](https://www.csd.uwo.ca/~hlutfiyy/610/papers/piglatin-sigmod08.pdf) (Christopher Olston and others, Yahoo! Research, SIGMOD 2008, ~6 min for the part) — read only the abstract and Section 1, the introduction, which shows the same query in SQL and in Pig Latin. Skip the rest of the paper. Note why the authors wanted something between SQL and raw MapReduce.
- [ ] **~15 min** · Read: [Hadoop, we hardly knew ye](https://www.infoworld.com/article/3141314/hadoop-we-hardly-knew-ye.html) (Matt Asay, InfoWorld, Nov 2016, ~4 min) — how Spark and cloud services pushed aside the Hadoop stack that Pig ran on.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Apache Pig](https://www.thoughtworks.com/radar/tools/apache-pig) now that you know the topic.

## Related blips

- **[[Hive]]**: the other high-level language for Hadoop, which won with SQL where Pig used its own language.
- **[[Apache Spark]]**: the engine that replaced MapReduce, and with it most uses of Pig.
