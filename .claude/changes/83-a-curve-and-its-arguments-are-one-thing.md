---
task: 83
bump: minor
format: true
renderer: false
---
- **A curve and its two arguments are one field, in the six repositories that
  had them apart.** `SpecificItemRepo` 128 rows, `ArcadeBonusRepo` 72,
  `PostOfficeUpgradesRepo` 72, `ChapterRepo` 20, `GuildBonusRepo` 18,
  `DungeonPassiveRepo` 16 -- **326 rows**, every one a function
  `formula.is_known` reads, and every count identical before and after.
  `BubbleRepo`'s 232 were task 79's.

  `x2` is a rate under `add` and an interval under `intervalAdd`, so a
  coefficient named apart from its function carries a meaning the game does not
  give it. The wiki says so twice over: `{{Bubble}}` takes `|x1= |x2= |func=`
  and `{{stampdata}}` takes `|ftype= |x1= |x2=`, both keeping the three together
  and naming neither coefficient.

- **`held()` gathers several columns into one nested field.** `column(n)` binds
  one field to one position; `held(x1=1, x2=2, func=3)` binds a held model to
  the positions its own fields come from, `from_row` assembles it, and
  `expected_width` counts those columns as required like any other. The
  positions need not be adjacent or in the held model's order -- `GuildBonus`
  writes its function at 6 and its arguments at 4 and 5. The alternative was the
  same edit written by hand in six repositories.

  Two of the six are keyed rather than positional and still assemble it
  themselves: `PostOfficeUpgrade` is three of every four values in a repeating
  group, and `StampData` unpacks a comma-packed description line.

- **`formula.Bonus` is gone and `Scaling` has its four methods.** `Bonus`'s own
  docstring claimed it *"attaches to any model carrying func/x1/x2"*, which is
  what `Scaling` is -- except that only a `Model` can be a field, be diffed, be
  presented and be exported. **Nothing but its own tests ever imported it.**
  `at`, `description` and `sample` moved across unchanged; the effect
  substitution arrived as `filled`, because `render` already means *this model,
  said in one line*. Its four tests moved with it and gained a fifth, for the
  empty curve every one of these fields can hold.

- **`Meta.leaf` is not declared on `Scaling`, and the reason is measured.** A
  changed curve already prints as one line -- `approaches 60, half of it at
  level 100 (decay)` -- and that comes from `SAID`, not from this key. The
  rendered line is **byte-identical** with `leaf = True` and without it, because
  `Model.is_leaf()` is called by nothing but its own two tests. Declaring it
  would have recorded an intent that reads as a mechanism.

- **The growth functions nothing can evaluate are now a question, swept rather
  than listed.** `ButtonTasks` column 2 says `exponent` on 34 rows, `linear` on
  17 and `step` on 6, and no row of it names one of the thirteen branches;
  `ClassFamilyBonuses` column 3 says `txt` on 11 against 31 that do. Both reach
  `reports/questions-for-the-developer.md` as question 10.

  **Derived from the models, never written out here.** Each model already
  declares which column its function comes from and each repository the tables
  it reads, so a vocabulary a later build introduces is asked about the first
  time it is exported. A first attempt listed the pairs by hand and asked about
  column 3 of `ButtonTasks`, which holds a rate. **And a number is not a
  function name**: `CardSets` has a column this project called `scaling` holding
  2, 5, 6 and 10, and asking about it would be asking the game's developer to
  explain a word this project chose.

**`format: true`, measured rather than assumed.** 1.20d exported either side
into separate trees and compared file by file: **170 of 177 byte-identical**,
and the seven that differ are the six converted repositories and `ItemRepo`,
which carries `specific.stampData`. Nothing else in the export moved.

**Group C is untouched, and that restraint is half the task.** 3,196 rows across
52 repositories carry `x1`, `x2` and upward -- up to `x12` on `Colosseum` and
`Titan` -- with nothing naming a function. They look exactly like the six and
are not: calling one a curve is the invented meaning this task exists to
prevent. The file-by-file comparison above is the check that none was touched.

**Two residues, unnumbered, in `.claude/tasks/`.** `Meta.leaf` is declared 27
times across 26 models and read by nothing. And six `StampData` fields carry
names this project gave rather than the game or the wiki -- the wiki writes them
as `i4`, `i6`-`i9` and `i11` -- in a file whose own comment says nobody has
worked out what four of them mean.
