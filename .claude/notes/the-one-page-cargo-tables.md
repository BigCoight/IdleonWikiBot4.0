# The one-page Cargo tables: replace, or leave

**Measured 2026-09-07 against the live wiki and a 1.21 build, read-only
throughout** — `cargotables`, `cargofields`, `cargoquery` and `prop=revisions`
through `api.php`. Nothing was written and nothing was uploaded.

This answers the part of the survey in
`.claude/notes/wiki-tables-we-could-generate.md` that was a to-do list: for each
table the wiki stores from **one page**, what we would generate, what it
replaces, and whether the answer is replace or leave. **The maintainer decides
which are published.** No generator was written; this is the case for each.

Two of the survey's own numbers did not survive re-measurement, and both are
noted where they occur.

---

## `SlabOrder` — replace

**1,847 rows on `Template:SlabOrder`, last edited 2023-01-20, read by 16 pages.**

It is the Picture Book's ordering: the game ships a bare list of internal names
where an entry's position *is* its whole content, which is as mechanical as data
gets. `SlabItemSortRepo` holds 1,927 of them on 1.21, seven of which the game
ships no display name for.

Compared row by row, after decoding the wiki's own HTML entities:

| | |
| --- | ---: |
| Rows on the wiki | 1,847 |
| Distinct names among them | 1,834 |
| Names on both sides | 1,833 |
| **Positions that agree** | **109** |
| On the wiki and not in the game | 1 (`Pet Egg`) |
| In the game and not on the wiki | 84 |

**The survey said this was one insertion of two, and it is not.** Walking the
wiki's own order, the offset between its number and ours changes **30 times**
and takes **24 distinct values**. It is zero through position 112, becomes +2 at
`Redox Salts` — which the survey found and got right — then +5 at `Thread`, +20
at `Baba Yaga Baby Eggs`, +29, +31, +35, +44, +47, +59 and on. Three years of
insertions, each shifting everything after it, and nobody renumbering 1,700
hand-typed lines.

**Decoding the entities matters, and this is the survey's own second trap
walked into again.** Read raw, 24 names look missing from our side; every one
but `Pet Egg` is the wiki writing `&#039;` for an apostrophe.

**Thirteen names are on the table twice**, which a row count cannot see:

- `Aether Fragment` at 1056 and 1057, `Crystal Skull of Esquire Vnoze` at 784
  and 785, `Wrangler of the Qoxzul` at 761 and 762 — adjacent, so a duplicated
  line.
- `Eclectic Ordeal I` to `V` at 1718–1722 **and** 1723–1727 — a block pasted
  twice.
- `Platinum Ore` at 4 **and** 1690, `Goldfish` at 50 and 1691, `Jellyfish` at 52
  and 1692, `Nomwich` at 790 and 1695, `The Crow Perch` at 359 and 1822 — the
  same item at two ends of the book.

**What replacing it looks like.** The wiki already stores it the shape our
architecture writes: `Template:SlabOrder` is a one-line call to
`Module:SlabStuff` over `Template:SlabOrder/data`. So the change is one data
page, not a template estate, and no article is touched. `Template:SlabOrder`
itself does not move.

**The case.** 109 of 1,833 positions are right, the numbers are on screen on 16
pages today, and the content is a list the game hands us in order. There is
nothing to work out.

---

## `DetailedRecipes` — replace

**194 rows on `Data:RecipeDetails`, last edited 2024-04-17, read by
`Module:RecipeDetails`.**

`RecipeRepo` holds 412 recipes on 1.21, **410 with a full breakdown**. All 194
of the wiki's rows pair with one of ours by name and **216 of ours have no row**.
Nothing on the page is wrong; it simply stops.

**The confidence here is unusually high and it is the survey's**, re-checked: the
wiki's `Items.SellPrice` for a craftable is not the game's sell price but the
summed value of the item's materials, and our `DetailedRecipe.totals` agrees
with that column on **409 of 409**. Our breakdown already reproduces the wiki's
own convention, which is a stronger check than a row count.

**The case.** More than half the table is missing, and the half that is there
agrees with us to the coin. Keep `Module:RecipeDetails`'s output shape — it is
what reads the table.

---

## `VendorItems` — replace

**149 rows on `Vendors`, last edited 2025-12-06, read by 5 pages.**

`VendorRepo` holds **149 stock entries across 9 vendors**, against the table's
149 rows. A structural match that exact is worth taking while it lasts.

**Eleven cells hold an internal name rather than a real one**, and they are
reaching readers today: `BoneJoePickle`, `BobJoePickle`, `Nomwich`, `Cupcake`,
`Dumpling`, `Dynamite`, `Fishbowl`, `Needledrop`, `Tarantulight`, `Basketball`,
`Darts`. Our side has the id and resolves it through `ItemRepo`.

