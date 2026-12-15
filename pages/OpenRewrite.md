- **Blip:** [OpenRewrite](https://www.thoughtworks.com/radar/tools/openrewrite)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** September 2023 and April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know Java and a build tool such as Maven or Gradle. The exercise uses a Java project.

---

## Current state (late 2026)

OpenRewrite started at Netflix, where Jonathan Schneider built it to automate changes across many Java services. It's now maintained by his company, Moderne. It parses code into a tree that keeps both types and formatting, and applies "recipes": rules that make a change, such as upgrading to a new Java or Spring Boot version, consistently across a codebase. It has grown beyond Java to JavaScript and TypeScript, Python, C# and others. The licensing has also changed: the core engine and many recipes are still Apache 2.0, but recipes with major contributions from Moderne, and some of the newer language modules, are now under Moderne's [source-available or proprietary licenses](https://docs.openrewrite.org/licensing/openrewrite-licensing). So check the license of the recipes you plan to use. AI hasn't replaced it: teams now combine it with coding agents, letting the rules handle the mechanical changes.

## Level 1 — What it is (~25 min)

Know what a recipe is, and why rules beat AI for some refactorings.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/openrewrite) (~2 min) — read both versions. The 2025 one compares OpenRewrite with AI coding assistants.
- [ ] **~20 min** · Read: [Recipes](https://docs.openrewrite.org/concepts-and-explanations/recipes) (OpenRewrite docs, ~7 min for the first sections) — what a recipe is, how recipes are composed from smaller ones, and the difference between declarative and imperative recipes.

## Level 2 — Run a migration (~50 min)

Migrate a project with an existing recipe, and review what it changed.

- [ ] **~50 min** · **Do:** Follow [Quickstart: Setting up your project and running recipes](https://docs.openrewrite.org/running-recipes/getting-started) (OpenRewrite docs) on its sample project, then pick a recipe that fits a project of yours, such as a migration to a newer Java version or JUnit 5. Run it as a dry run first, and read the diff it proposes. Then apply it and run the tests. Done when you can say which changes you'd have gotten wrong by hand, and which changes the recipe didn't cover.

## Wrap-up

This plan covers it. Combining rules like these with coding agents is covered in [[AI for code migrations]], and using code intelligence tools from inside an agent in [[Code intelligence as agentic tooling]].

## Review the blip

- [ ] **~5 min** · Re-read [OpenRewrite](https://www.thoughtworks.com/radar/tools/openrewrite) now that you know the topic.

## Related blips

- **[[Sourcegraph]]**: another code intelligence tool for large-scale changes across many repositories.
- **[[AI for code migrations]]**: combines deterministic tools like OpenRewrite with coding agents.
