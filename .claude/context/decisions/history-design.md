# The History section: design

The spec for the History section on entity and system pages, agreed with the maintainer on the sandbox (2026-10-21/22). The decisions behind each rule, with the maintainer's words, are in [`history_section.md`](history_section.md). A prototype that draws it is on branch `task-W80` (listed at the end); building it wide, publishing it and the backfill are W84's.

Sandbox (all drawn by `Module:History/sandbox` from 1.21–1.23 data): `User:BigCoight/sandbox/History/` Magni Pufferfin, Magmaspike, Magni Pufferfin Card, Arcade, Spelunking, Spelunking/History, Talent Book Library.

## 1. Where it is drawn

- **A footer**, `== History ==`, the last thing on the page, drawn by `Template:History` → `Module:History`'s `history`.
- **One call per article, one History per page**, added as a one-off edit to each article (no marker):
  - `{{History|item}}` on an item's page (carries `ItemInfobox`);
  - `{{History|enemy}}` on a monster's page (carries `EnemyInfobox`, `NodeInfobox`, `BossInfobox` or `InfoDungeonEnemy`);
  - `{{History}}` on a system's page;
  - `{{History|page=<title>}}` on a History subpage (§3).
- The call carries no rows: the page's title and the kind say what it draws.
- **An entity is its kind and its key, never its name.** The item Copper Ore and the ore node Copper Ore are two entities. A monster whose title is an item's or an NPC's page has no page of its own and gets no call.
- **A system whose title redirects** is drawn on the article the redirect names (`Deathnote` → `Death Note`, `Royal Armory` → `Royal Guardian`), at the article's foot. Systems sharing an article, and an entity and a system sharing a title, merge into the one footer. A redirect to a page that is not an article (`NPCs` → `Category:NPC`) gives no footer.
- **Talents** have no page of their own (`Roll Da Dice` redirects to `Special Talents`); their changes are drawn on the system page drawing the talent table.
- Measured on the 1.23 index: 37 system articles, 197 monster pages, 2,295 item pages get a call. Pages left out, with the reason:

  | Kind | Missing | Another infobox | Redirect |
  |---|---|---|---|
  | item | 18 | 2 | 3 |
  | enemy | 97 | 72 | 20 |

  Also left out: 2 systems with no article (Enemies, Merit Shops).
- Superseded from the brief: "through the infobox and `Module:GameTable`, with no article edits". An infobox draws at the top, and Lua cannot tell which call on a page is its last.

## 2. What it draws

- **Builds, newest first.** Each build that changed the page is a fold headed `<build>  N new · N changed · N removed`. The newest is open, older ones folded.
- **A system's article shows each table's latest change only**, grouped under the builds they come from, and links `Full history: <page>/History`; the subpage draws every build. **An entity's page (item, enemy, NPC) draws every build.**
- **Inside a build, each table is a fold**: open in the newest build, folded in older ones. It is headed by its place without the place's repeated words, as the changelog page names it:
  - on a system page, `Spelunking Lore › Chapter`;
  - on an entity page, `system › table` (`Enemies › Enemy`, `Pets › Companion`).
- **New first**:
  - a table the build brings comes first, as one line: its name, `NEW TABLE`, and `N rows in the changelog` linking to its place on `Changelog/<build>`. Its rows are never drawn.
  - In a table: new rows, then changed, then removed, each row with its fields.
- **Every changed field, before → after** (before struck through), and every field of a new row. Nothing is capped; the room rule (§3) is the only limit.
- **A list field** (drops, rewards, costs) on a changed row:
  - its entries are grouped as Added, Changed and Removed, new first, never by their place in the list (`Drops › 2` is the game's bookkeeping);
  - a changed entry naming the same thing on both sides names it once: `Magmaspike: 1 in 10 K → 1 in 100 M`;
  - a new or removed row lists its entries.
- **Odds through `{{Chancedisplay}}`.** A drop's chance is written positionally and drawn "1 in N"; raw `1x10^-8` text is gone at its source (the changelog's drop cell), so the changelog page reads the same.
- **Only what a player cares about** (`main`, 75cd3368): no sources, routes, references, internal table names, positions or origins. Sibling tables keyed by the same index are one row (W84 joins them in the changelog data). A slice row may therefore carry fields from several repositories; the drawing needs nothing more.
- **Condensed**:
  - rows sit in a grid, several to a line where narrow; a row whose longest line, as read, passes 60 characters takes the full width;
  - inside a row, narrow fields flow several to a line, and a group of fields keeps its own line;
  - one column at 375 px, nothing scrolls sideways.
