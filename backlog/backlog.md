---
title: RadarWiki — Product Backlog
date: 2026-11-13
status: draft
---

### Read before building

- **gupsammy's `learn-anything` skill**: how it researches and vets sources, and its 80/20 plan shape. The original repo is unreachable. Find it [here](https://github.com/majiayu000/claude-skill-registry-data/blob/a21980a5b576646393ed574f158d7dd92fae4c3f/personal-development/learn-anything-gupsammy-claude-setup-2/SKILL.md).
- **Karpathy's "LLM Wiki" pattern**: the same Obsidian + agent architecture. Its "lint" step is close to `refresh`.
- **Metacademy**: prerequisite graph and time estimates (for LP-7).
- **setchy/thoughtworks-tech-radar-volumes**: blip history data (for PE-2 and PE-3).
- **Wonderland (Obsidian plugin, archived)**: the closest existing click-a-missing-link experience.

# RadarWiki — Product Backlog

## Vision

RadarWiki is a personal wiki of learning plans for Thoughtworks Technology Radar blips, stored as plain markdown on disk.
Unlike AI-generated courses, the plans in RadarWiki point to material created by people: well-regarded courses, popular blog posts, sources you trust.

## Personas

- The _Maintainer:_ the human maintaining the project (currently Paolo);
- The _Wikimaster:_ you, the agent reading this;
- The _Learner_: a human using the wiki to learn stuff (Paolo or someone else)

### Principles

1. **The agent writes the plan; people made the content.** Every linked resource is found through a real search and checked before it goes on the page. The agent never cites from memory.
2. **The pages are the deliverable.** Pages are plain markdown with headings, links and `- [ ]` checkboxes, which I read in Obsidian.
3. **Every plan starts from a Radar blip.** The system is built for the Radar, and generalizing it can wait until there's a real need. The source of truth is the Radar website (its [search pages](https://www.thoughtworks.com/radar/search) and blip pages), not the PDFs. (The two sources can be inconsistent.)
4. **Mostly skills.** The system is skill files, plus a few scripts: the one that downloads the Radar, and the ones that skills keep next to them (like the one that generates "Blips by year").
5. **Never lose progress.** Edits are surgical: changing one item never resets your checked boxes.

### My Backlog

**Keep the README's status current**
As a learner, I want the README's "Current Status" to always say which Radar editions the wiki covers, so that I know which blips I'll find a page for.
- [ ] Whenever the Wikimaster adds or removes pages, it updates the README's "Current Status" in the same change if the coverage it describes has changed: for example, after generating every blip of an edition, or after downloading a new edition whose blips have no pages yet.
- [ ] Notes for refinement:
  - Step 5 of "Keeping up with the Radar" in the radarwiki skill says to set the README's "Up to date with the Thoughtworks Radar…" sentence, but the README has no such sentence. "Current Status" plays that role. Is it one sentence or two?
  - What should "Current Status" say about partial coverage, such as pages added for a learning path from editions that aren't complete? Today it lists only complete editions.

**Show learning time in index pages**
As a learner, I want to see each page's estimated learning time next to its blip in index pages such as "Blips by year", so that I can pick a topic that fits the time I have.
- [ ] Each blip in "Blips by year" (and in the future, other index pages) shows its page's **Time** after its name, like "Act (45m)" or "MCP by default (2h 15m)".
- [ ] Times are in minutes up to 59 ("45m"), and in hours and minutes from one hour on ("1h", "1h 30m", "2h 15m").
- [ ] Times are implicitly estimates. The "~" of the **Time** field isn't shown.
- [ ] The **Time** field comes in two forms: "~1 hour 15 minutes" and "~1.25 hours" (also "~1.5 hours", "~2.5 hours", "~1.75 hours"). The script has to read both. The pages should be made consistent and all use the "1h 30m" format.
  - A page with a **Time** the script can't read should be reported, like a page whose blip isn't in the cache.

