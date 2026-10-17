# Task W62 — Max level increases everywhere, update times on auto-updated pages, and Lab Rotation in one call

**Model:** Opus · **Size:** L · **Touches:** code facts and repositories for max-level sources, every subject whose calculators cap at a level, `Module:Divinity`, the auto-updated subjects (Pet Mart, Tournament, Leaderboards), `Template:Lab Rotation` and its module

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **This task builds its own repositories and code facts**; a new fact is a shape (the guide). **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub issue #6 on `BigCoight/IdleonWikiBot4.0`, read 2026-10-16:

1. **Max level increases, everywhere**: every way a feature's max level rises past its default (Divinity's blessings past 100 first), from the game's code. Calculators take the raised max; each system's page names its sources in its text. Divinity: list them in The Divines' Blessings part, and lift the 100 cap on the Blessing and Minor Link calculators.
2. **Pages updated on a schedule say so**: every page the GitHub workflow feeds (Pet Mart, Pet Mart/History, the Tournament pages, Leaderboards) shows how often it updates, the last update time and the next scheduled one, from the workflow's schedule and the data's own reading time.
3. **`Template:Lab Rotation` in one call**: one invoke draws the dates, not many manual ones; where two chips or jewels share a date, a tooltip says which one a player sees and why (the game's rule).

4. **Coral Reef pictures from the game** (2026-10-17): `subjects/coral_reef.py` fills the fish and coral pictures from a hand-written list (`FISH_FILES`, `CORAL_FILES`, numbers 0, 2, 3, 4), so 1.23's Molten Edge fish (number 1) draws blanks. Read each fish's and coral's sprite from the game's assets instead, upload the missing ones in wiki naming (the fish as an animated GIF from its frames, like the others; its coral as `Carnation Coral.png`, the name its note gives), drop the hand list, and sort the fish table by POW Required, smallest first (issue #6). Then anything else drawn from a hand-written picture list is listed and moved the same way.

## How it runs

1. **Read-only, a stop**: the max-level sources per system (code lines) and the pages each changes; the workflow's schedule; Lab Rotation's rule for which item shows.
2. **Repositories and facts**, with tests.
3. **Sandbox, change list, the maintainer's go per page set.**

## Acceptance

Each item from the game's code or the workflow's own schedule; issue #6's boxes ticked on merge. **CHECK, DON'T RECALL.**