- **The footer sits beside a floated infobox**, to its left and narrowed by it (`display: flow-root`), never under it and never pushed below it.
- **Each build ends with `Every change in <build>`**, linking `Changelog/<build>`.
- **`Introduced: <build>`** (linked) or `Introduced: before 1.00` closes an entity's History. An entity that never changed shows its History with the Introduced line only. A page with nothing recorded shows no section.

## 3. Compacting: latest changes on a system's article, every build on its subpage

Every system page has a History subpage (`<page>/History`, holding `{{History|page=<page>}}`), and its article shows only each table's latest change (§2). The room measurement below remains in the prototype (`rooms`, the index's `subpage` mark) but the drawing no longer acts on it: measured 2026-10-22, Spelunking with its latest changes renders 1,690,717 of 2,097,152 bytes post-expand. W84 keeps the measurement as a check at each update and, where an article's latest changes alone would pass its room, the rule for that case is the maintainer's to set.


- **A system page's room** is the 2,097,152-byte include cap, less what the article renders without its History call, less a 50,000-byte margin. It is measured on the article the system is drawn on (an `action=parse` limit report, nothing saved).
- **Each build in a slice carries its rendered size**: its data bytes × 5. The factor was measured on the sandbox: Spelunking 4.8, Alchemy 4.3.
- **Where a system's whole History does not fit its room**, the index marks it `subpage`:
  - the article draws its newest build and `Full history: <title>/History`;
  - the subpage `<title>/History`, holding `{{History|page=<title>}}`, draws every build with the whole budget to itself.
- Measured 2026-10-22: Spelunking only, with 13,305 bytes of room (it renders 1,960,959 bytes without a History). Next tightest: Cards 347,850, Gem Shop 368,334.
- Entity pages are small (Copper Ore renders 38,847 bytes with its History) and have no room.

Measured on the sandbox (History data embedded in the draft, so the Lua time is an upper bound):

| Page | Post-expand bytes, without → with | Lua seconds, without → with |
|---|---|---|
| Spelunking | 1,960,959 → 1,978,069 | 2.57 → 2.68 |
| Alchemy | 716,291 → 764,261 | 1.93 → 2.17 |
| Copper Ore | 38,648 → 38,847 | 0.36 → 0.42 |

## 4. The data

Written beside each build's changelog tree, under `history/`, rewritten whole on each update. A slice an earlier run left is removed first. The upload sends every slice, then the index.

### `Module:History/<area>/<system>/data.json`: one per system

```json
{
  "_generated": {"from": "1.23"},
  "area": "World 7", "system": "Spelunking",
  "builds": [
    {"build": "1.23", "old": "1.22", "size": 14605, "arrived": true,
     "tables": [ <the build page's table nodes, unchanged> ]},
    {"build": "1.21", "old": "1.20d", "size": 3150, "tables": [ ... ]}
  ]
}
```

- `builds`: every build that changed the system, newest first, by the archive's build order.
- `size`: rendered bytes (§3). `arrived` is set where the system is new in that build.
- `tables` are copied from `Module:Changelog/<build>/data.json`, subsystems flattened into the list. Each keeps `name`, `table`, `place`, `arrived`, its rows (`changed`, `new`, `removed`; each row `name`, `key`, `picture`, `fields`), and **`repository`**: the repository's class name, added to the build page by this task. It is how an entity's rows are found and how Introduced is read.
- Built from the build pages alone.
- **Split rule**: the largest slice at 3 builds is Gaming, 158,247 bytes. A slice that passes 2,097,152 bytes splits by build: `data.json` keeps the newest builds, and `<system>/2/data.json`, `3/`, … hold older ones. The index names the parts in order, and the drawing reads a further part only when it draws builds from it. Not reached in the prototype; W84 measures it on the backfill.

### `Module:History/data.json`: the index

```json
{
  "_generated": {"from": "1.23"},
  "builds": ["1.23", "1.22", "1.21"],
  "system": {"Spelunking": {"slices": {"World 7/Spelunking": true}, "subpage": true},
             "Death Note": {"slices": {"Enemies/Deathnote": true}}},
  "item":   {"Magni Pufferfin Card": {"slices": {"Cards/Cards": [["CardRepo", "J22"]]}, "introduced": "1.05"},
             "Magmaspike": {"slices": {}, "introduced": "1.05"}},
  "enemy":  {"Magni Pufferfin": {"slices": {"Enemies/Enemies": [["EnemyRepo", "w7b10"]],
                                            "Account/Pets": [["CompanionRepo", "w7b10"]]}, "introduced": "1.05"}}
}
```

