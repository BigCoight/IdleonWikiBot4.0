# Task W81 — A picture for every row, one index shared by the changelog and the bonus lists

**Model:** Sonnet 5.5 · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21: pictures for everything, in one place both the changelog and the bonus lists read. Measured the same day: the 1.23 changelog draws a picture on 141 of 456 rows (none on Breeding Infinite Territory 50, Menagerie Rank 46, Alchemy Liquid Shop Cost 39, Menagerie Mission 33, Menagerie Unlock 25, Cooking Meal Level Cost 20, Bubba Megaflesh 12, …); `Module:Bonuses/data.json` has no `picture`, `item` or `icon` on 1,551 of 5,506 bonuses (Items 155, Skill Mastery 114, Jelly Operation 89, Alchemy Bubbles 84, Summoning 64, Shiny Pets 62, Spelunking Shop 60, Fountain 60, Exotic Market 58, Research 54, Tesseract 51, …). Arcade rows draw one shared ball where the game draws each bonus its own.

## The work

1. **One picture index in the library**: for every row of every published repository, the wiki file its picture is (keyed by repository and row key), built once per build from the game: the asset index and sprites export (W62, W71), matched to existing wiki files by SHA-1 first, the system's naming rule second (`bonus_systems.toml`'s `picture`). `core/wiki/row_pictures.py` (the changelog) and the bonus subject read it; their own picture logic and `bonus_pictures.toml`'s hand entries move into it or go. A row the game draws no picture for is recorded as such, with the reason, never guessed.
2. **Pictures the wiki lacks** are uploaded by the bot in the wiki's naming, through `wiki-files`, in batches with the maintainer's go (no duplicate: SHA-1 first; embargoes respected). Each system's own icon the game draws per row (Arcade bonuses, Menagerie, Breeding territories, Jelly, Spelunking Shop, Fountain, Exotic Market, Research, Tesseract, Skill Mastery…) is found in the game's sprites.
3. **A check on update day**: `update-checklist` lists rows with no picture and no recorded reason, by system.
4. Re-send the bonus lists and the 1.23 changelog data with the pictures, each dry run diffed against live, with a go.

Coordinate with W79 (changelog rows and keys) and W77 (typed values): this task owns pictures only.

## Acceptance

Every published row has a picture or a recorded reason; the changelog and the bonus lists read one index; the checklist reports a new row without one. **CHECK, DON'T RECALL.**
