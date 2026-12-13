- **Blip:** [MLForecast](https://www.thoughtworks.com/radar/languages-and-frameworks/mlforecast)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know Python and pandas, and the basics of machine learning models like gradient boosting.

---

## Current state (late 2026)

Forecasting many time series at once, like sales for every product in every store, is a classic business problem. Statistical methods fit one model per series, while machine learning models can learn from all of them together, if someone builds the features: lags, rolling averages, calendar effects. MLForecast, an open-source Python library from the startup Nixtla, automates that feature engineering around any scikit-learn-style model, like LightGBM, and scales out with Spark, Dask or Ray. It also gives prediction intervals through conformal prediction. The November 2025 Radar put it in Trial, after it scaled to millions of data points and outperformed comparable tools. Nixtla also makes sibling libraries for statistical and neural forecasting, and TimeGPT, a foundation model for time series. It isn't in the 2026 Radars.

## Level 1 — Forecasting basics (~20 min)

Know what makes a time series forecastable, before applying any tool.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/mlforecast) (~1 min) — automated feature engineering, distributed computing, and probabilistic forecasts.
- [ ] **~15 min** · Read: [What can be forecast?](https://otexts.com/fpp3/intro.html#what-can-be-forecast) (Rob J Hyndman and George Athanasopoulos, *Forecasting: Principles and Practice*, ~4 min for this section) — the factors that make some things easy to forecast and others nearly impossible, from the standard free textbook.

## Level 2 — Forecast with ML (~55 min)

Train a model across many series, and get forecasts with uncertainty.

- [ ] **~10 min** · Skim: [MLForecast](https://nixtlaverse.nixtla.io/mlforecast/index.html) (Nixtla docs) — the features it computes for you, and the model interface.
- [ ] **~45 min** · **Do:** Follow the [Quick start](https://nixtlaverse.nixtla.io/mlforecast/docs/getting-started/quick_start_local.html) (Nixtla docs) to train a LightGBM model on several series with lag and date features, and forecast ahead. Then add [prediction intervals](https://nixtlaverse.nixtla.io/mlforecast/docs/how-to-guides/prediction_intervals.html) and plot them. Done when you can say how wide the intervals are, and whether they'd be useful for a decision like ordering stock.

## Wrap-up

This plan covers it for a generalist. For the theory of forecasting, *Forecasting: Principles and Practice* is free online and worth reading in full if the topic matters to your work.

## Review the blip

- [ ] **~5 min** · Re-read [MLForecast](https://www.thoughtworks.com/radar/languages-and-frameworks/mlforecast) now that you know the topic.

## Related blips

- **[[Apache Spark]]**: one of the distributed frameworks MLForecast runs on to scale to large datasets.
