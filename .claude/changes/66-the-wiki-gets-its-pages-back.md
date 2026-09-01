---
task: 66
bump: minor
format: true
renderer: false
---
- The wiki gets its pages back. A new `core/wiki/` package writes MediaWiki
  template calls from the models this project already builds, and four commands
  drive it: `wiki` writes one build's pages, `wiki-changes` writes the
  two-column changelog for a pair, `wiki-diff` scores the result against 3.0's
  own export, and `wiki-upload` prints what it would put on the wiki and stops.
- **Nine of 3.0's eleven repositories emit, 3,032 pages, and 1,391 of the 2,481
  pages both sides have are identical byte for byte** -- 1,184 of 2,043 items,
  176 of 286 monsters, 27 of 41 drop tables, 3 of 7 trap boxes, and the weekly
  bosses.
- **The reference export is a museum, not a snapshot, and dating it was the
  first measurement.** 3.0's `exported/repo/` JSON is 1.19 exactly; its
  `wikitext/` is older and not one age -- NpcRepo's pages match our 1.04 or
  earlier, EnemyRepo's stats fit a pre-1.00 capture. The exporter that wrote
  them is gone from 3.0 and the `writeWiki` methods that survive do not
  reproduce its own pages, so the files are the specification.
- **Byte-identity is reported and is not the acceptance.** 3.0's reader split
  the game's rows on commas, quotes and semicolons and lost all three from every
  line of dialogue it stored -- 1,192 lines across 92 of 95 NPC pages -- so
  NpcRepo can never match byte for byte without publishing text known to be
  wrong. 61 of 95 agree once the reference's own damage is set aside, and the
  comparison names four classes of damage rather than leaving them to be sorted
  by eye.
- **Every remaining difference examined was the game moving**, not our
  rendering: Djonnut's quest rewritten, Desert Davey's gate from Lv. 35 to
  Lv. 50, Green Mushroom 15 HP to 32, `Pet Egg` renamed `Mob Egg`, and 3.0's
  `noquest` a scraped count that was wrong for 23 of 94 NPCs.
- **The wiki's own prose is lifted into `overrides/tables/wiki_pages.toml`** --
  an NPC's paragraph and its quests' notes, an item's paragraph, and which
  equipment set a page groups an item in. The game says none of it and it
  survives only in 3.0's published cache. A quest absent from that file and one
  present with an empty note are different answers, and the page writes them
  differently.
- **Two repositories are not written and both are missing data rather than
  code.** `VendorRepo` needs the price a shop charges; `TalentTreeRepo` needs a
  talent's form, cooldown, action time, mana cost and its two table values,
  which are two of the four parallel lists `TalentDescriptions` ships and are
  not read. Neither is faked.
- **The uploader does not upload.** The plan is computed and printed every run
  and writing needs `--upload`. A page says it is ours three ways -- a marker
  comment, a category, and a manifest beside the export -- and only the comment
  on the page decides whether it may be edited, so a person who takes a page
  over by deleting the line has taken it over. The manifest is a record and
  never permission. No credential is in the repository and none is printed;
  reading needs no account, so the ordinary run never authenticates.
- **Fixed in passing**: one row of `overrides/tables/npc_heads.toml` was keyed
  by the wiki's page title rather than by the NPC's name, so a hand-written
  location, star sign and maiden name never reached that NPC and its joke fields
  were re-rolled on every run.

**How `format` was measured.** Exporting 1.20d with the old code and the new,
`NpcRepo`'s keys and every field path are identical and one row's *values*
differ -- Dog Bone gains the location, star sign and maiden name somebody wrote
down, and its `rolled` flag goes true to false. `NpcHeadRepo` goes **101 keys to
100**: the phantom row keyed by the page title is gone. A key that disappears is
a shape change, so this is `true` on the measurement rather than on the fact that
the export tree also gains `wikitext/`.

**How `renderer` was measured.** Nothing under `core/logic/` is touched --
`git diff --name-only main...HEAD` reaches `core/cli/`, `core/wiki/`,
`overrides/tables/`, `repos/`, `docs/` and `tests/` and nothing else -- so
`_rules.json` cannot differ by a character.

**Not done, and why.** `recipefrom` is a fourth scraped cache and is not lifted:
35 of its 84 values are the word `Start` and the rest link into pages this
project does not model. The changelog's values reach a page as a 70-character
window because `PatchPages` cuts them for reading; fixing that means threading
`VALUE_LIMIT` through `changelog.build`, which is shared display code changed for
one consumer's benefit. **Nothing has been uploaded to any wiki**, and the
command has never been run against one.
