---
task: 09
bump: minor
format: false
---
- **Every repository that can be ported is ported: 128 of 160 (80%)**, from 118. The export is 131 repositories, 577 files, 40,080 keyed rows, 32 problems. The 32 outstanding all wait on an answer nobody has yet, not on work.
- **The four aggregators are done.** `SourceRepo` gathers 3,654 sources for 1,736 items across ten routes -- monster drops, anvil recipes, anvil production, four kinds of shop, quest rewards, post office rewards, and the hand-written table. `ItemRepo` is the far side of decision 78's 14-repository closure: 2,458 items, each with its recipe, its sources, its set and its slab position. `EnemyRepo` joins 410 monsters to five tables. `UsesRepo` reads the sources backwards -- 1,944 uses across 647 items.
- Neither aggregator copies a display name it did not compute. 3.0's `UsesRepo` stored rendered strings like `"Boxing Gloves Recipe"` beside every reference; a name copied is a second copy to keep right, so these carry which repository and which row and let the reader look it up.
- **A `Source` is one model with a `kind`, not seven classes.** 3.0 had seven `Source` subclasses differing only in the wikitext each rendered -- decision 111's answer, applied again.
- **`CustomSourceRepo`'s 405 lines of Python became an override.** All 44 of its calls are accounted for: 49 sources covering 305 items, read out with `ast` rather than by eye. 34 carry a wiki page; the nine that are prose rather than a name carry none, because half a link is worse than none.
- **Five ragged indices named on content evidence**, a kind this project did not have before. `Research[30]` is 63 sushi names and `[36]` their unlock descriptions; `Spelunky[6]`, `[7]` and `[14]` are 15 tunnel names, boss depths and lore lines. No logic rule reads any of them, so `rule` evidence was never going to arrive; each entry says what its contents are.
- **The six sushi rows are not parallel**, and reading them as though they were is the trap. Names, descriptions and bonuses run 63; the knowledge category runs 58 and each value indexes an eleven-entry table. A sushi's knowledge takes two hops, and the five past the category list have none rather than borrowing another's.
- `PetRepo` bounds-checks every hop. 3.0 indexed four lists by a pet's unlock order -- and one by `unlockOrder - 1` -- with no test at all, so a pet added past the end of any of them would have taken another pet's bonus.
- `GemCostNum` joins the blank vocabulary: the gem shop writes it where a price belongs on the rows whose name reads `NAME OF ITEM`.

`format` measured as decision 96 asks: 17 files new, **zero files present in both changed shape**.
