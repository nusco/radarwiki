- **Blip:** [Highcharts](https://www.thoughtworks.com/radar/tools/highcharts)
- **Time:** ~30 minutes
- **Radar edition:** October 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan: Highcharts is one of many charting libraries today.

---

## Current state (late 2026)

Before about 2010, interactive charts on the web usually meant Flash. Highcharts (2009), by Torstein Hønsi in Norway, was one of the first good libraries that drew charts with SVG and JavaScript alone, so they worked on any browser, including the new iPad, which didn't run Flash. The blip liked it for its many chart types and good defaults. Highcharts is still a successful commercial product, free for non-commercial use, and popular in enterprise dashboards and financial sites. It now competes with many open-source libraries, such as Chart.js, ECharts and Observable Plot, and with the charts built into BI tools. For custom visualizations, developers use lower-level tools like D3.

## Level 1 — Charts without Flash (~30 min)

Where Highcharts came from, and what a ready-made chart library gives you.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/highcharts) (~1 min).
- [ ] **~10 min** · Read: [Highcharts 5th anniversary](https://www.highcharts.com/blog/news/146-highcharts-5th-anniversary/) (Highsoft, Nov 2014, ~4 min) — the company's story of how a charting tool for one person's snow-depth measurements took off with the iPad.
- [ ] **~15 min** · **Do:** Pick a chart in the [Highcharts demos](https://www.highcharts.com/demo), and copy its JavaScript code into an online editor such as CodePen, with the Highcharts script loaded from its CDN. Change the data and one option, such as the chart type. Done when you can say how much code a ready-made chart needs, compared with drawing one yourself.

## Wrap-up

This plan covers it. Building custom visualizations from lower-level pieces is in [[D3]].

## Review the blip

- [ ] **~5 min** · Re-read [Highcharts](https://www.thoughtworks.com/radar/tools/highcharts) now that you know the topic.

## Related blips

- **[[D3]]**: a lower-level visualization library from the same edition, for when a ready-made chart isn't enough.
- **[[Visualizations for business data]]**: the earlier blip on presenting business data well, whatever the tool.
