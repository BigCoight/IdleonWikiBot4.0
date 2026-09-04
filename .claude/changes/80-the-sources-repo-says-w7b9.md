---
task: 80
bump: minor
format: true
renderer: false
---
- Every source now says how it was named. `SourceNamedBy` is recorded on all
  6,276 of them, so an empty `name` can be read: 458 are sources that never
  needed one -- the anvil is the anvil -- and 238 are gaps nothing in the game
  fills. Sources with no name at all: 5,749 -> 696.
- A drop names the monster it comes from. `Drop: w7b9` is now
  `Drop: Ancientfish`, from the game's own `MonsterDefinitions`, on 4,050 of the
  4,125 drop rows. The 75 that remain are five drop *tables* the game defines no
  monster for, kept and admitted rather than filled in.
- No exported source quotes the engine, and 234 of the 319 that used to say
  `Code: scripts.ActorEvents_1._event_KILL` now say what the handler is:
  `Code: Killing a monster`, `Code: Dungeons`, `Code: Trapping`. Eighteen
  handlers are classified by hand in `overrides/names/code_grants.toml` and
  sixteen more rows are derived, because a handler compiled into a *map's*
  behaviour is a map the game already names. **82 of the 104 items whose only
  source is code now have an answer instead of a category.**
- A vendor names the map it stands on and a task shop names its world, both from
  tables the game ships. 149 and 42 rows that read as bare indices before.
- 499 sources removed as repeats, none as a judgement. 481 were byte-identical
  copies produced by the game's own tables listing a row twice; the rest were
  references that said the item's own name back to a reader standing on its page.
  Every row that differed in chance or quantity was kept.

`format: true` measured: 1.20d exported with old and new code into separate
trees and compared file by file. Six files differ -- `SourceRepo.json` and
`ItemRepo.json` in both the keyed and ordered views, `ts/data/SourceRepo.ts`,
`ts/model/sourceModel.ts` -- plus one new `ts/enum/sourceNamedByEnum.ts`. Inside
`ItemRepo.json` the only differing paths are under `/sources`. Every other
repository is byte-identical.

`renderer: false`: nothing here touches the deciphered logic. The wiki's item
renderer reads `DetDropsRepo` and not `SourceRepo`, so no page text moves either.

The 963 repeated `(kind, reference)` pairs are 481 identical plus 482 that
genuinely differ, not 481 plus a further 963. All 482 were classified before
anything was deleted and **none is one fact counted twice**: 242 are one monster
reaching one item through two shared tables at two rates, 158 are two quests from
one NPC, 16 are a monster's own list and a shared table it also rolls onto, and
the rest are hand-written rows and shop tiers. They stay.

`ignored_enemies` is deliberately not applied here, so `SourceRepo` and
`DetDropsRepo` disagree about 129 rows. That list answers which monsters a player
farms; this repository answers where an item comes from, and Grandfrogger,
Snakenhotep, the Summer Spirit and Bandit Bob are answers to the second question
whatever the first says. All 129 are named from `MonsterRepo`.

The handler names are keyed by the number in the handler and carry the name
Stencyl's own table gave that number as evidence, checked on every build. That is
safe because the number is the identity: across 1.10 to 1.20d, 543 of the 683
resource ids present in both keep their name and **not one is renamed** -- the
140 that change go from blank or a compiler stub to a real name, which is the
developer naming something that had never been named. 34 of the 65 handlers are named -- 18 by hand and
16 derived from the scene tables -- and the other 31 are left alone on purpose,
`PixelHelperz10.init` and the auto-loot menu's dungeon keys among them, because
nobody has established what they are.
