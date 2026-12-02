- **Blip:** [Visualization and metrics](https://www.thoughtworks.com/radar/techniques/visualization-and-metrics)
- **Time:** ~1 hour
- **Radar edition:** January 2010 to July 2011 (five editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you use Git.

---

## Current state (late 2026)

The blip is about getting a "1000ft view" of a codebase: collecting metrics as the system grows, and turning them into pictures that reveal its stress points. In 2010, that meant static analysis tools and custom charts. Since then, the most useful idea has been to mine version control: Adam Tornhill's *Your Code as a Crime Scene* (2015, second edition 2024) showed that the files that change most often and are most complex are where the bugs and costs concentrate, and his CodeScene turned that into a product. Delivery metrics took another path, with the DORA metrics. With coding agents changing code faster than people can read it, a view from above is more useful than ever.

## Level 1 — What it is (~10 min)

Visualize metrics to see where a system is in trouble.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/visualization-and-metrics) (~2 min) — read the July 2011 and January 2011 versions. The 2011 version widens the idea from code to business and operations data.

## Level 2 — Hotspots (~50 min)

Find the parts of a codebase that deserve attention first.

- [ ] **~30 min** · Read: [Code as a Crime Scene](https://accu.org/journals/overload/21/117/tornhill_1835) (Adam Tornhill, *Overload* 117, Oct 2013, ~15 min) — the article that started the idea of hotspots: use version control history to find code that is both complex and changed often.
- [ ] **~20 min** · **Do:** In a Git repository you know, list the most frequently changed files with `git log --format=format: --name-only | grep -v '^$' | sort | uniq -c | sort -rn | head -20`. Next to each file, note its size in lines. Done when you've picked the one file you'd refactor first, and you can say why.

## If you have extra time

- [ ] **~1.5 hours** · Read: [Your Code as a Crime Scene, Second Edition](https://www.oreilly.com/library/view/your-code-as/9798888650837/) (Adam Tornhill, Pragmatic Bookshelf, 2024) — the book that grew from the article, with change coupling and the social side of code. Read the chapters on hotspots and change coupling. It's paid, or included in an O'Reilly subscription.

## Wrap-up

This plan covers the code side of the blip. Metrics for the delivery process are covered in [[DORA metrics]].

**Left out from the blip:** the July 2011 version's broader point about real-time business dashboards. It's a different topic, covered by later blips such as [[Visualizations for business data]].

## Review the blip

- [ ] **~5 min** · Re-read [Visualization and metrics](https://www.thoughtworks.com/radar/techniques/visualization-and-metrics) now that you know the topic.

## Related blips

- **[[Emergent design]]**: the January 2011 version of the blip says that emergent design needs metrics to watch over the system's internal quality.
- **[[Data visualizations of development and operations]]**: a later blip that continues the idea, from code to operations.
