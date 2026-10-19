# Task W62 — Read from the game, not by hand: max levels, pictures, update times, Lab Rotation, and bugs for Lava

**Model:** Opus · **Size:** L · **Touches:** code facts and repositories for max-level sources, every subject whose calculators cap at a level, `Module:Divinity`, the auto-updated subjects (Pet Mart, Tournament, Leaderboards), `Template:Lab Rotation` and its module

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **This task builds its own repositories and code facts**; a new fact is a shape (the guide). **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub issue #6 on `BigCoight/IdleonWikiBot4.0`, read 2026-10-16:

1. **Max level increases, everywhere**: every way a feature's max level rises past its default (Divinity's blessings past 100 first), from the game's code. Calculators take the raised max; each system's page names its sources in its text. Divinity: list them in The Divines' Blessings part, and lift the 100 cap on the Blessing and Minor Link calculators.
2. **Pages updated on a schedule say so**: every page the GitHub workflow feeds (Pet Mart, Pet Mart/History, the Tournament pages, Leaderboards) shows how often it updates, the last update time and the next scheduled one, from the workflow's schedule and the data's own reading time.
3. **`Template:Lab Rotation` in one call**: one invoke draws the dates, not many manual ones; where two chips or jewels share a date, a tooltip says which one a player sees and why (the game's rule).

## How it runs

1. **Read-only, a stop**: the max-level sources per system (code lines) and the pages each changes; the workflow's schedule; Lab Rotation's rule for which item shows.
2. **Repositories and facts**, with tests.
3. **Sandbox, change list, the maintainer's go per page set.**

## Acceptance

Each item from the game's code or the workflow's own schedule; issue #6's boxes ticked on merge. **CHECK, DON'T RECALL.**

---

## Merged in: W68 — Every hand-maintained picture read from the game, and uploaded by the bot


### What the maintainer asked (2026-10-17)

> We gotta do a sweep of all hand maintaining images and see if it can be automated too

Found on 1.23: Coral Reef's fish and coral pictures come from a hand-written list (`FISH_FILES`, `CORAL_FILES` in `subjects/coral_reef.py`, numbers 0, 2, 3, 4), so the new Molten Edge fish drew blanks; a pull request (#7, by tomxc) adds number 1 by hand, and `Coral Fishy Orange.gif` does not exist yet. The 5 new coins and 4 new artifacts needed their pictures uploaded by hand the same day.

### What it builds

1. **The sweep, read-only, a stop**: every place a picture name is written by hand, with what it covers and whether the game holds the sprite. Starting points measured 2026-10-17: picture names in 35 Python files under `subjects/`, `repos/` and `core/wiki/`; overrides (`overrides/sprites/*.toml`, `overrides/names/asset_families.toml`, `overrides/layout/asset_groups.toml`, others naming `.png`/`.gif`); 21 wiki modules with literal file names; notes pages setting `picture=`/`image=`/`*_file=`.
2. **Each one automated where the game holds the sprite**: the picture named from the game's asset (as the coins, artifacts and Menagerie icons were), the wiki file found by its content where one exists under another name, and the missing ones uploaded in wiki naming in one `wiki-files` batch (animated pictures as GIFs from their frames, like the reef's fish); the hand list removed. Coral Reef first (with PR #7 merged or superseded).
3. **What stays by hand**, each with its reason (the game has no sprite, or the wiki's own art).
4. **New content needs no hand step**: a new row's picture is found or uploaded by the update-day run (W66's checklist lists missing pictures; this task makes them uploadable in one command).

### How it runs

1. **The sweep**, then the plan, a stop for the maintainer.
2. **Code and uploads** in batches, each upload batch with the maintainer's go (dry run first).

### Acceptance

Every hand-written picture list replaced, or kept with its reason; Coral Reef draws every fish and coral; a dry run on 1.23 finds no missing picture the game has a sprite for. **CHECK, DON'T RECALL.**

---

## Also: issue #2's open bugs, investigated for Lava (read 2026-10-19)

Each traced in the game's code and written up on issue #2 (what the game says, what it does, the code line, the fix), posted with the maintainer's go:

- The Clamworks +10 Kattlekruk Bubbles worker-compensation reward does not apply to the daily bubbles.
- `Average Mana Potion` disappeared from every mob drop table around World 7's release.
- Many land rank EXP bonuses (all the Exotic Market upgrades and the talent) do not apply to the land rank EXP formula.

---

## Also: every override's claim about the game, tested (the maintainer, 2026-10-19)

Overrides (`idleonwikibot/overrides/`, 79 files) hold hand claims about the game: names the game lacks, rows called filler or placeholders, counts, positions, unused indexes. The Spelunking chapters override called chapter 7 the game's padding, so 1.23's Chapter 7 was dropped. Sweep them as the notes were swept: each claim the game's data can check gets a test or a check in its repository that refuses or reports when a build contradicts it; each claim the game holds itself is read from the game and the override entry removed; the rest kept with their reason.

---

## Also from issue #6 (read 2026-10-19, later)

- Farming, List of Seeds: whether the Medal Seed's requirement includes Level 120, from the game's code; show only the real requirements.
- Spelunking, Lore Bosses: SCP 4745's image upscaled to the other bosses' size (with the picture sweep).
- Skillingbonus: keep turning "Not yet read from the game" bonuses into read ones, with their category and stacking.
- Cooking, Ribbon Sources: every source from the game's code, generated (a table, not a hand list).
- The Caverns, Hole Bonuses: beside Bucket Fill Rate, tables for Villager EXP, Bell Ring & Ping Rate, Harp Note Gain, Daily Lamp Wishes, Jar Rupie Value, Gambit Points, Monument AFK Gain, Fountain Currency, Fountain Fill Rate (regular, marble and rubber ducky fill).
- Construction, Trimmed Construction Slots: Trimmed Slot Sources as a table read from the game's code, missing sources added.

---

## Also: game text against game effect, shown and found (Eleven via the maintainer, 2026-10-19)

When a description and the code that applies it disagree (a ring labelled "% All Stats" the code does not apply to all stats; Killroy's Skull Shop offers printing a multiplier the code uses as a percentage, issue #2), the page shows the value the code applies, keeps the game's text, and carries a generated note explaining the mismatch (what the text says, what the code does, the rule). The guide's rule says how.

**Finding them automatically**: the bonus flow (`StatBonusRepo`, the stacking reader) already knows which stats each bonus term reaches and how it stacks. Compare that with what each description claims (the stat it names, `%` against `x`, "all" against a list) and list every disagreement for review: each confirmed one gets its note, and its write-up on issue #2 with the maintainer's go. Run it on every build, as part of the update-day checklist (W66).

---

## Running beside W66

W66 (update tooling) is running and builds the update-day checklist. Add the game-text mismatch check to that checklist only after W66 has merged (merge `main` then); until then, build the check as its own command. Agree with W66 before touching the send path or `core/wiki/update_checks.py`.
