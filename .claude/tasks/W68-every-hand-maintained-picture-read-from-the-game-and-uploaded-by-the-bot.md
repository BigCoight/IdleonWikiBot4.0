# Task W68 — Every hand-maintained picture read from the game, and uploaded by the bot

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** subjects and repositories naming picture files, `overrides/` picture tables, notes pages' `picture=`/`image=` notes, wiki modules with literal `File:` names, `wiki-files`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first** ("Pictures: wiki names first, bot uploads"). **Lean**: fewest calls, batched scripts, short reports.

## What the maintainer asked (2026-10-17)

> We gotta do a sweep of all hand maintaining images and see if it can be automated too

Found on 1.23: Coral Reef's fish and coral pictures come from a hand-written list (`FISH_FILES`, `CORAL_FILES` in `subjects/coral_reef.py`, numbers 0, 2, 3, 4), so the new Molten Edge fish drew blanks; a pull request (#7, by tomxc) adds number 1 by hand, and `Coral Fishy Orange.gif` does not exist yet. The 5 new coins and 4 new artifacts needed their pictures uploaded by hand the same day.

## What it builds

1. **The sweep, read-only, a stop**: every place a picture name is written by hand, with what it covers and whether the game holds the sprite. Starting points measured 2026-10-17: picture names in 35 Python files under `subjects/`, `repos/` and `core/wiki/`; overrides (`overrides/sprites/*.toml`, `overrides/names/asset_families.toml`, `overrides/layout/asset_groups.toml`, others naming `.png`/`.gif`); 21 wiki modules with literal file names; notes pages setting `picture=`/`image=`/`*_file=`.
2. **Each one automated where the game holds the sprite**: the picture named from the game's asset (as the coins, artifacts and Menagerie icons were), the wiki file found by its content where one exists under another name, and the missing ones uploaded in wiki naming in one `wiki-files` batch (animated pictures as GIFs from their frames, like the reef's fish); the hand list removed. Coral Reef first (with PR #7 merged or superseded).
3. **What stays by hand**, each with its reason (the game has no sprite, or the wiki's own art).
4. **New content needs no hand step**: a new row's picture is found or uploaded by the update-day run (W66's checklist lists missing pictures; this task makes them uploadable in one command).

## How it runs

1. **The sweep**, then the plan, a stop for the maintainer.
2. **Code and uploads** in batches, each upload batch with the maintainer's go (dry run first).

## Acceptance

Every hand-written picture list replaced, or kept with its reason; Coral Reef draws every fish and coral; a dry run on 1.23 finds no missing picture the game has a sprite for. **CHECK, DON'T RECALL.**
