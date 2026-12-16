- **Blip:** [Flutter for Web](https://www.thoughtworks.com/radar/languages-and-frameworks/flutter-for-web)
- **Time:** ~55 minutes
- **Radar edition:** April 2021 and October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what [[Flutter]] is. The exercise needs the Flutter SDK.

---

## Current state (late 2026)

Flutter, Google's cross-platform UI toolkit, started with iOS and Android and grew to the web, Windows, macOS and Linux. On the web, Flutter doesn't produce HTML elements like a typical web framework: it draws its whole interface on a canvas, which makes it look identical to the mobile apps, but costs a larger download, weaker search engine indexing and accessibility that depends on extra work. Since 2024 it can compile to WebAssembly, which runs much faster than its older JavaScript output in modern browsers. As the blip says, it fits app-like experiences, such as progressive web apps, internal tools, or bringing an existing Flutter mobile app to the browser, rather than content sites where HTML frameworks remain the better choice.

## Level 1 — What it is (~20 min)

Know how Flutter runs in the browser, and where it fits.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/flutter-for-web) (~2 min) — read both versions: one codebase for mobile and web, the use cases, and WebAssembly support.
- [ ] **~15 min** · Read: [Web FAQ](https://docs.flutter.dev/platform-integration/web/faq) (Flutter docs, ~6 min) — which web apps suit Flutter and which don't, search engine optimization, and how it renders.

## Level 2 — Build for the web (~30 min)

Run a Flutter app in the browser, with JavaScript and with WebAssembly.

- [ ] **~30 min** · **Do:** Following [Building a web application with Flutter](https://docs.flutter.dev/platform-integration/web/building) (Flutter docs), create a new app or take an existing one, and run it in Chrome. Build it for release twice, the default way and with `--wasm` as described in [Support for WebAssembly](https://docs.flutter.dev/platform-integration/web/wasm) (Flutter docs), and compare the download size and the startup time. Done when you can say for which of your projects Flutter on the web would make sense.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Flutter for Web](https://www.thoughtworks.com/radar/languages-and-frameworks/flutter-for-web) now that you know the topic.

## Related blips

- **[[Flutter]]**: the cross-platform UI toolkit that Flutter for Web extends to browsers.
- **[[Progressive Web Applications]]**: one of the cases where Flutter for Web fits particularly well.
- **[[WebAssembly]]**: the compilation target that improves Flutter's performance in the browser.
