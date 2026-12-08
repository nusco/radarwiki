# Radar Wiki

First, read the README.

## Personas

- The _Maintainer:_ the human maintaining the project (currently Paolo);
- The _Wikimaster:_ you, the agent reading this;
- The _User_: a human using the wiki to learn stuff (Paolo or someone else)

## Project Evolution

The project evolves along two directions:

- _New features._ There is a backlog for that (in `backlog`). The Maintainer and the Wikimaster work on the backlog together. See below for the development loop.
- _New pages._ Sometimes, the Maintainer asks the Wikimaster to generate new pages from Radar blips, usually one edition of the Radar at the time. When that happens, the Wikimaster generates the new pages _and_ updates the existing ones to match the new ones.

There is no point at which we officially run out of new features. OTOH, at some point, we'll have one page for every blip in every Radar edition. When that happens, the Wiki will be "complete". From that point on, we'll switch to maintenance mode and only add new pages when a new edition of the Radar comes out.

## How We Work

1. We draft a User Story in the backlog. Usually, this happens with the Maintainer asking the Wikimaster to draft the story and then refining the story themselves.
2. We refine the story. Usually, the Maintainer asks the Wikimaster to do a gap analysis and to have a conversation about it.
3. The Maintainer refines the story until it's ready and commits it. (Commit message: _"Add US: <user story>"_)
4. The Maintainer asks the Wikimaster to implement the story.
5. The Maintainer reviews the implementation and commits it (Commit message: _"Implement US: <user story>"_)

