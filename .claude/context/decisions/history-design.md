# The History section: design

The one current spec for History on the wiki's item, enemy, NPC, class and system pages, and for entries a person adds by hand. Where an older decision file differs, this one holds. Figures were measured on 2026-12-22 (data of build 1.25 unless said).

**Status: signed off by the maintainer, 2026-12-22.** The agreed sample, with every layout compared and hand-written entries: <https://claude.ai/artifact/8nj5w5Pcx2hNZfNXWNB6hc> (private to the maintainer), layout "Timeline, before and after".

## 1. Where it is drawn

- `== History ==` is the last section of an article, drawn by one call: `{{History|item}}`, `{{History|enemy}}`, `{{History|npc}}`, `{{History|class}}`, or `{{History}}` on a system's page. The call carries no rows.
- **One edit per article**, about 2,650 edits: a little over 2 hours at the bot's 3 seconds a write. No article has a History call or heading today.
- An entity is its kind and its key, never its name. An item and an ore node called Copper Ore are two entities.
- A system's article shows each table's newest change; `<page>/History` shows every build. An entity's page shows every build.
- Pages split by year are not needed. The largest sandbox History renders 704,121 bytes and the next 499,739, against a cap of 2,097,152.

### What goes where

| Changes to | Are drawn on |
|---|---|
| The Gem Shop's Limited Specials | `Gem Shop/Limited Specials`; on the item, one line of periods |
| A class's talents | the class's page (the Basics tabs on Warrior, Archer and Mage) |
| Special talent tabs | Special Talents |
| Anvil recipes | the anvil tab's article |
| Events and the Event Shop | nowhere: no History |
| What The Slab holds | The Slab, as items that came and left. On the item: that it was removed, and that it was added where the build is later than the item's own and is not the one that brought The Slab |

## 2. The layout: timeline, before and after

One layout for every page kind.

- **Top line:** `Introduced <build> <date> · Last changed <build> <date>`. An entity older than the first archived build says `before 0.1.13 (before the Steam release)`.
- **Left, the timeline:** each build, newest first, linked to its changelog page, with its date. **Right, three columns:** What, Before, After. The columns line up from the first build to the last. Old values are red, new values green.
- **A heading only where it holds more than one thing.** Applied inside each build:
  - one change in a table is one row, named by its path: `Weekly Battles: Boss Shop`, `Fireball: Damage`;
  - a table with a single subtable changed is one heading: `Cove: Upgrade`;
  - several changes in one table share its heading; several subtables nest under their table;
  - an entity's own fields have no heading;
  - an item's sources share a heading only where more than one of the same kind changed.
- **New** fills only After, **removed** only Before. New rows are named on one line (`16 new`), with their values in a closed fold. A table the build brings is one row, `New table`, with its row names in a fold.
- **Folds:**
  - the arrow beside a build folds everything in it to one line (`11 changed`);
  - a table's heading folds that table;
  - `Fold all` / `Open all` sits at the top of the timeline;
  - at load the newest three builds are open and every older one is folded;
  - builds after the fifth are behind `Show N more`, which `Open all` opens too.
- **On a phone** the build and date sit above their rows; the three columns stay. Nothing scrolls sideways.
- **Limited Specials** on an item: `Gem Shop: Limited Specials: 1.00a to 1.02 · 0.2.1a to 0.2.12b`, below the timeline.

### A row is one thing changed

