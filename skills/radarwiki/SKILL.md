---
name: radarwiki
description: How the RadarWiki works as a whole, whatever the page: the folder layout, keeping up with the Thoughtworks Technology Radar, naming and linking pages, the wiki rules, maintaining existing pages, and research integrity. Use for any work on the wiki, such as updating the Radar or changing existing pages, and together with the skill for the type of page you're writing, such as learning-plan.
---

# RadarWiki

## Layout

- `skills/` holds all the know-how about the wiki: this skill, with its scripts in `scripts/`, and one skill for each type of page, with that page's template inside its folder. The only page type so far is the learning plan, in the `learning-plan` skill. Agents find the skills through `.claude/skills`, a link to this folder.
- `pages/` holds the wiki pages, one Markdown file per page.
- `paths/` holds learning paths: ordered lists of pages to study on a wider subject, such as `Agentic software development.md`.
- `Thoughtworks Radar/` holds one file per Radar edition, listing its blips, and the script that downloads them. The script's `.radar-cache.json` holds every blip's history timeline. It's data, not just a cache: keep it committed.
- `Blips by year.md` is an index of the pages by the years when their blips appeared in the Radar. See [Index pages](#index-pages).

## Naming and links

- The learner opens pages as notes in Obsidian. Name each file after its topic, like `Model Context Protocol (MCP).md`, and don't add a Markdown level-1 title inside (like `# MCP`): Obsidian shows the file name as the title.
- Link between pages with Obsidian links, like `[[Agent Skills]]`, or `[[Agent Scan|MCP-Scan]]` when a page covers a topic under another name.
- Use standard Markdown links for everything else, such as resources and blips.
- **Some topic names aren't legal file names.** A name is illegal if it breaks under Obsidian or any common OS (macOS, Windows, Linux):
  - it contains a character that Obsidian rejects in file names, `* " \ / < > : | ?`, or one that breaks Obsidian links, `# ^ [ ] |`
  - it starts with a dot, which hides the file on macOS, on Linux and in Obsidian
  - it ends with a dot or a space, which Windows strips
  - it's a name that Windows reserves, such as `CON`, `PRN`, `AUX`, `NUL`, `COM1` or `LPT1`

  Blips like these exist, so check every new page's name. When it's illegal, pick a file name as close to the topic's name as you can that has nothing illegal in it, and link the page everywhere with the topic's name as the alias. There's no fixed mapping: usually `/` becomes a dash, but some names need judgment. For example, `mattpocock/skills` is `mattpocock-skills.md`, linked as `[[mattpocock-skills|mattpocock/skills]]`; `C#` could become `C-sharp`, `#metoo` could become `hashtag-metoo`, and `.NET Aspire` could become `dotNET Aspire`.
- **Use straight single quotes in file names.** These characters all become `'`:

  | Character | Example topic | File name |
  | --- | --- | --- |
  | `’` `‘` | `Event API’s` | `Event API's.md` |
  | `“` `”` | `VCS with “implicit workflow”` | `VCS with 'implicit workflow'.md` |
  | `"` | `Use "remote native" processes and approaches` | `Use 'remote native' processes and approaches.md` |

  Link these pages by their file name, with no alias.
- **Keep file names within 100 characters**, so that paths stay well within the 260 characters Windows allows by default. When a topic's name would make a longer file name, shorten it as close to the topic's name as you can, and link the page everywhere with the topic's name as the alias, as you would for an illegal name.
- **Don't clash with project files.** Obsidian resolves a link like `[[AGENTS.md]]` to a file with that exact name anywhere in the vault, such as the project's own `AGENTS.md`, before it looks at `AGENTS.md.md` in `pages/`. When a topic's name, or its name plus `.md`, matches the name of a file outside `pages/`, pick a different file name, usually by turning the dot into a dash, and link the page everywhere with the topic's name as the alias, as you would for an illegal name. For example, `AGENTS.md` is `AGENTS-md.md`, linked as `[[AGENTS-md|AGENTS.md]]`. The same holds the other way around: when you add a project file whose name matches an existing page, rename the page and update its links.
- **A topic always keeps the same file name**, except when it has to be renamed because of a clash with a project file. Links can point to a page that doesn't exist yet, so before you pick a file name for an illegal, long or clashing name, search the pages for links that already show the topic's name as an alias, and reuse their file name.

## Wiki rules

- Pages must work well together. Before you write a page, look at the existing pages in the `pages` folder. If the new topic is related to one of them, link to it. Assume what the earlier page covers instead of repeating it, avoid reusing its resources, and build the exercises on the earlier page's exercises when that makes sense. Keep one page per topic: two tools that your sources list separately get two pages.
- Treat the pages as a wiki: link material, don't duplicate it. When two topics overlap, put each resource, exercise or explanation in the one page where it fits best, usually the page whose topic is about it. In the other page, add a short explicit pointer that says what it will find there (for example, "Mapping the trifecta across your whole setup is covered in [[Toxic flow analysis for AI]]"). Make an exception only when removing the material would leave a big hole in a topic. In that case, keep a brief version (one resource or a one-line recap) and link to the full treatment.
  - This works in both directions. When you write a new page, check whether existing pages already cover its material. If one does, move that material into the new page, even if the learner has already ticked it off: move it as it is, still ticked, so their progress stays. Replace the moved material with a pointer, and fix any prerequisites that no longer hold.
  - If a related topic has no page yet, an existing page can cover it briefly. When that topic gets its own page, apply the rule above.
- **Pages don't depend on the wiki itself.** The wiki's folders, files, skills and scripts can change, and a clone of the wiki can change them in its own way, so a page that relies on them can break without anyone noticing. Never build an activity or a statement on them, as in "this repository has no `CLAUDE.md`" or "count the ticked items in `Thoughtworks Radar/`". Set exercises in the learner's own projects, or in a setup that the exercise describes in full.
- **Call the Hold ring "Caution".** The Radar renamed Hold to Caution in April 2026 (volume 34), and older editions still say Hold. Pages use the current name, so that the learner can search them by ring: a page's **Ring** field says "Caution", with nothing else. Text that tells history can keep the name of its time, like "the Radar put it on Hold". Where that could confuse the learner, add "(currently Caution)", usually once per page at most.
- **Structural links go to pages, not sources.** A structural link is one that helps the learner find their way between topics, such as a list of related topics, a series list, or an entry in an index file (for example, a hypothetical `Index.md` listing all topics). Make that link a wiki link (except in the generated index pages, see [Index pages](#index-pages)) to the topic's page, even if the page doesn't exist yet, and don't add a second link to the topic's blip next to it. Link to the blip itself only when the learner needs to read it, such as in the page's metadata or in an activity that asks the learner to read the blip.

## Index pages

`Blips by year.md`, in the root, lists every page under each year when its blip appeared in the Radar. The script `skills/radarwiki/scripts/blips_by_year.py` generates it: never edit it by hand. Whenever you add pages or change them, including for a new Radar edition, run `python3 skills/radarwiki/scripts/blips_by_year.py` from the root. The script takes the years from the blip timelines in `.radar-cache.json`, so a page whose blip isn't there is left out, and the script reports it: tell the learner.

The index has to work without Obsidian, so readers can browse it on GitHub too. Each year is a `<details>` block, which collapses on GitHub and in Obsidian. Inside it, the links are HTML, like `<a class="internal-link" data-href="pages/Act.md" href="pages/Act.md">Act</a>`, because Obsidian doesn't render Markdown links or wiki links inside `<details>`. The `internal-link` class and `data-href` make Obsidian treat it as a link to a page, with hover preview. GitHub drops them and follows the `href`. As a bonus, Obsidian doesn't count these links, so the index stays out of the graph and the backlinks.

## Research integrity

These rules hold for every page, whatever a page skill or its template says:

- **Find every resource with a live web search, never from memory.** Even when you remember a good resource, search for it. Then fetch each page to confirm that it loads and contains what the page says about it.
  - Some sites, such as Medium, block automated fetches. Don't drop a resource for that reason, and don't add a caveat about it to the page: keep it, and ask the learner to confirm in a browser that it loads.
- **Use only resources that look human-created.** This is a requirement, not a preference: never use content that looks LLM-generated, slop, content farms or SEO filler, even when it looks otherwise good. Some docs, including official ones, read as generated: verbose, overly detailed, meandering. Skip them in favor of a terse, well-structured narrative written by a person.
- Always point to existing human-written or human-curated content instead of writing your own explanations or walkthroughs.

## Keeping up with the Radar

Before you write or revise a page, check that the `Thoughtworks Radar` folder has the latest edition. The folder has one file per edition, numbered by volume, like `034-thoughtworks-radar-2026-april.md`. Run the download script from the folder, because it writes there.

1. **Check the date.** If the newest edition in the folder is less than 25 weeks old, go on with the request.
2. **Check the website.** Otherwise, run `python3 download-script/radar_to_todo.py < /dev/null`. It reads the [Radar archive](https://www.thoughtworks.com/radar/archive) and lists the published volumes, without downloading anything. If none is newer than the folder, go on with the request. While a Radar is late, you'll check on every request, and that's fine.
3. **Ask first.** If there are new editions, tell the learner which ones, and which existing pages they would change: read the blip page of each page, and look for the new editions in its history. Then ask before you download anything or change any page. If the learner says no, go on with the request.
4. **Download the new editions.** Run `printf '<volumes>\n' | python3 download-script/radar_to_todo.py`, with only the new volumes, like `35` or `35-36`. Never select a volume that's already in the folder: its file holds the learner's ticks. The script reads every blip page slowly, so the site doesn't block it. It can take an hour, so let it finish.
5. **Update the README.** Set its sentence on the edition to the newest one, like "Up to date with the Thoughtworks Radar, November 2026 (volume 35)."
6. **Update the pages.** For each page whose blip appears in a new edition, even in the same ring, update everything that depends on the edition: **Radar edition** and **Ring** in the metadata, the current state paragraph and its date, and text that counts or names editions (like "read both versions"). This applies to completed pages too: these changes add no tasks and reset no progress. Leave alone blips that dropped out of the new edition, and don't write pages for new blips unless the learner asks.
7. Go on with the request.

## Maintaining existing pages

- **Update existing pages when needed.** Whenever a change in the system is inconsistent with the existing pages (for example, because the user asked for changes that lead you to update a skill), update the existing pages in the `pages` folder to follow the new version, without waiting for the learner to ask. If an update could be destructive, such as losing progress on a page the learner has started, explain the problem plainly and ask before you make it. Describe the change in natural language, not as a code diff or another proposal that's hard to judge at a glance.

- **Except for changes to a page's style.** The learner edits the page skills and their templates to change the style of the wiki, and there can be hundreds of pages. So a change to a page skill or a template doesn't update the existing pages by itself: update them only when the learner asks. The rules above and below still apply when you do.

- **Keep in-progress pages stable.** When you change a page where some items are already ticked off, preserve the ticked items. Never untick an item without asking the learner. If a change would substantially alter a ticked item, describe the issue to the learner and let them decide.

- **Leave completed pages alone.** A page where every item is ticked off, ignoring optional items (such as "If you have extra time" in a learning plan), is done: don't update it automatically, and don't add new items that would return it to "in progress". This includes the changes that the wiki rules above would make, such as moving material out of the page or updating its structural links. If you think a completed page really needs a change, ask the learner specifically. The one exception is the update for a new Radar edition, in [Keeping up with the Radar](#keeping-up-with-the-radar).
