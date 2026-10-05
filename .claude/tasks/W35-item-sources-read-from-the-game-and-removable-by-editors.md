# Task W35 — Item sources read from the game, and removable by editors

**Model:** Opus · **Size:** L · **Touches:** `repos/item/Sources/` (`ItemSourceRepo` and its routes), the item subject and its data page, `wiki/Module_ItemSources.lua`, `wiki/Template_ItemWrittenSourceStore.wiki`, the item pages' `{{ItemWrittenSourceStore}}` calls

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**
**This task builds its own repositories and code facts** (the maintainer,
2026-10-05: "w35 can").

## What the maintainer asked

> Is there a way to modify the Type column via a template or note? I don't
> like it saying "Noted by an editor" [...] Can we not get these sources from
> the game now

Decisions, 2026-10-05: W35 may build repositories; **dungeon sources are in
scope** (they were parked as "no source"); **an editor can remove a source the
bot read** (the parked W4, folded in here).

## What there is, measured 2026-10-05

- **`WrittenSourceData`**: 1,473 hand-written sources on 809 pages
  (`{{ItemWrittenSourceStore}}`). 980 have no `Category`, so the Type column
  says "Noted by an editor" (`written_kind` in `Module:ItemSources`).
- **About 365 of the 1,473 are sources the bot already reads**: the
  written row only relabels them (same item, the source's words found in a
  read source).
- **The bot's routes** (`ItemSourceRepo`, 1.22): Drop 4,339, Quest 595,
  Recipe 410, Code 329, Custom 305, Vendor 149, GemShop 110, PostOffice 88,
  Bundle 50, TaskUnlock 48, FlurboShop 15, AnvilProduce 14, WeeklyShop 9,
  Refinery 9, SkullShop 8.
- **Where the written rows point, and what the bot has but does not route**:

  | Written rows to | Rows | Already read | Repositories that exist |
  | --- | ---: | ---: | --- |
  | Gem Shop | 232 | 120 | `GemShopItemRepo` |
  | Alchemy | 137 | 93 | vial and liquid shop repositories |
  | Events (Giftmas 105, Anniversary 86, Summer Break 52, Valentslimes 50, Falloween 28, Easter 13…) | ≈340 | 8 | event box, event shop lineup and history repositories |
  | Card packs (Eternal 49, Galaxy 40, Ancient 38, Newbie 33, Smolderin 32, Dungeon 23) | ≈215 | 0 | `CardPackRepo` |
  | Obols | 72 | 13 | obol rarity and rule repositories |
  | Dungeons, Dungeon Loot Dice | 86 | 14 | to find |
  | Random Events | 35 | 0 | `RandomEventRewardRepo` |
  | Arcade | 33 | 16 | `ArcadeRewardRepo` |
  | Trapping and other skilling | ≈80 | few | trapping critter repositories, skilling nodes |
  | Guild Giftbox | 18 | 18 | `GuildGiftboxRepo` |

## What it builds

1. **New source routes in `ItemSourceRepo`**, each with a Type a reader
   understands: card packs ("Card Pack"), event boxes and shops ("Event", with
   the years they ran from W20's history), the Arcade ("Minigame Reward"),
   random events, obols, trapping and the skilling nodes, island expeditions,
   the dungeons and their loot dice, and the Gem Shop and Alchemy items the
   current routes miss. Chances and quantities from the game where it holds
   them.
2. **An editor can remove a bot-read source** (the parked W4):
   `{{ItemWrittenSourceStore|Item=…|Source=…|Remove=yes}}`, matched the way an
   overwrite is (`same_source()`), honoured in `p.render`, `p.summary` and
   `p.bulk` (an item whose last source is removed counts as not obtainable).
   `Remove` is a new column: the declaration changes, the table is recreated,
   and `.claude/scratch/refill_written.py` refills it (808 pages, about 20
   minutes, no revisions). Whether a removed row leaves a visible trace is a
   question for the maintainer. A systematic error still belongs in the bot
   (`overrides/tables/`, `core/wiki/omit.py`), not in per-page removals.
3. **The audit of the 1,473 written rows**, each sorted into: now read from
   the game (the row can go); kept for what the game lacks (a measured chance,
   a label); kept because the game has no such source, with a `Category`
   proposed for it in place of "Noted by an editor".
4. **The redundant rows removed** from the item pages, page set by page set
   with the maintainer's go; the proposed categories written the same way.

## Added from issue #4, 2026-10-05

> For item sources of the (Alchemy) Bubble type, the automated linking
> currently goes to just the main Alchemy page with the Bubble's name as page
> section anchor such as `/wiki/Alchemy#Level_Up_Gift_Rewards`, except this
> link format doesn't actually link to something that exists. It should
> instead link to the correct cauldron page such as
> `/wiki/Alchemy/Kazam_Cauldron#Level_Up_Gift`. Please fix the bubble source
> links for all bubbles.

5. **Bubble sources link to their cauldron page**: each bubble's cauldron
   from the game's data, the anchor the cauldron page really carries, checked
   against the live pages' headings for every bubble.

## How it runs

1. **Read-only, a stop**: each route's source in the game, how many written
   rows it covers, the audit's three groups with counts, and the removal
   design (with or without a visible trace) drafted on the sandbox.
2. **The routes and facts**, named by Task 8's rule, with docstrings; the
   item data page republished with `wiki-update --only`.
3. **`Remove`**, the recreate and refill, with the maintainer's go.
4. **The page edits**, set by set, with the maintainer's go.

## Coordination

W32's rollout is on hold and W34 is converting subjects. **The item subject
and `Module:ItemSources` are W35's**; W34 converts them after W35 merges.
Messages copy the wiki agent.

## Acceptance

- Every written row is accounted for in one of the three groups.
- No item page says "Noted by an editor" for a source the game holds.
- `Remove=yes` drops a read source on its page and in the lists.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