- **Costs are one line.** What is paid, the formula and its total are drawn whole on both sides: `Froge × 100 × 1.92^Level`, and under it `Total to max: 19,961`. A change to any part shows the whole cost before and after; its columns ("Base cost", "Cost inc") are never drawn. A cost with no last level says its price at levels 10 and 100 instead.
- **The cost is declared once**, on the row's model (`Meta.costs`, `models/_core/cost.py`), and read by one reader (`core/wiki/costs.py`) for the page's own table, the changelog and History.
- **Each side is priced by its own build's rule** (`overrides/tables/cost_rules.toml`). A build whose rule has not been read shows the cost's parts in words and no total.
- **Today's rule is checked on every build:** by the rules fact the page prices through, else by its text (`overrides/tables/ported_rules.toml`).
- **A thing with several changes is named once**, its lines beneath it.
- **One change is on one table.** A shop's list leaves its rows to the table of the thing itself (`said_by`), wherever that table draws them on the same build.
- **A raw column is never drawn** (a place on a screen, a picture's number, an index): `tests/test_changelog_columns.py`.
- **A number that counts from 0 is said from 1** (`from_zero`).
- **No table of the server's values of the day**: an old build would show another day's.
- **A row is named for the thing**, never for what it costs, and does not carry the picture of what it costs.

### Left out of a row

- A second wording of the same change: a curve's `Bonus per level`, its dollar form, and every `At level` line after the first.
- Fields holding what the code reads (`reads`, `*_reads`), internal keys and index tables.
- An item's place in The Slab, and its new name there: one inserted item renumbers every later one, and the item's own row says the name. A change of order is never shown.
- The Upgrade Vault's page is 1.45 MB with its code-read fields and 0.82 MB without.

### Faults in the present data

The build corrects these before any page is sent:

- Monuments rows of The Caverns print a rule's raw JSON.
- An internal table name is shown as a source (`DropTable13`).
- NPC dialogue rows show `LevelReq` and `Level type 0`; some rows are headed by a bare number (`36`, `17`).
- Santa Hat lists one box's removed source 70 times: identical lines become one.
- A monster with no picture prints a `File:` link.

## 3. The data on the wiki

| Page | How many | Holds |
|---|---|---|
| `Module:History/<area>/<system>/data.json` | 94 | one system's builds; a page of its own for each anvil tab and for the Limited Specials |
| `Module:History/pages/<00–ff>/data.json` | 256 | the entities whose title hashes there |
| `Module:History/systems/data.json` | 1 | each system article's title, and the system pages it draws (3.4 KB) |

- **The `systems` page is loaded by system articles alone**, since `{{History}}` on one names no area. A change to it re-renders those 94 or so articles and no item, enemy, NPC or class. It changes only when a system gains or loses a page.
- **No shared index of entities.** An index is loaded by every article, so each update would re-render about 2,600 of them. Each page carries the builds, dates and `introduced` its own rows need.
- **An entity's page number** is the first two hex digits of the MD5 of `<kind>:<title>`, computed alike in Lua (`mw.hash`) and Python. An article loads one such page: 18 KB on average, 49 KB at most.
- An entity's rows are written out in full, item sources included. All 2,707 entities take 4.61 MB on 1.27a, 1.3 KB at the median and 36 KB at most.
  - The first estimate was 2.77 MB, 10 KB on average and 33 KB at most; no page built since has reached it.
  - What repeats is already gone: a recipe's breakdown into raw materials (it is the sum of other items' recipes), and a source's terms that both builds share. What is left are changes.
- **What an update rewrites:** a build touches 2 entities at the median, 25 to 110 in a usual major update, and 446 at most. A usual update therefore rewrites at most 110 of these pages, under 6 minutes; all 256 take 13 minutes. One page per entity would take about 2 hours for a full rewrite.

## 4. Entries added by hand

An editor adds what the game's data does not show, above all a change in how something works.

```wikitext
{{Changelog|version=1.27a|group=Category,Sub-category|before=wikitext|after=wikitext}}
```

### The arguments

| Argument | |
|---|---|
| `version` | The build, as its changelog page names it. An early build answers to its old and its new name. Required. |
| `group` | The category, then any headings below it, split at commas. Required. |
| `before`, `after` | Wikitext. One may be left out: only `after` reads as new, only `before` as removed. |
| `what` | Optional: the text in the What column. Without it, the last heading of `group` is used. |
| `page` | Optional: the article whose History also shows the entry. Needed for an item, enemy, NPC or class; a system is found from `group`. |

### Where an entry lands

1. `group` is matched against that build's headings from the top, ignoring case. A heading that itself holds a comma is matched whole before the text is split.
2. The entry goes at the **bottom** of the deepest heading matched.
3. A heading not found is made: below the last one matched, or as a new category at the end of the page.
4. Entries keep the order they are written in.
5. A small `Editor` tag marks each one, so a reader can tell it from the game's data.
6. Entries count in their headings' totals, and follow the same one-row rule (§2).

### Where the calls are kept

- **`Data:Changelog <year> Notes`**, one page a year, holding only these calls. The bot never writes it, and rewriting a changelog page cannot lose an entry. This is how every other table's notes work, read by the same `Module:Notes`.
- A year has 21 to 56 builds, so saving a notes page re-renders at most that many changelog pages.
- **On the changelog page an entry shows as soon as the notes page is saved.**
- **On an article's History it shows after the next update or `wiki-changes --notes`.** The bot reads the notes pages and writes each entry into the data page of the article it belongs to. If articles read the notes pages directly, every saved entry would re-render about 2,650 of them.
- `Template:Changelog` shows a call on its notes page as it will read, and says there what is wrong: an unknown build, a missing `group`, or neither `before` nor `after`. The page's list of unread calls comes from `Module:Notes`.
- An entry whose `page` has no History is reported by the bot, never dropped silently.

### Drafts from the game's logic

- When a build is compared, the bot writes `generated/history/logic/<old>__<new>.html` **on this machine only**. Nothing in it reaches the wiki unless a person copies it.
- For each changed rule: its system, its name, and the formula before and after, coloured and split into parts as on the sandbox logic pages, with the parts that differ marked.
- Under each, a ready call to copy, with `version` and `group` filled in and `before` and `after` empty. The editor writes the change in words.
- New and removed rules are listed by system. Rules that differ only in brackets are left out.
- The amount to go through: 13 changed rules from 1.24 to 1.25, 40 from 1.23b to 1.24, 87 from 1.22 to 1.23. Comparing two builds' saved rules takes 3 to 5 seconds.