**Decide the source of truth for Radar data**
As the Maintainer, I want one documented source of truth for Radar data (which blips are in which edition, with which quadrant and ring), so that the Wikimaster and the scripts stop getting different answers from different copies.
- [ ] TO DECIDE: the external source of truth.
- [ ] TO DECIDE: which local copy, if any, the Wikimaster and the scripts read, and how it's kept in sync with the external source.
- [ ] The decision is written in the radarwiki skill and in principle 3 of this backlog, and every skill step and script follows it.
- [ ] Notes for refinement:
  - Principle 3 already says "the Radar website (its search pages and blip pages), not the PDFs". But the website has two sources that disagree: the search index, which only knows a blip's latest appearance, and each blip page's history timeline, which follows quadrant moves and renames. For example, the April 2025 edition file lists MCP because the search index said so, but MCP's timeline only has November 2025.
  - Today there are three local copies, each refreshed at a different time:
    - The edition files: snapshots from download time. They're never regenerated, because they hold the learner's ticks, so they keep old URLs after moves and renames.
    - `.radar-cache.json`: each blip's current timeline. It's committed and refreshed with every new edition. The script that generates "Blips by year" (`skills/radarwiki/scripts/blips_by_year.py`) reads it.
    - Each page's **Radar edition**, **Quadrant** and **Ring** fields: written by the Wikimaster from the timelines, as prose.
  - External options:
    - Blip pages' timelines: they follow moves and renames, and have known errors.
    - Search index: one call lists everything, but it only has each blip's latest appearance.
    - PDFs: each one is the edition as published, but they're hard to parse, and they can disagree with the website.
    - Something else: for example, the community dataset setchy/thoughtworks-tech-radar-volumes (see "Read before building"), one file per volume. It's easy to parse, but it's not official, and we'd need to check how complete and current it is.
  - Keep a cache, or not?
    - With a cache: it's fast, works offline, gives the same answer every time, and changes show up as reviewable diffs. But it can go stale, and it's one more copy to keep consistent.
    - Without a cache: there's no drift, but every read hits the site. The site blocks fast clients, so reading every blip page takes about an hour, needs a network, and its answers can change between runs.
  - The root problem may be that the edition files mix source data with the learner's progress (ticks). Moving the ticks elsewhere would let the edition files be regenerated from the source whenever it changes. Or the edition files could become the learner's checklists only, and stop counting as data.
  - Affects the "Blips by year" script (which reads the cache), "Move the download script into the radarwiki skill", and the "Keeping up with the Radar" steps of the radarwiki skill.

**Formalize Learning Paths**
Do they work? If so, they deserve their own skill and more detailed instructions.

**Move the download script into the radarwiki skill**
_Technical note, not a real US._
The download script lives in `Thoughtworks Radar/download-script/radar_to_todo.py`. Move it to `skills/radarwiki/scripts/`, next to the skill that runs it, so that all scripts follow the Agent Skills convention and the skill folder is self-contained.
- The radarwiki skill runs the script with a path relative to the `Thoughtworks Radar` folder (steps 2 and 4 of "Keeping up with the Radar"), and says to run it from that folder "because it writes there". After the move, the script must still write the edition files into `Thoughtworks Radar/`, wherever it's run from (for example, with an output folder argument or a path relative to the script).
- The history cache (`.radar-cache.json`) moves with the script. `skills/radarwiki/scripts/blips_by_year.py` reads it, so update its path to the cache too.
- Delete the stale `__pycache__` folders (one in the root, one in `download-script/`). They're already gitignored.

