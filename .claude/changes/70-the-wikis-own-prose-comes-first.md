---
task: 70
bump: minor
format: false
renderer: false
---
- **The prose this project held was 55% wrong.** Of the **261** values where
  either the wiki or our copy carries a paragraph, **143 differ**. Uploading what
  we had would have replaced what people wrote since with what they wrote before,
  on more than half of everything anybody has written.
- `wiki-prose` reads the live wiki and keeps what it says now. **2,991 pages this
  project writes carry prose, 2,438 distinct titles, read in 49 requests** of
  fifty at a time, one request at a time, a second apart, every page cached on
  arrival. **2,005 read, 674 do not exist on the wiki yet, 23 redirect, 289 exist
  and carry no infobox of their kind.**
- **Nothing edits the wiki and nothing logs in.** The client can do both and this
  reaches neither, proved two ways: a test that walks the syntax tree of every
  module in the read path for a call to `edit`, `log_in` or `credentials`, and a
  test whose wiki refuses any request carrying a body.
- **Every difference is printed rather than quietly taken**, and the kinds are
  counted apart because they are not equally worth a reader's time: **859**
  blank against blank, **22** a template the wiki renamed across hundreds of
  pages, **59** somebody rewrote, **57** the wiki has and we did not, and **5**
  we had and the wiki no longer does. The last deletes a sentence somebody wrote
  and is printed in full.
- **Enemy prose reaches the export for the first time.** 138 rows, **16 with a
  paragraph**. 3.0's `EnemyNoteRepo` holds 37 rows but only 21 paragraphs, and
  against the live wiki those are **6 unchanged, 6 rewritten, 1 removed, 1 a
  monster the game no longer ships, and 23 on pages that carry no
  `{{InfoEnemy}}`** -- so 37 was never 37 monsters' worth of prose.
- The read goes in a file of its own, `overrides/tables/wiki_prose.toml`, and
  `wiki_pages.toml` keeps the 3.0 cache, the page titles and the equipment sets.
  **Reporting drift needs both sides to still exist**: a scrape that overwrote
  the older copy could say what changed once and never again. **Every note comes
  from the wiki itself and nothing falls back** -- the only prose the older cache
  can still supply is 16 notes, every one on a page that was read successfully
  and no longer carries it, so a fallback resurrects somebody's deletion rather
  than filling a gap. `wiki_pages.toml` keeps the titles and the sets, which are
  not prose.
- **A page that does not exist on the wiki gets no entry**, and neither does a
  redirect or a page with no infobox. An empty entry would claim somebody had
  looked and found nothing to say, which is the one thing the absent/empty
  distinction exists to stop.
- **41 of `wiki_pages.toml`'s quest names had lost their first letter** to
  `str.strip("$$NEWLINE$$")`, and the file's header said none of them had -- it
  had been checked against the paragraphs and never against the `name` keys.
  `Eyexperience` was stored as `yexperience`, matched no quest the game ships,
  and rendered as the unwritten space, so **11 notes reached no page at all**.
  Repaired by reading the live pages, which is the repair route the header itself
  names. Five rows name a quest neither the game nor the wiki still has and are
  left alone.
- **No value lost a character**, and the check is not an assertion about the
  code. Every value is rendered, parsed back with the reader that will read it in
  earnest, and compared before the file is kept; the run stops and writes nothing
  if one does not match. **290 of 290 values were then found again in the cached
  page they came off, byte for byte** -- 4 beginning with `N`, 9 with `L`, 5 with
  `W`, 1 each with `E` and `I`, and 34 with a space.
- The other infoboxes were **measured rather than assumed**. Of the 289 pages
  with no infobox of their kind, `{{Boss}}` (6), `{{InfoDungeonEnemy}}` (23) and
  `{{SkillNode}}` (33) have **no `notes` parameter at all**, and every one of the
  128 `{{InfoStamp}}` and 28 `{{Fishingaccessory}}` pages has one and it is
  blank. Reading them would gain **nothing**, so nothing reads them.

`format` is measured: the exported *shape* does not move -- **2,892 files before
and after, none added, none removed** -- and the *content* of **836** of them
does, 716 item pages, 104 NPC pages and 16 monsters, with **2,056 byte-identical**.
Nothing in the JSON or TypeScript export changes, so the format version stands.

## What we write now matches the wiki

Measured against the 1,901 live pages the read cached: **1,143 are byte-identical,
from 48.** Four things did it, and each was measured rather than guessed.

- **`notes` has three answers, not two.** A page with no `notes` parameter, one
  carrying an empty parameter, and one carrying a paragraph are different, and
  the wiki's own pages are overwhelmingly the middle -- **1,674 of the 1,755 item
  pages read**. `prose.py` returns `str | None` and the writers emit the line
  wherever the page has it. That alone is **819 pages**.
- **Chest naming.** The game calls them `Bronze Chest(W1)` and the wiki calls
  them `Dewdrop Bronze Chest`, after the colosseum that drops them --
  `colosseums.toml` already held the six names. Applied in `Source.enemy_name`
  and in `item.py:_dropped_by`, because the wrong name was a red link in drop
  tables on pages with nothing else to do with chests.
- **`|setname=`, not `|setname = `.** The live wiki writes no space before `=`
  on any parameter; the spaced form came from 3.0's museum copy.
- **Equipment sets come from the game.** The wiki grouped equipment by eye
  before the game shipped sets, so `set_of` and its table are gone.

**Spoken text keeps its commas.** 3.0 stripped `,` `"` `;` from every line and
the wiki still shows it, but `Template:Quest` declares `Quest_Text` as
`Wikitext` and only `Rewards` as `List (,)`, and `Template:Dialogue/row` stores
nothing at all -- so a comma breaks nothing. Checked where it would: **0 of 721
reward components carry a comma of their own**.

## What reaches the wiki is decided at upload

3.0's `Repository.upload` filters with `_ignore` at *upload*, not at export --
which is why its `Chippy.txt` exists and the wiki has no Chippy page. Ported the
same way: the export writes everything and records **481 titles** it should not
send, in `_omitted.json` beside the pages.

| | |
| ---: | --- |
| 222 | stands on no map and in no walk order |
| 161 | a dungeon's own copy |
| 48 | `Dungeon Evaporate` |
| 18 | a boss, whose page is maintained by hand |
| 18 | not a thing a page is about |
| 14 | gems, padding, `Sail Treasure`, `Spice` |

`mapData is None or navigation is None` is 3.0's own clause and it carries the
companions, forges, runes, nests, spelunking cards and event monsters together,
none of them named. Creates fall from **307 to 35**.

**A record of what was last sent** lives at `exported/<version>/uploaded/`, so
"has this changed" is a local question rather than a wiki read -- 3.0's
`_isOld`, which is a better mechanism than reading the wiki to find out we have
nothing to say. `_written_pages` also stopped collecting `_changes/`, which
would have uploaded the changelog under its slugs.