## 5. Upkeep

- **A comparison is stored once per pair of builds** (`generated/history/changes/<old>__<new>.json`: 227 pairs, 704 MB) and never edited. Changelog pages and History are both drawn from it by regrouping.
- **A new build** adds one comparison and draws one build. Drawing a stored pair takes 0.07 to 0.56 seconds after a 12-second start; reading all 227 takes 6.6 seconds with six workers.
- **Row keys are kept per build**, so `introduced` does not re-read the archive: the History step falls from 112 to 21 seconds.
- **Renames are applied when drawing**, not only when comparing. 8 of the 641 stored repository names are out of date (324 of 336,000 rows).
- **A fingerprint per repository** decides what is compared again: the digest of the code its rows are read with, and of its rows on both builds. `wiki-changes --backfill` never compares a stored pair; `--recompare [REPOSITORY ...]` compares again the repositories whose code moved, in the pairs that hold one. A changed model re-compares its own repositories only. The 227 pairs stored before the fingerprints stand until a repository is named. Without it, any change to the comparing code calls for the full run, 3 to 4 hours.

## 6. How it lands

- **Nothing is merged from `task-W121`.** A trial merge gives 179 conflicts, mostly in `repos/`. Its History files are ported one at a time onto the present machinery.
- **Kept:** the entities, item sources and their terms, class and anvil pages, the Limited Specials page, the early-build names, the curve and slot wording.
- **Redone:** the drawing (§2), the shared index (§3), Gem Shop rows matched by name (Blinding Lantern gets 674 rows that way; rows are matched by key).
- **Order of release:** the 167 early changelog pages move to their `0.x` names first. Then the data pages, the module and template, and the calls for every page kind together.
- Every send is a dry run first, and waits for the maintainer's go.

## 7. The build, as tasks

| | Task | Needs | Size |
|---|---|---|---|
| A | History data on the present machinery | – | L |
| B | The timeline drawn on the wiki | A | M |
| C | Entries added by hand | A; its changelog half needs nothing | M |
| D | Drafts from the game's logic | the logic pages' formula parts and systems, on main | M |
| E | Early-build moves and the release | A, B, C | M |

D holds up nothing: it may finish after the release.

### A. History data on the present machinery

- **Files:** `core/wiki/changelog_history.py` split into `core/wiki/history/`; `core/wiki/changelog_store.py`; `repos/_core/renamed.py`; `core/cli/wiki_changes.py`; `subjects/` for the class, anvil and Limited Specials pages; their tests.
- **Ported:** `history_shapes`, `history_entities`, `history_rows`, `history_parts`, `history_introduced`, `history_articles`, `history_subject`, `changelog_sources`, `source_rows`, `early_builds`, `wiki_build_names`, `curve_levels`, `row_curves`, `text_curves`, `groups`, `slots`, `shown_names`, the `*_history` subjects.
- **Order:** renames when drawing; fingerprints per repository; row keys kept per build; entities and sources; the 256 pages; the faults of §2.
- **Done when:** a new build adds its own changes without comparing an older pair, and a renamed repository keeps its rows.

### B. The timeline drawn on the wiki

- **Files:** `wiki/Module_History.lua`, `wiki/Template_History.wiki`, `wiki/Template_History_styles.css`; the gadget, only if `Fold all` cannot be done with the wiki's own collapsing.
- **Order:** the one-row rule as a function with its own test; the drawing; the folds; phone width; sandbox pages for one item, enemy, NPC, class and system.
- **Done when:** the sandbox matches the agreed sample, no page passes the include cap or the Lua limit, and the maintainer has seen it.

### C. Entries added by hand

- **Files:** `wiki/Template_Changelog.wiki`, `wiki/Module_Changelog.lua`, a first `Data:Changelog <year> Notes`, `core/wiki/changelog_notes.py`, `core/cli/wiki_changes.py`; the notes index of `Help:Bot Data/Notes`.
- **Order:** the template and its messages; placing entries on the changelog page; the bot's reading; entries in the History pages.
- **Done when:** tests cover an entry in a matched category, in a matched sub-category, under a new heading, in a new category, several in order, a heading holding a comma, and an unknown build.

### D. Drafts from the game's logic

- **Files:** `core/diff/changelog/logic_drafts.py`, `core/cli/logic.py`; uses `core/diff/logic.py`, and `formula_parts.py` and `systems.py` from the logic pages' branch.
- **Done when:** each changed rule of a build has its coloured before and after and a call that, pasted with words filled in, lands under its system.

### E. Early-build moves and the release

- **Files:** `core/cli/wiki_build_names.py`, `core/cli/wiki_history_calls.py`, `overrides/` for the build names.
- **Order:** the moves; the data pages; the module and template; the calls. Each step has its own go, and a failed step stops the rest.
- **Done when:** every article in §1 has its History and no script error, and old changelog addresses redirect.