**Browse Pages by Metadata**
Note: this is being implemented piecemeal. For now, "Browse pages by year" replaces the year sorting (but not the possible decision to have the year as YAML metadata in the future, that we might still implement). I'll also need a "main index" at some point.
As a learner, I want to browse and filter the pages by their metadata (quadrant, ring, edition, year, status), so that I can find my way around even when the wiki has thousands of pages in one folder.
- [ ] Every page's metadata (blip, time, Radar edition, quadrant, ring, updated, status) is in YAML frontmatter, not in bullet points in the page body. The template and the existing pages follow the new format, and ticks stay as they are.
- [ ] The repo has a few Obsidian Bases views (`.base` files) over the pages, such as "Tools in Trial", "Pages in progress" or "New in November 2026". They stay correct as rings and statuses change, because no file moves.
- [ ] The README mentions the views.
- [ ] TO DECIDE: which views to ship, and where the `.base` files live.
- [ ] Notes for refinement:
  - This makes the wiki more useful outside Obsidian too. YAML frontmatter is a widely supported standard: GitHub shows it as a table at the top of the file, and anyone can grep or script against it. The `.base` files are an Obsidian bonus that other tools just ignore.
  - The Bases core plugin is already enabled in `.obsidian/core-plugins.json`.
  - Bases can probably filter on the `#undone` tag as it is, but ring, quadrant and edition need properties.
  - Completed pages: the skill says to ask before changing them. Moving metadata to frontmatter changes no content and no ticks, so check with the learner whether it counts.
  - Overlaps with PM-6 (Dashboard), which already says "Bases or Dataview, in a separate Obsidian-only file", and with WL-4, which wants aliases in the frontmatter. "Visualize as Obsidian graph" colors by status tag, so check that it still works if Status becomes a property.
  - Do this before "Organize Pages in Folders" and "Theme Index Pages": it makes them cheaper, and it may make folders unnecessary.

