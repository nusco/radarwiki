- **Blip:** [Dart](https://www.thoughtworks.com/radar/languages-and-frameworks/dart)
- **Time:** ~1 hour
- **Radar edition:** March 2012, October 2012 and September 2023
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you know a mainstream language such as Java, JavaScript or TypeScript.

---

## Current state (late 2026)

Google unveiled Dart in 2011, as a language that might replace JavaScript in the browser. Developers didn't follow: the Radar put it on Hold in 2012, and Google gave up on adding Dart to Chrome, turning it into a language that compiles to JavaScript. Dart survived thanks to Flutter, Google's toolkit for building apps for mobile, web and desktop from one codebase, which uses Dart as its only language. Dart 2 (2018) added a sound type system, and Dart 3 (2023) made null safety mandatory and added records and pattern matching. In 2023 the Radar moved it to Trial, mostly because of Flutter. Dart is now a modern, well-designed language, but one used almost only for Flutter apps.

## Level 1 — From JavaScript killer to Flutter's language (~25 min)

How Dart failed at its first goal and found a second one.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/dart) (~2 min) — read the October 2012 and September 2023 versions, and note what changed in eleven years.
- [ ] **~20 min** · Read: [The Fall and Rise of Dart, Google's 'JavaScript Killer'](https://www.dice.com/career-advice/fall-rise-dart-google-javascript-killer) (David Bolton, Dice, Mar 2019, ~5 min) — the story up to Dart 2, and how Flutter gave the language a second life.

## Level 2 — A taste of the language (~35 min)

Write a little Dart, without installing anything.

- [ ] **~10 min** · Skim: [Introduction to Dart](https://dart.dev/language) (Dart docs) — a quick tour of the language, from variables to classes, async code and null safety.
- [ ] **~25 min** · **Do:** In [DartPad](https://dartpad.dev/), write a small program with a class that has a nullable field, a function that uses a record or pattern matching, and an `async` function that waits for a `Future`. Then try to use the nullable field without a check, and read the compiler's error. Done when the program runs, and you can say how Dart's null safety compares with the language you use most.

## Wrap-up

This plan covers Dart for a generalist. Since Dart is mostly used with Flutter, the natural next step is [[Flutter]].

## Review the blip

- [ ] **~5 min** · Re-read [Dart](https://www.thoughtworks.com/radar/languages-and-frameworks/dart) now that you know the topic.

## Related blips

- **[[Flutter]]**: the UI toolkit that drives most of Dart's adoption, as the September 2023 version says.
- **[[WebAssembly]]**: the September 2023 version lists it among the platforms that Dart can target.
- **[[CoffeeScript]]**: the October 2012 version mentions it as another alternative to plain JavaScript.
