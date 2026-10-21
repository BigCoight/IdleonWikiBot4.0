# Task W73 — New sections from the game: Exotic Market limits, Summoning doublers, Gambit and Singularity calculators, portal requirements

**Model:** Opus · **Size:** L · **Touches:** subjects and modules for Farming, Summoning, the Caverns (Gambit), Coral Kid and the world pages; `Module:PortalRequirements`; code facts where none hold the data

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all: reuse W62's `core/wiki/max_levels.py` pattern for "every source of X" lists, and W61's table calculator if it has merged (otherwise `T.atLevel` with `page=true`). A new fact is a shape. **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub issue #8 on `BigCoight/IdleonWikiBot4.0` ("Claude To-Do List (Part 6)"), read 2026-10-21. Each item generated from the game's code:

1. **Farming, Exotic Market**: below the Exotic Market table and above Sticker Depot, a bulleted list of every source of extra weekly purchase limit, with the default starting limit of 4, each linked to its page.
2. **Summoning**: a section on summoning doublers, every source and how many each gives, with a total, as a table.
3. **The Caverns/Underground Overgrowth, The Gambit**: one input (total points) that shows, on each card scaling with Gambit points, the bonus at that many points and the summoning doublers or opals it gives.
4. **Coral Kid**: the Singularity Mode upgrades in a table of their own; and a calculator converting Divinity Points into Singularity Spirals from three fields (Divinity Points, Active Kills, Time Elapsed).
5. **Each world's main page** (e.g. Spirited Valley): a section with a table of every map's portal requirements, noting maps whose lock needs more than one character; reuse `Module:PortalRequirements`.

## How it runs

1. **Read-only, a stop**: each item's code lines (the purchase limit sum, the doubler sources, the Gambit point formulas, the Spiral conversion, the portal locks), drafts on the sandbox at 375 px and desktop.
2. **Facts and subjects**, with invariant tests (the guide: no test names a build).
3. **Publish** each with the maintainer's go, diffed against the live page; tick issue #8's boxes as they go live.

## Added 2026-10-21 (issue #8)

- **The Beanstalk**: a bonus section listing every gold food % source (the % the Beanstalk shows), drawn like the other bonus lists from the stat's formula.

## Acceptance

Each item from the game's code; calculators match the game's formula at a few values checked by hand; no error at 375 px or desktop. **CHECK, DON'T RECALL.**
