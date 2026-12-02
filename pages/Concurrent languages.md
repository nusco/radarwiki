- **Blip:** [Concurrent languages](https://www.thoughtworks.com/radar/languages-and-frameworks/concurrent-languages)
- **Time:** ~1.5 hours
- **Radar edition:** January 2010
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you've written code with threads or async calls.

---

## Current state (late 2026)

Around 2010, processors stopped getting faster and started getting more cores, and developers realized that threads and locks made concurrent code hard to get right. The blip pointed to languages built for concurrency, Erlang above all, where lightweight processes share nothing and talk through messages. Those ideas spread: Elixir brought Erlang's virtual machine to a new generation, Go (2009) made goroutines and channels mainstream, Akka brought actors to the JVM, and Rust made data races a compile-time error. Mainstream languages caught up with async/await, Kotlin coroutines and, in Java 21, virtual threads. So you rarely need a special language for concurrency today, but you do need its concepts.

## Level 1 — What it is (~5 min)

Languages that make running many things at once their central concern.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/concurrent-languages) (~2 min) — the same text covers functional languages. Note the distinction it draws: concurrent languages emphasize running operations in parallel, often by passing messages.

## Level 2 — Concurrency is not parallelism (~1.5 hours)

The key idea behind concurrent languages, from one of their designers.

- [ ] **~1.5 hours** · Watch: [Concurrency is not parallelism](https://go.dev/blog/waza-talk) (Rob Pike, Heroku Waza conference, Jan 2012, 31 min) — the classic talk by one of Go's creators: concurrency is a way to structure a program as independent processes that communicate, and parallelism is just one possible result. The page embeds the video and links to the slides. When it's over, explain in your own words why a concurrent program can still run on one core.

## If you have extra time

- [ ] **~2.5 hours** · Watch: [Erlang - software for a concurrent world](https://www.infoq.com/presentations/erlang-software-for-a-concurrent-world/) (Joe Armstrong, JAOO, published May 2008, 61 min) — Erlang's creator on "concurrency oriented programming": isolated processes, message passing and letting things crash. It's the language that the blip names as the most popular of its kind.

## Wrap-up

This plan covers the ideas. To use them, study the concurrency model of a language you work with, or one of the languages with their own blips, such as [[Go language]] and [[Elixir]].

**Left out from the blip:** the paragraph on functional languages, which shares the blip's text. It's covered in [[Functional languages]].

## Review the blip

- [ ] **~5 min** · Re-read [Concurrent languages](https://www.thoughtworks.com/radar/languages-and-frameworks/concurrent-languages) now that you know the topic.

## Related blips

- **[[Functional languages]]**: the two blips share their text, and the blip says that many concurrent languages are also functional.
- **[[Elixir]]**: a newer language on Erlang's virtual machine, which the blip names as the most popular concurrent language.
- **[[Go language]]**: the language whose goroutines and channels made message-passing concurrency mainstream.
