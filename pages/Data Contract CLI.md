- **Blip:** [Data Contract CLI](https://www.thoughtworks.com/radar/tools/data-contract-cli)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a data contract is, as covered in [[Open Data Contract Standard (ODCS)]].

---

## Current state (late 2026)

A data contract describes a dataset the way an API specification describes a service, but it only helps if someone checks the data against it. Data Contract CLI is an open-source command-line tool that does that: it creates and lints contracts, tests real data in warehouses and streams against them, and compares two versions of a contract to catch breaking changes. The November 2025 Radar put it in Trial, after teams used it in data mesh setups to enforce contracts between data products in CI/CD. It now builds on the Open Data Contract Standard (ODCS), and its maintainers are phasing out their own earlier format in favor of it. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what the CLI does with a contract.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/data-contract-cli) (~1 min) — validating data against a contract, detecting breaking changes, and CI/CD integration.
- [ ] **~10 min** · Read: [What is Data Contract CLI?](https://cli.datacontract.com/) (Data Contract CLI docs, ~4 min) — the commands and the data platforms it can test.

## Level 2 — Test data against a contract (~40 min)

Write a contract for a dataset, test it, and catch a breaking change.

- [ ] **~40 min** · **Do:** Install the CLI following the [README](https://github.com/datacontract/datacontract-cli), and run `datacontract test` on the example contract it points to. Then write a contract for a small dataset of yours, like a CSV or Parquet file, with a schema and two quality rules, and test it. Change the contract in a way that would break a consumer, like renaming a field, and run `datacontract breaking` on the two versions. Done when a bad change and bad data each make the tool fail, ready to run in a pipeline.

## Wrap-up

This plan covers it. Data contracts matter most between independently owned data products, as in [[Data mesh]].

## Review the blip

- [ ] **~5 min** · Re-read [Data Contract CLI](https://www.thoughtworks.com/radar/tools/data-contract-cli) now that you know the topic.

## Related blips

- **[[Open Data Contract Standard (ODCS)]]**: the contract format the CLI now builds on.
