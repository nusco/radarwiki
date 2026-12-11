- **Blip:** [Dependency Structure Matrices](https://www.thoughtworks.com/radar/tools/dependency-structure-matrices)
- **Time:** ~40 minutes
- **Radar edition:** October 2012
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

---

## Current state (late 2026)

A dependency structure matrix (DSM) is a square grid with the same modules on both axes, and a mark wherever one module depends on another. Engineers used DSMs to plan complex products long before software, and around 2005 tools like Lattix brought them to code: unlike a boxes-and-arrows diagram, a matrix stays readable with hundreds of modules, and layering violations and cycles jump out of it. The technique never became mainstream. A few commercial tools still offer it, and some IDEs added and later dropped a matrix view. Most teams that check their architecture today use rules in code instead, such as ArchUnit tests or linters for forbidden imports. Still, a DSM remains one of the fastest ways to see the shape of a large, unfamiliar codebase.

## Level 1 — Reading a matrix (~40 min)

How to spot layers and cycles in a DSM.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/dependency-structure-matrices) (~1 min).
- [ ] **~5 min** · Read: [Dependency matrices](https://davecturner.github.io/2016/11/20/dependency-matrices.html) (David Turner, Nov 2016, ~2 min) — a short guide to the patterns you can see in a DSM: layers, cycles, and modules that everything uses.
- [ ] **~30 min** · **Do:** Pick a codebase you know with five to ten main packages or modules. List which ones import which, by reading the code or with a dependency tool for your language. Draw the matrix by hand, then reorder the rows and columns until as many marks as possible sit below the diagonal. Done when every mark left above the diagonal is either a cycle you can name, or a layering violation you'd fix.

## Wrap-up

This plan covers it. Keeping an architecture healthy as it changes is the subject of [[Evolutionary architecture]].

## Review the blip

- [ ] **~5 min** · Re-read [Dependency Structure Matrices](https://www.thoughtworks.com/radar/tools/dependency-structure-matrices) now that you know the topic.

## Related blips

- **[[Emergent design]]**: the blip says DSMs are especially useful to support emergent design.
- **[[Evolutionary architecture]]**: the blip names evolutionary architecture as the other practice that DSMs support.
