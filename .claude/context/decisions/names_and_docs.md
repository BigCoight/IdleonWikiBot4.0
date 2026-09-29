# Names: repositories, models and columns

Read for any task that adds or renames a repository or a model, or names a
column. Measured on build 1.22 and `main` `0f01fb2`, 2026-09-29. Numbers are
assigned at merge.

---

**A repository's name says the game system and the thing, always.**
- `world7/spelunking/UpgradeRepo` is `SpelunkingUpgradeRepo`; `BubbleRepo` is
  `AlchemyBubbleRepo`; `ChipRepo` is `LabChipRepo`. A name that is only the
  system is given its thing: `WorshipRepo` is `WorshipTotemRepo`,
  `AnvilRepo` is `AnvilProductionRepo`.
- The maintainer's call, over the narrower "only where the thing is
  ambiguous". The narrower rule renamed 47 classes and left names like
  `ChipRepo` depending on their folder; the whole point is a name that reads
  without its folder.
- **The thing is not repeated when the system's name already holds it**
  (`AtomColliderRepo`), and a system whose own noun is the thing keeps it
  (`CardRepo`, `TalentRepo`, `ItemRepo`, `MonsterRepo`).
- **A name taken from a section's filler words says the content instead**:
  `GodInfoRepo` is `DivinityGodRepo`, `TaskShopDescRepo` is
  `TaskShopUpgradeRepo`. Plurals become singular (`HarpNotesRepo` is
  `HarpNoteRepo`).
- **`RandoListRepo` and `RandoListo2Repo` keep the section names.** Each is
  named access to a list of unrelated lists; there is no one noun for the
  content, and a made-up one would say less than the section name does.
- Class and module file are renamed together; folders do not move.

**The system is named in the player's word, not the code's.**
- `NinjaUpgradeRepo` is `SneakingUpgradeRepo`, `DreamUpgradeRepo` is
  `EquinoxUpgradeRepo`, `SummonUnitRepo` is `SummoningUnitRepo`. The code's
  words are closer to minified names than to names; the wiki is written in the
  player's, and so is the brief's own example (`Spelunking`, where the code
  writes `Spelunk`).

**Models follow the same rule.**
- `Bubble` is `AlchemyBubble`, `NinjaCharm` is `SneakingCharm`. The TypeScript
  interfaces follow the models, so a consumer sees one vocabulary.
- **A model that already contains its system word keeps its name**
  (`AccountWideQuest` is not `QuestAccountWideQuest`).
- **A model more than one system publishes keeps its name**: `Scaling`,
  `Component`, `BaseItem`, `TieredUpgrade`, `SushiStationUpgrade` (Jelly,
  Minehead and Sushi), `OwlUpgrade` (Orion and Poppy), and the rest listed in
  the change fragment.

**The wiki's changelog page titles follow the new names.** *(The maintainer.)*
- `Changelog/<version>/<Name>` is titled from the model's declared title, or
  from the class name where none is declared; 87 titles move (`Chip` -> `Lab
  Chip`). Earlier versions' pages keep their titles on the wiki.

**A renamed repository or field reads as unchanged in the changelog.**
- Captures in the archive are stored under the names their code used, and the
  archive has no second copy, so nothing is rewritten there. The comparison
  consults an old -> new map for repositories and for fields instead.

---

**No column reaches the export as `x<n>`. A name rests on what the game's code
does with the column, and says so beside the field.**
- The evidence is the whole bundle, not only the deciphered rules: 431 of the
  650 (section, column) pairs the 1.22 bundle reads are read only by screen and
  event handlers the logic export does not decipher, and at least 56 of the 89
  columns named from code are named from those.
- **A column the game never reads, or reads to no settled effect, still gets a
  name — a proposed one — with what is known of it stated beside the field**,
  and it stays on the developer list with its section. The maintainer's call,
  over leaving such columns out of the TypeScript: a consumer gets a name that
  says what little is known rather than a gap or a position.
- **The author's own word is evidence.** `Titans` columns 5 to 8 are
  `unused_resistance_1` to `_4` because the developer's notes say they "were
  gonna be for elemental resistence" and were never used; the game reads none
  of them.
- **A value stays with the rows the game indexes it by.** `Spelunky[3]` is read
  per rack slot by the item chosen for it, exactly as `Spelunky[4]` (the
  colour) is, so it stays on the haul model as `uses_per_run`. Moving it to the
  elixirs was considered and refused on that measurement.
- **A curve's two arguments keep the names `x1` and `x2`, inside a `Scaling`.**
  What each means depends on the function beside it, and `x1` / `x2` are the
  names the wiki's templates and `models/formula.py` already use. This is the
  one exemption from the no-`x<n>` rule, and the test names it.

---

**Each command has a hand-written entry in a user guide, beside the generated
reference.**
- `docs/commands.md` stays generated from the parser and holds every argument.
  The guide says what a command is for, when to reach for it, its main flags
  and one real invocation.
- The maintainer's call, over carrying that text in the parser. A test fails
  when a command has no entry in either page.
