# Task W22 — 1.26 leftovers: Worlds page errors, the picture plan's two bugs, and what Module:Bonuses doesn't yet show

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M. Four small, separate fixes, each with its cause already found.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

The 1.26 send (2026-12-14). W20's report and the master session's check of [[Worlds]].

## The work

1. **Worlds shows about 100 errors from `Module:Worlds`.**
   - `Data:Worlds Notes` has `TableNote features|<place>/<feature>` rows that set `name`. The module refuses these: a name belongs on `Module:Worlds/names.json`.
   - `Module:Worlds/names.json` holds entries that match no row: Balloon Bay/CoralBoi, Pet Park/Doggy, Sushi Perimeter/SushiKitchen, Trench Precipice/ButtonG and more.

   Fix it:
   - Move each note's name into `names.json`, if the bot doesn't already draw that name from the game.
   - Drop the stale `names.json` entries, or re-key them to the feature id the 1.26 data uses.
   - Empty those note rows.

   Build on the live pages; other editors change them. The page must parse with no error.
2. **`wiki-files --new-art` plans one file name twice.** `Evermine Nametag.png` is named by two assets, so the second upload would overwrite the first. The plan must refuse a duplicate target name. Pick one asset by a rule, for example the item's own icon over a variant, and report the other. Add a test.
3. **`wiki-files --new-art` names a PNG `.gif`.** `File:Ore Muncher Idle.gif` was planned from a PNG, and the upload refused it for a MIME mismatch. Name a file by its real format. An animation goes through `wiki-animations` as a real GIF. Fix the plan, add a test, then upload Ore Muncher Idle with a go.
4. **`Module:Bonuses` doesn't show two fields the data now carries.**
   - `effectNote` is the generated note on 27 rows whose game text differs from the effect.
   - `readsSave` marks a value that comes from the player's save: Card Sets, the Resource Fund.

   Show `effectNote` in the Notes column W8 added. For `readsSave`, show the mark as "(your value)" or similar, not a bare `{`. Build on the live module and sandbox it.

## Acceptance

- Worlds parses with no error, and `Data:Worlds Notes` holds no names.
- Both picture-plan bugs have tests, and Ore Muncher Idle is on the wiki.
- `Module:Bonuses` shows both fields, sandboxed at 375 px and on desktop.
- The maintainer's go, typed in this session, before each write.
