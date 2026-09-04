---
task: 80
bump: minor
format: true
renderer: false
---
- Every source now says how it was named. `SourceNamedBy` is recorded on all
  6,233 of them, so an empty `name` can be read: 734 are sources that never
  needed one -- the anvil is the anvil -- and 153 are gaps nothing in the game
  fills. Sources with no name at all: 5,749 -> 887.
- A drop names the monster it comes from. `Drop: w7b9` is now
  `Drop: Ancientfish`, from the game's own `MonsterDefinitions`, on 4,050 of the
  4,125 drop rows. The 75 that remain are five drop *tables* the game defines no
  monster for, kept and admitted rather than filled in.
- No exported source quotes the engine. The 467 `Code` sources that carried
  `scripts.ActorEvents_1._event_KILL` carry nothing; `CodeGrantRepo` still
  records the handler against the same item, so the claim is followed back in
  one hop.
- A vendor names the map it stands on and a task shop names its world, both from
  tables the game ships. 149 and 42 rows that read as bare indices before.
- 542 sources removed as repeats, none as a judgement. 481 were byte-identical
  copies produced by the game's own tables listing a row twice; the other 61 were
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