- `builds`: every build with a build page, newest first; it orders the folds.
- Per kind, per page title:
  - `slices`: the slices the page reads, each `true` (every row, a system page) or the `[repository, key]` rows it draws;
  - `introduced`: an entity's first build;
  - `subpage`: §3.
- Systems are filed under their article's title (§1).
- Measured on 1.23: 40 systems, 2,318 items and 386 enemies in 210,040 bytes, every entity of the newest build included.

### How an entity gathers its rows

- **Its own rows only**: the rows of every published repository whose declared style names the namespace of its keys (`RowStyle.names`: an item or a monster).
  - Named as the changelog names them: the game's name for the row, or a card's own name.
  - Read from the newest build's data, never a hand list.
  - Measured on 1.23: Item 2,448 rows, Anvil Recipe 408, Enemy 406, Card 274, Companion 175, Death Note 104, Breeding pet stat 68, Rift monster 60, Dungeon enemy 48, Fishing toolkit 28, Dungeon keychain 25, Trapping critter 11.
  - Recipes count as the item's own.
  - A card item draws its card row, since its stats come from the card.
- **Not drawn**: a row of another table that only names the entity in a field (an enemy's drop of Magmaspike, a recipe using an item). Sources and uses belong to their own pages.

### Introduced

- The first archived build whose data holds the row's key, read from every archived build's data artefact. Measured: 54 builds read in 4 worker processes in 12–15 s.
- A key already in the oldest build reads `before 1.00`.
- An entity with several own rows takes the oldest, by the archive's build order.

## 5. How the drawing loads

`Module:History`:
1. loads the index (`mw.loadJsonData`, once a page);
2. takes the page's entry by kind and title, merged with a system entry of the same title;
3. loads only the slices that entry names;
4. picks the named rows;
5. draws builds in the index's order.

Rows and fields are drawn by `Module:Changelog`'s own functions (exported: `count`, `counted`, `rows`, `badge`, `anchor`, `STYLES`), so a row reads the same on both pages. Styles are `Template:Changelog/styles.css` plus `Template:History/styles.css`.

## 6. Two layers: stored changes and drawn history

Comparing two builds is the only expensive step, and it happens once per pair. Everything a reader sees is drawn from the stored comparisons by regrouping, in seconds.

### The stored change: one file per build pair

`generated/history/changes/<old>__<new>.json`, written by `wiki-changes` from the comparison (`ExportDiff`), never edited by the drawn layer:

```json
{
  "format": 1,
  "old": "1.22", "new": "1.23",
  "mode": "rederived",
  "compared": {"ArcadeBonusRepo": "<fingerprint>", "...": "..."},
  "held": {"ClamworksUpgradeRepo": "1.22: clamworks_names is not in _customblocks"},
  "rows_before": {"ArcadeBonusRepo": 73, "MenagerieBoostRepo": 0},
  "names": {"item:w7B10": "Magmaspike", "card:J22": "Magni Pufferfin Card"},
  "repos": {
    "ArcadeBonusRepo": {
      "category": "World 2/Arcade",
      "unchanged": 59,
      "added":   {"Bonus 73": {"<the whole new row>": "..."}},
      "removed": {"old 12": {"<the whole old row>": "..."}},
      "changed": {"Bonus 23": {
        "fields": [["effect", "<before>", "<after>"], ["lvlUpText", "<before>", "<after>"]],
        "before": {"<the whole old row>": "..."}, "after": {"<the whole new row>": "..."}
      }}
    }
  }
}
```

- **Keyed by repository and stable row key**: the comparison's own key. A position-keyed table keeps its content-aligned key, and a removed row keeps `old N` (W79). Only touched repositories are stored, and only their touched rows.
- **Raw values**, as the models export them, never drawn text. `fields` is the comparison's `FieldChange` list (field, before, after), with a field absent on one side written `{"$missing": true}`. `before` and `after` are the whole rows, which drawing needs to name a row, fill its marks and read its curve.
- **`held`**: the repositories the comparison could not trust on that pair, with the reason (W79's rule). They are stored so a redraw holds them without re-reading the captures.
- **`rows_before`**: each repository's row count on the older build, which marks a table or system as arrived.
- **`names`**: every id the touched rows reference, resolved against the newer build's sources when compared. A redraw never needs an old build's sections.
- **`compared`**: a fingerprint per repository of the code that compared it: its model's and repository's source, the facts it reads, and the comparison's format version.
- **`mode`**: re-derived or at-the-time, as today.

### The drawn layer: regrouping only

`Module:Changelog/<build>/data.json` and every `Module:History` page are built from the stored changes alone. The drawn layer applies:
- places (`places.toml`), short table names, systems and subsystems;
- sibling tables joined by key (W84);
- labels and hidden fields (`[readable]`, `Meta.hide`; only player-facing fields);
- whole-value sentences (`Meta.whole`, `SAID`), per-level marks and curves;
- number templates (`number_templates.toml`) and the drop's chance;
- pictures (the newest build's picture index);
- the History's slices, index, entities (the newest build's data), Introduced (the archive's row keys), rooms and subpages.

It never reads a capture's comparison, and never compares.

- **A new build** adds one stored comparison (`<old>__<new>.json`) and one entry in each slice it changed; nothing older is touched.
- **A restructure** only redraws: a join, a moved area, a hidden or renamed field, a renamed row. The redraw rebuilds every build page and History file from the stored changes, and sends only the pages that differ (`--changed-only`).
- **A change to what is compared** is a repository whose fingerprint differs, such as a comparison bug or a repository that now reads more from old builds. It re-compares only those repositories, over the stored pairs holding them, and keeps every other stored change.

**Tests hold the line**:
- drawing twice from the same stored changes gives identical pages;
- drawing never calls the comparison (a test makes the comparison raise during a redraw);
- a stored change round-trips (`ExportDiff` → file → the same drawn page as the live comparison).

The prototype draws the History from the build pages (`Module:Changelog/<build>/data.json`), which this split moves: the build pages and the History are drawn side by side from the stored changes, not one from the other.

## 7. The update step

1. `wiki-changes <old> <new>` writes the build page, then the History. It reads every written build page up to `<new>`, takes the entities of `<new>`'s data and reads Introduced from the archive. It also resolves each system title's redirect and measures each system article's room, then lists the subpages needed (`History SUBPAGE`). `--offline` skips the wiki.
2. `wiki-upload --tree changes` sends the build page, its article, every slice and the index.
3. `wiki-history-calls <build> --kind system|enemy|item` adds the call to articles that lack it and creates the needed subpages. It runs as a dry run by default; with `--upload` it sends a batch, each save revision-guarded. A new build's new entities are added by running it again.

## 8. For W84

- **The re-derivation cache serves stale captures.** `wiki-changes 1.22 1.23` without `--rebuild` read a cached re-derivation and wrote 198 tables, with `(no such field)` before-values and unfilled `+{%` marks. With `--rebuild` it wrote 45 tables, matching the live page. The backfill must not trust the cache until W82's keying lands.
- **Changelog cells outside drops** still write raw numbers on older builds: number lists such as `1) … · 2) 1.5x10^16` (150 on 1.22's page), and 12 sentences whose `{%` mark has no curve. These are W84's (only player values; numbers through `{{Numdisplay}}`).
- **Five articles render leaked braces of their own**: Magni Pufferfin, Magmaspike, Magni Pufferfin Card, Arcade and Spelunking show `{{ ItemWrittenSourceStore }}` in a notice. A render check compares against the live article's own problems.
- `Changelog/1.23`'s data page must be re-sent for the drop chances and the `repository` field.

## Prototype on `task-W80`

- `core/wiki/changelog_history.py`: slices, the index, `entities`, `introduced`, `rooms`, `articles`, the subpage rule, `write` and `written`.
- `core/cli/wiki.py`: `wiki-changes` writes the History; the changelog upload sends it.
- `core/cli/wiki_history_calls.py`: `wiki-history-calls`.
- `core/wiki/client.py`: `Wiki.include_size`, `INCLUDE_CAP`.
- `core/diff/subjects.py` and `core/wiki/changes.py`: the drop's odds as a drawn chance.
- `core/wiki/changelog_page.py`: `repository` on each table.
- `wiki/`: `Module_History.lua`, `Template_History.wiki`, `Template_History_styles.css`, and `Module_Changelog.lua` with its exports and the list rule.
- `tests/test_changelog_history.py`.