**The case.** Same row count, and the visible defect is eleven ids a reader
cannot look up. Lead with those.

---

## `PORewards` — leave, for now

**88 rows on one page, last edited 2025-05-16, read by `Module:SourcesQuery`.**

Its columns are `Item`, `Company`, `BaseValue` and `IncreaseMulti` — one row per
*reward an upgrade box gives*. `PostOfficeUpgradesRepo` holds **24 boxes**, and a
box is not a reward: the two sides are at different grains and **no name pairs
at all**.

**The case for leaving it.** Generating this needs a join nobody has built —
which box gives which item, at what base value — and the survey did not measure
it because it is not the same shape as the others. Doing it properly is its own
piece of work, and doing it by matching names would be inventing the join. That
is the finding.

---

## `AreaData` — leave, and do not generate it whole

**135 rows on `Worlds`, last edited 2026-03-24, read by
`Module:AreaMapDisplay`.**

The brief and the survey both say the same thing and re-measurement confirms it:
**`x`, `y`, `Size` and the two colour columns are hand-placed so the world map
draws**, and **128 of the 135 rows carry an `x`, a `y` or a `Size`**. Generating
them wrecks the map.

**And the half that looked ours is not ours either.** Only `Area`, `World` and
`ID` could be generated, and `MapDataRepo`'s 115 named maps pair with the wiki's
135 area names on **1**. The wiki's areas are not the game's map names; joining
them needs a name table nobody has written.

**The case for leaving it.** Two thirds of every row is an editor's work, and
the third that is not needs a join we do not hold.

---

## `DefenseList` — answered: we do not hold it, and it is already generated

**77 rows on `Data:DefenseValues`, last edited 2023-03-24, read by
`Template:InfoEnemy` — so it is behind the defence figure on every enemy
article.** The survey said *"I have not confirmed we hold this"* and left it
open. It is now closed, and the answer is no, twice over.

**It is the wiki's own arithmetic, not the game's.** `Template:DefenseScaling`
stores each row as

```
AttackVal      = the enemy's Attack
DefenseVal     = {{#invoke:DefenseCalc|calc|Attack=<that>}}
CrystalDefense = {{#invoke:DefenseCalc|calc|Attack=<that × 2.5>}}
```

so two of its three columns are a formula the wiki wrote. Nothing in the game
computes them: they are the defence a *player* wants at each enemy attack tier,
which is editorial advice rather than shipped data. Checked against the game,
59 of the 77 `AttackVal` figures are some monster's first damage, and
`DefenseVal` matches that monster's own defence on **2 of those 59**.

**And it is not stale in the way the survey assumed.** `Data:DefenseValues`
builds itself with a `#cargo_query` over `Enemies.Attack`, so the table
regenerates whenever the page renders. Its 77 rows are 77 because `Enemies`
holds 132 of the game's 387 enemies — the staleness is `Enemies`' coverage,
which the survey already placed under article-writing.

**The case.** Nothing for us to publish. The way to improve this table is to
improve `Enemies`.

---

## `Achievements` — five rows, and they are a rename

**268 rows across 6 pages, last edited 2025-06-12.** Not a one-page table, and
included because the survey called it a five-row fix rather than a migration.

Re-measured on 1.21: 263 of the wiki's 268 pair with ours by name, and the five
that do not are the same five the survey found — the game renamed them and the
wiki has the old names.

| On the wiki | In the game |
| --- | --- |
| `I LOVE These Pets` | `I LOVE These Mobs` |
| `I Like This Pet` | `I Like This Mob` |
| `Petless` | `Mobless` |
| `Big Frog Sad` | `Big Frog Big Sad` |
| `This is Summoning!` | `This, is, Summoning!` |

Ours also holds `FILLERZZZ ACH`, which is the game's own placeholder and belongs
on no page.

**The case.** Five edits on six existing pages. Not a generated table and not
this project's architecture — a person types them, or nobody does.

---

## What this note deliberately does not do

- **Nothing was uploaded**, and no page was written. Reading the wiki needs no
  account and none was used.
- **No generator was written.** Whether `SlabOrder`, `DetailedRecipes` and
  `VendorItems` are built is the maintainer's call, and the case for each is
  above rather than in a branch.
- **The one-page-per-thing tables are untouched.** `Items`, `Cards`, `Stamps`,
  `Enemies` and the rest are maintained by whoever cares about each article and
  the survey measured them as current. Their gap is coverage, which means
  writing articles.
- **The sources-and-drops family is untouched** — `ItemSources`,
  `ExtraSourceData`, `NormalDropTables`, `RareDropTables`, `UsedinExtraData`,
  `item_sources`. One subject, the biggest thing on the wiki, and already agreed
  as its own job.
