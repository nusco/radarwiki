- **Blip:** [Hurl](https://www.thoughtworks.com/radar/tools/hurl)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've tested an HTTP API, with curl or an API client.

---

## Current state (late 2026)

Hurl is an open-source command-line tool from Orange, the French telecom company, started in 2020. You write HTTP requests and the checks on their responses in plain text files, then run them from the terminal or in CI. Each request can capture values, such as a token or an ID, for the requests that follow, so a single file can test a whole workflow. It's built on curl, and it can produce test reports in several formats. It has none of the GUI of [[Postman]] or [[Bruno]], and that's the point: its files are short, readable and easy to review next to the code. It's actively maintained.

## Level 1 — What it is (~15 min)

Know what a Hurl file looks like, and what it can check.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/hurl) (~1 min) — chained requests, assertions and reports, compared with GUI tools.
- [ ] **~10 min** · Skim: [Samples](https://hurl.dev/docs/samples.html) (Hurl docs) — real examples of Hurl files: requests, asserts on JSON and headers, captures, and chained calls.

## Level 2 — Test an API with it (~45 min)

Write a Hurl test for a real workflow, and run it like CI would.

- [ ] **~45 min** · **Do:** Work through the first chapters of the Hurl tutorial, from [Your First Hurl File](https://hurl.dev/docs/tutorial/your-first-hurl-file.html) to "Chaining Requests" (Hurl docs). Then write a Hurl file for an API you work on that tests a short workflow, such as logging in, creating an item and reading it back, with captures between the requests. Run it with `hurl --test` and generate an HTML report. Done when the test passes, and a colleague could understand what it checks just by reading the file.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Hurl](https://www.thoughtworks.com/radar/tools/hurl) now that you know the topic.

## Related blips

- **[[Bruno]]**: another API tool whose tests are plain text files stored in the code repository, with a GUI.