**Organize Pages in Folders**
As a learner, I want the pages split into subfolders, so that I can explore the wiki by hand, in Obsidian or in any other tool.
- [ ] TO DECIDE: whether to do this at all. Thousands of files in one folder are hard to browse, but "Browse Pages by Metadata" may be enough.
- [ ] TO DECIDE: what decides a page's folder.
- [ ] TO DECIDE: the link format.
- [ ] Note: best files organization might be by year
- [ ] Notes for refinement:
  - Folders wouldn't break the links in Obsidian. Obsidian finds `[[Beads]]` by file name, whatever folder the file is in, as long as the name is unique, and the naming rules already make every topic's file name unique. Obsidian also updates links when you move a file.
  - But folders hurt portability. `[[Beads]]` is already Obsidian syntax (GitHub shows it as plain text), and today a reader without Obsidian can still follow a link by hand, because every page is at `pages/<name>.md`. With subfolders, that reader has to search for the file. The flat folder is what keeps the wiki readable outside Obsidian.
  - A file can live in only one folder, but a topic has several facets. The ones you'd most want to sort by, ring and status, change all the time, so folders by ring would mean moving files every edition, which makes noisy diffs. Quadrant is the only fairly stable choice, and even a quadrant can occasionally change (litellm moved). Four folders of about 1,000 files each doesn't help much.
  - Sort by something that never changes: the edition where a blip first appeared (`pages/2010/`, `pages/2026/` and so on). That also gives a "by hand" reader a timeline to browse.
  - Switch to relative Markdown links (`[Beads](../2026/Beads.md)`). Obsidian can write these instead of wiki links (Settings → Files and links). They work on GitHub and in any editor, so folders stop hurting portability. The cost: moving a file means updating every link to it. Obsidian does that automatically, but agents and other editors don't. It would also be the biggest migration of the three ideas (with "Browse Pages by Metadata" and "Theme Index Pages").
  - The link format decides whether folders are cheap or costly, so decide on it first.
  - Affects the "Naming and links" and "Structural links" rules in the radarwiki skill, the WL epic (stubs created by clicking a missing link land in Obsidian's default folder), and "Manage homonymous blips".

**Automate tagging**
_Note: to be refined._
Maintaining #undone/#wip/#done by hand is error-prone and annoying. Is there an easy way to do it automatically? (Probably deserves a deterministic program, but where do we hook it? Git hook or elsewhere?)
- Switch the tagging naming convention from #undone/#wip/#done to #todo/#doing/#done, that is more standard.
- Also change the coloring rules in the graph to match the new tags.

**Re-evaluate timing estimates**
My "3x" rule is probably overdone for things such as conf videos. See the "ATOM" blip for an example: it's short, but the presence of a 1-hour conf talk makes it 3.5 hours, that is definitely overestimated. Maybe "2x" would work better, or maybe I should have more specific rules for reading/watching/etc.? 

**Manage homonymous blips**

As a learner, I want to distinguish different blips that have the same name, to avoid confusing different topics.
- [ ] Examples:
          https://www.thoughtworks.com/radar/search?q=gremlin
          https://www.thoughtworks.com/radar/search?q=zap
- [ ] The Wikimaster disambiguates the blip name by adding its quadrant as a qualifier in the page file name:
        - "Gremlin (Tools)"
        - "Gremlin (Languages & Frameworks)"
- [ ] If the quadrant isn't enough to disambiguate, the Wikimaster adds the year that the blip appeared:
        - "Blip Name (Quadrant, Year)"
- [ ] If a new blip conflicts with an earlier blip, the Wikimaster goes back and adds qualifiers to the earlier version of the blip. It also updates all the links to the earlier version of the blip.
- [ ] The same rules apply if two blips differ only by capitalization. In this case, the file names keep the capitalization of the blip, but also qualify it, because (for example) "ZAP" and "Zap" count as homonym on a Mac, where ZAP.md and Zap.md would normally be the same file. (This is different from the capitalization rules in "Curate Updated Blips", that covers blips whose name changed.)
        - "Zap (Languages & Frameworks)"
        - "ZAP (Tools)"
- [ ] In case of ambiguous request from the Learner, the Wikimaster asks for detail. If the learner asks to "update the Gremlin plan", the Wikimaster asks which Gremlin. The skill now says that a blip under the name you used is the blip, which doesn't settle it when there are more than one.
- [ ] If the Wikimaster is asked to create a plan on a blip that has an omonymous other blip, it qualifies the name even if the other blip has no plan yet, so the file doesn't need to be renamed later.
- [ ] Quadrants can change. If a blip moves, as litellm did, its file name goes stale. A short description, like "Gremlin (chaos engineering)", would avoid that, so it's worth keeping as an alternative.
- [ ] So, notes for refinement:
  - ZAP (OWASP security proxy) and Zap (Go logging library) differ only by capitalization, so they collide as file names on case-insensitive file systems. They aren't a capitalization rename: those are one blip, and these are two.
  - If a request is ambiguous, like "a plan on Gremlin", the maintainer asks which blip I mean.
  - Decide whether to disambiguate from the first plan, even if the other blip has no plan yet.
  - A blip can change quadrant, which would make a quadrant-based name stale. A short description of the topic is an alternative.
  - "(language)" doesn't work as a short label for every blip: Zap is a Go logging library, so "Zap (language)" would be wrong. "(framework)" or "(library)" would fit it better. If the short form has to be chosen per blip, it's close to the short description alternative.
  - `tools/gremlin` is a SaaS tool for chaos experiments. `languages-and-frameworks/gremlin` has no description on its page, and is probably the graph query language.

**Generate Page from Template**

_Note: Some criteria here are obsolete after the implementation of "Organize the Know-how as Skills". We need to review it and complete it. (In particular, we must review the template and rules and update the existing pages.)_

As a learner, I want the Wiki pages to be generated from a template, so that I can easily change their style and get consistent results.
- [ ] The wiki should have a place to put templates. This place should contain a template for a page that describes the general structure and the content of each section.
- [ ] The natural language instructions to generate plans in the SKILL.md should move to the template so that they're easy to read and change for a human user, and harder to miss for an agent maintainer.
- [ ] The split: the template says what a page looks like and contains (metadata, sections, levels, labels, time estimates, preferences). The skill keeps the process: finding the blip, keeping up with the Radar, maintaining plans, wiki rules, and research integrity (live search, fetch every page, human-made content only).
- [ ] After manual review by Paolo, the existing plans should be re-validated against the template and, if necessary, changed.
- [ ] Templates live in a `templates/` folder in the vault. Only the agent uses them: no Obsidian templating (no Templates or Templater plugin, no Obsidian-generated skeletons).
- [ ] The instructions in the template are visible (for example, callouts), not hidden comments, so I can read them and edit them to personalize the wiki's style.
- [ ] All the learning preferences (default length, pace, trusted and avoided sources, link style) move to the template, too. We'll learn over time which pieces sit better in the skill.
- [ ] The template also covers the `*Assumption: …*` and `*Time budget: …*` lines (where they go and how they look), and a **Status** metadata field with one of `#undone`, `#wip` or `#done`. The agent writes `#undone` in new plans and never changes the field afterwards: only I do, on my study branch.
- [ ] When re-validating, completed plans follow the existing rule: ask me before any change, structural or content. In-progress plans keep their ticks.
- [ ] Changing the template doesn't automatically update the existing pages. I ask for that when I want it.
- [ ] Obsidian's core Templates plugin is disabled.
- [ ] The README's "Structure" section mentions the template.

**Visualize as Obsidian graph**
As a Learner
I want to visualize the Radar Wiki as a graph in Obsidian
So that I can plan and track my progress.
- [ ] The repo contains an Obsidian graph configuration that shows all the `.md` pages in the `pages` folder.
- [ ] Pages that are tagged as #done show up green. Pages tagged as #wip show up orange. Pages with any other tag (including #undone) are grey.
- [ ] The README explains how to manage the graph and shows an image example.
- [ ] The graph links show up as undirected.
- [ ] The graph hides unresolved links (links to pages that don't exist yet).
- [ ] The graph parameters result in a graph that is relatively readable even with a lot of nodes.
- [ ] TO DECIDE: How do we avoid cluttering diffs? ( current best option: an `obsidian-integration` folder with instructions, a brief one-line mention in the `README`)
- [ ] TO DECIDE: Any other comments from the agent worth discussing?

**Update Plan for Returning Blip**

When the wiki maintainer updates the wiki to a new edition of the Radar, if there are returning blips, it might pay to try and refresh the learning plans for those blips. (The rationale is that if a blip is returning, then it's likely important, and there might be fresher, more relevant and higher quality material out there for it). A good test bed is _Toxic Flow Analysis_ in the Nov 2026 Radar.

**Refresh Underexplained Blip**

Some blips in the Radar can be new enough that the maintainer cannot find good material out there. In the Nov 2026 Radar, that happened for Semantic review of AI-edited prose, AI-accelerated shadow IT, AI-driven documentation sprawl, Agent pipeline responsibility and the hands-on half of Anchoring coding agents to a reference application. Design a mechanism to return to these "underexplained" blips later, when the Internet might provide material to flesh out the blip's learning plan.

**Retry Failed Pages**

It happened with felonybench and PluginEval. Add instructions for retrying.
Related: MITRE ATLAS generates pages on the fly, and the agent doesn't run JavaScript, so it comes out nearly empty. Find a solution. Probably: "This session has a Playwright browser available, from the Vaadin plugin. It's a real headless browser: it runs JavaScript, can wait for a page to finish loading, and can take a snapshot of the page. I didn't use it, and I should have tried it before passing these back to you."

**Curate Updated Blips**
As a learner, I want updated Blips to be consistent in the Wiki, so that I avoid duplicated pages and missing information.
- [ ] If a blip appears in different editions of the Radar, recap its history when you write its learning plan, telling me in which Radars it appeared and in which rings, according to the Radar website. For example, it's interesting to me that a blip moved from "Trial" to "Adopt".
- [ ] Hold and Caution are the same ring, renamed in April 2026. In a blip's history, keep the name each edition used, but don't present a change from Hold to Caution as a move.
- [ ] If the blip of an existing learning plan is renamed, use the latest name for the learning plan and in other Wiki pages that refer to it, but also add a note about the renaming. (Examples of this kind of change: `aws-bedrock-agentcore` became `amazon-bedrock-agentcore`, and `local-coding-assistants` became `local-coding-models`.)
- [ ] One special case of renaming: if the blip of an existing learning plan is renamed in capitalization only, just rename it in the learning plan (both in the file name and the content) and other Wiki pages that refer to it, but don't worry about adding a note. This is probably a typo that was later fixed.
- [ ] If the blip of an existing learning plan is moved to another quadrant, just tell me in the appropriate metadata section in the learning plan. (Example of this kind of change: `litellm` moved from `languages-and-frameworks` to `platforms`.)
- [ ] A new learning plan uses the blip's current name and quadrant from the Radar website, with no note about changes that happened before the plan existed.
- [ ] The edition files in the `Thoughtworks Radar` folder are not regenerated or corrected to match the website.
- [ ] Edition lists already in existing learning plans stay as they are, even if the website disagrees with them (for example, the plans that list MCP as "Apr 2025, Nov 2025"). New or updated text follows the website.
- [ ] Blips that the Radar lists as separate stay separate, even if they seem to be the same topic (see "Manage aliased blips").

**Manage aliased blips**
As a learner, I want to tell the maintainer that two blips are aliases of each other, so that I can resolve the redundancy (_somehow_).
- [ ] We should decide how discovery (when possible), notification and the fix happen. The canonical case is https://www.thoughtworks.com/radar/tools/mcp-scan that became https://www.thoughtworks.com/radar/tools/agent-scan, so two separate blips (both still living) but one actual topic. Arguably, the old name's plan should point to the new name's plan, or some other wiki-ish solution.
- [ ] We should decide what happens to the older blip's learning plan: it could not exist, exist and point to the newer blip's plan, or be an alias linked to it. The canonical case is https://www.thoughtworks.com/radar/tools/mcp-scan, which became https://www.thoughtworks.com/radar/tools/agent-scan: two separate blips, both still live, but one actual topic.
- [ ] Notes for refinement:
  - The Radar doesn't always reveal an alias. Nothing on the MCP-Scan or Agent Scan pages connects them. That link came from researching the tool.
  - Some blips do mention a former name, which could help discovery, but each case needs judgment. Candidates:

    | Earlier blip | Later blip | Text in the later blip | Same topic? |
    |---|---|---|---|
    | Azure Cognitive Search | Azure AI Search | "formerly known as Cognitive Search" | Yes |
    | Snowplow Analytics & Piwik | Matomo | "formerly Piwik" | Partly: the old blip covered two tools |
    | Presto | Trino | "previously known as PrestoSQL" | Unclear: needs judgment, because Presto and PrestoSQL aren't quite the same thing |

  - Until this is done, a request for a plan on the older blip creates a separate plan.
  - The `[[Agent Scan|MCP-Scan]]` link example in `SKILL.md` may need revisiting.
  - An old alias can also appear in a blip's "Related blips". For example, the MCP blip lists MCP-Scan, which its page currently links as `[[Agent Scan|MCP-Scan]]`.

**Visualize progress in graph**
As a learner I want to visualize the learning plans in the Obsidian grap with different color to see which ones I completed.

**Verify links**
As a learner, I want every link checked before it lands on the page, so that I never hit an invented or dead link.
- [ ] The agent fetches each URL and confirms it loads and matches its description.
- [ ] A mechanical link-check script runs as a required final step, independent of the model.
- [ ] Any link that can't be verified is removed or clearly marked as unverified.

**Find Exact Timing in Audio/Video Sources**

Wikimaster: "I didn't verify the exact start and end times of the podcast excerpts in Grilling and Production-aware coding agents."
Then, when asked to elaborate:
Wikimaster: "I can't listen to audio. What I can do is check timings from text:
- Chapter lists. I had the Pragmatic Engineer timestamps but didn't use the one after "The wayfinder skill" to find where the excerpt ends. That's a plain miss on my part.
- Episode length. Audio players and YouTube pages show it once the page renders, which Playwright can do.
- Transcripts. Many podcasts publish one, and YouTube has captions. With a transcript I can confirm where a topic starts and stops, not just guess from chapter titles.
  
  The one case I can't check is an episode with no chapters and no transcript. There I could only give the total length."

**Theme Index Pages**
As a learner, I want hand-written index pages that group related topics by theme, so that I can follow a curated path through the wiki.
- [ ] Index pages cover themes that no metadata property describes, like "Securing coding agents" or "The MCP ecosystem".
- [ ] TO DECIDE: when to start (once there are enough pages to group), where the index pages live, and who proposes and maintains them (the learner, the Wikimaster, or both).
- [ ] Notes for refinement:
  - An index by quadrant, ring or edition would duplicate a Bases view (see "Browse Pages by Metadata"), and it would go stale unless something regenerates it. Hand-written indexes are worth it for curated themes.
  - Index pages are plain Markdown, so they work for everyone, in or out of Obsidian.
  - The radarwiki skill already plans for an index file ("Structural links go to pages, not sources"), with a hypothetical `Index.md` as its example.

## Epic: Wiki linking
_TODO: generated. select and roll into the general backlog_

First, check out how LLM Wiki does it:
https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
https://llm-wiki.net/

**WL-1 · MVP: Link the first mention**
As a learner, I want the first mention of each related topic to be a link, even if that topic has no page yet, so that the wiki grows as I explore.

Note: this should probably be scoped down to blips only. I changed my mind on allowing non-blips pages. (It's called "RadarWiki" after all, so it's better to keep the scope tight.)

**WL-2 · MVP: Clicking a missing page gets a plan**
As a learner, I want to click a link to a topic that has no plan and get one, so that I can follow my curiosity.
- [ ] In Obsidian, clicking the link creates a stub (`status: pending`).
- [ ] I ask the agent (e.g. in a sidebar) to fill it in. It asks for length and pace only if my learning preferences don't decide them.
- [ ] The finished plan replaces the stub at the same path, so existing links keep working.

Note: potential bug. Check that when you click on a link named, for example, `Node.js`, Obsidian creates a file with the correct name, like `Node.js.md`–or maybe roll this into the policy for tweaking file names, if it's not there already (`Node-js.md`?).

**WL-3 · MVP: Fill all pending pages**
As a learner, I want to say "fill all pending plans," so that I can click around freely and generate everything later.
- [ ] The agent finds empty or pending stubs and links to pages that don't exist yet.
- [ ] It lists them and asks before generating more than a few.

**WL-4 · MVP: No duplicate topics**
As a learner, I want one page per topic, so that `[[Claude Code]]` and `[[claude-code]]` don't become two different pages.
- [ ] Each page has a canonical title, with aliases listed in its frontmatter.
- [ ] Before writing a link, the agent checks existing titles and aliases.

**WL-5 · Later: One-click generation**
As a learner, I want clicking a missing page to start generation directly, with a quick length/pace menu, so that I don't need to switch to the agent.
- [ ] Possible approach: a Templater script shows the menu, then runs the agent headless. The page fills in after a delay.

---

## Epic: Progress and maintenance
_TODO: generated. select and roll into the general backlog_

**PM-2 · MVP: Tweak one item**
As a learner, I want to ask the agent to change a single item, for example an exercise I can't complete, so that I'm not stuck.
- [ ] The agent can make the item easier, change it, or replace it with an alternative.
- [ ] Only that item changes. Every checked box elsewhere stays as it was.

**PM-3 · MVP: Edits never rewrite whole pages**
As a learner, I want the agent never to regenerate a whole page when I ask for a change, so that my progress is never lost.
- [ ] The rule appears in every workflow that edits pages, not only in agent-wide instructions.

**PM-4 · Next: Refresh a plan**
As a learner, I want to refresh existing plans, for example when a link breaks, so that old plans stay usable.
- [ ] Re-checks every link and replaces dead ones with equivalent human-made sources.
- [ ] Updates the "current state" paragraph and the `last-verified` date in the frontmatter.
- [ ] Keeps all progress.

**PM-5 · Next: Find dead links across the wiki**
As a learner, I want a link checker that scans the whole wiki without using the model, so that I know which plans need a refresh.

**PM-6 · Later: Dashboard**
As a learner, I want an overview of plans in progress, completion percentages, pending stubs and stale pages, so that I can decide what to study next.
- [ ] Kept in a separate, Obsidian-only file (Bases or Dataview), so plan pages stay portable.

**PM-7 · Later: Scheduled refresh**
As a learner, I want stale plans re-checked automatically (e.g. monthly), so that maintenance happens without my asking.
