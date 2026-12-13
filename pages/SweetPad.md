- **Blip:** [SweetPad](https://www.thoughtworks.com/radar/tools/sweetpad)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you build apps for Apple platforms with Xcode. A short plan, for Swift developers.

---

## Current state (late 2026)

Building apps for Apple platforms has long meant living in Xcode, even for developers who prefer other editors or, more recently, work with coding agents in the terminal. SweetPad, an open-source project started in 2024, began as a VS Code and Cursor extension that wraps Apple's own command-line build tools, so you can build, run, debug and test Swift apps, and manage simulators, without opening Xcode. The November 2025 Radar put it in Assess. It has since been reshaped into a command-line tool, "xcodebuild for humans and agents", with short build output and editor support through SourceKit-LSP. It isn't in the 2026 Radars.

## Level 1 — What it is (~10 min)

Know what SweetPad replaces from Xcode, and what it still relies on.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/sweetpad) (~1 min) — building, running and debugging Swift apps from VS Code or Cursor.
- [ ] **~5 min** · Skim: [SweetPad](https://github.com/sweetpad-dev/sweetpad) (README) — the current command-line tool, its commands, and the editor setup.

## Level 2 — Build without Xcode (~35 min)

Build, run and test an app from the terminal and your editor.

- [ ] **~35 min** · **Do:** Install SweetPad following the README, in an iOS or macOS project of yours. Run the app on a simulator with `sweetpad run`, change some code and rebuild, then run one test. Set up autocompletion in your editor. Finally, ask your coding agent to make a small change and verify it with SweetPad's build. Done when you can say which parts of your daily work could move out of Xcode, and which can't.

## Wrap-up

This plan covers it. Xcode is still needed for some tasks, like signing setup and Interface Builder, so expect to keep it installed.

## Review the blip

- [ ] **~5 min** · Re-read [SweetPad](https://www.thoughtworks.com/radar/tools/sweetpad) now that you know the topic.

## Related blips

- **[[Cursor]]**: one of the VS Code-based editors that SweetPad was built to support.
