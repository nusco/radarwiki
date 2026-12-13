- **Blip:** [Tape/Z (Tools for Assembly Program Exploration for Z/OS)](https://www.thoughtworks.com/radar/tools/tape-z-tools-for-assembly-program-exploration-for-z-os)
- **Time:** ~35 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: Tape/Z is a specialist tool for mainframe assembler, and a generalist mostly needs to know it exists and why.

---

## Current state (late 2026)

Many mainframe systems still contain programs written in HLASM, IBM's High-Level Assembler, and tools to analyze them are rare, mostly proprietary or tied to vendors. Tape/Z, an open-source toolkit by Avishek Sen Gupta of Thoughtworks, parses HLASM, builds control flow graphs, traces dependencies and draws flowcharts, so the code can be explored with scripts and, increasingly, fed to AI-assisted analysis. It has a sibling for COBOL, COBOL REKT, which Thoughtworks has used with several clients. The November 2025 Radar put Tape/Z in Assess, as welcome progress toward open tools for the mainframe. It's an evolving one-person project. It isn't in the 2026 Radars.

## Level 1 — What it is (~10 min)

Know what Tape/Z extracts from assembler code.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/tape-z-tools-for-assembly-program-exploration-for-z-os) (~1 min) — parsing, control flow graphs, dependency tracing and flowcharts, and the scarcity of open mainframe tools.
- [ ] **~5 min** · Skim: [Tape/Z](https://github.com/avishek-sen-gupta/tape-z) (README) — the key features, and the examples of control flow graphs and flowcharts.

## Level 2 — Why structure matters (~25 min)

See how structural analysis supports understanding legacy code.

- [ ] **~25 min** · **Do:** If you have access to mainframe code, run Tape/Z on one HLASM program and look at its flowchart. Otherwise, pick any legacy program you know in a language with few tools, and write down what a control flow graph and a dependency trace would tell a newcomer, or an AI assistant, that reading the code wouldn't. Done when you can explain why the blip calls deterministic analysis a foundation for AI-assisted modernization.

## Wrap-up

This plan covers it. The broader approach of building AI understanding on structural analysis is covered in [[Using GenAI to understand legacy codebases]] and [[Google Mainframe Assessment Tool]].

## Review the blip

- [ ] **~5 min** · Re-read [Tape/Z (Tools for Assembly Program Exploration for Z/OS)](https://www.thoughtworks.com/radar/tools/tape-z-tools-for-assembly-program-exploration-for-z-os) now that you know the topic.

## Related blips

- **[[Google Mainframe Assessment Tool]]**: a commercial tool that also parses mainframe code deterministically before applying AI.
- **[[Using GenAI to understand legacy codebases]]**: the technique that structural tools like Tape/Z support.
