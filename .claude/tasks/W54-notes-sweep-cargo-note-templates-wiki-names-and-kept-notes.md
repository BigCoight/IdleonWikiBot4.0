# Task W54 — Notes sweep: Cargo note templates, wiki names, and the notes W52 kept

**Model:** Opus · **Size:** L · **Touches:** `.claude/scratch/notes_audit.py`, code facts and repositories where a note's data has none, subjects and modules whose notes go, every notes page and Cargo note template

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its notes rules ("notes are not a data source"; "a note lives only on its notes page"; "every subject table reads `Data:<Subject> Notes` by default").
**This task builds its own repositories and code facts** (the maintainer, 2026-10-14). **Lean**: fewest calls, batched scripts, short reports. A new fact is a shape first (`/capture`).

## What the maintainer asked (2026-10-14)

> Do another note sweep

Earlier, for W52: "Search for incorrect values too, try reduce as many notes as possible".

## What there is (W52's end, merged 2026-10-14)

2,868 note values on 150 notes pages; the check draws each article with its notes page emptied and fails a note repeating or contradicting the cell; 70 flagged notes kept, each with its reason (`.claude/scratch/W52/notes_kept.json`, `survey.md`). Not yet swept:

- **Cargo note templates** (W52's survey, "Note templates"): TalentNote 80 calls (note 75, max 4, source 2), TomeNote 94 (display 94), TasksNote 52, NPCNote 73 pages, QuestNote 111 on 47 pages, CompanionNote 51 (`inPetMart`, `petMartPrice`, `hasUpgrade`: game data), GemShopNote, SpelunkingNote. Whether each value is a game fact, and whether `render_diff.py` reaches them.
- **Wiki names kept** (survey, "Wiki names"): Farming crops 223, Area labels 140, Boss attacks 21, Worship ranks 17 and totems 8, Coral Reef corals 5, Arcade buckets 6, Skilling 30, Minigames 12, Dungeons 7, Construction 5, Gallery 3. Each checked once more for a game name (item names, a scene's text, a sprite name).
- **Rule remarks kept as "not yet read"**: the bell's improvement chances, what each guild task counts, the Billroy errand's step, room scores, renewal remarks; and W43's ~60 rule remarks (talents about 40, emporium 7, guild tasks 5, Laboratory 5, NPCs 3).
- **Hidden rows and pictures**: Worlds' 17 `hide=1`, 5 replaced pictures, Post Office's empty picture, Alchemy/Vials' 84 `Item <name>` labels.

## What it builds

1. **Every note value classified again**, Cargo templates included: game fact (to draw), contradicts the game (to fix), repeats the game (to delete), wiki name or remark the game cannot give (kept, with its reason).
2. **Incorrect values found and fixed**: the note deleted where the game's value is right; the data fixed where the bot reads wrong.
3. **Game facts drawn**: each into a repository or code fact, the note deleted.
4. **Fewer notes**: before and after counts per page; every kept note with its reason.
5. **The check covers Cargo note templates**: `notes_audit.py` fails on a template value that states or contradicts a game fact, and passes at the end.

## How it runs

1. **Read-only, a stop**: the classification with counts per page and template, the incorrect values, and the plan.
2. **Repositories and facts**, in batches, each with its tests.
3. **Notes pages, templates and modules**, set by set, with the maintainer's go: each page rendering with the same or more information. Templates left without callers are listed for the maintainer to delete.

## Acceptance

- No note or Cargo note value states or contradicts a game fact the code holds; every incorrect value found is fixed.
- The note count is reduced, with every kept note's reason.
- `notes_audit.py` covers the Cargo note templates and passes at the end.
- **CHECK, DON'T RECALL**: every count re-read from its source.
