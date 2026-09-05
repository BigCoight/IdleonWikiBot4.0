---
task: 79
bump: minor
format: true
renderer: false
---
- A changelog page stops printing fields written for us. `Meta.hide` was
  declared, wired into all four renderers and empty; `Source` and `Asset` now
  declare theirs, each entry with its reason. On 1.19b -> 1.20 a patch's field
  lines fall from **9,268 to 3,777** and its pages from 10,932 lines to 4,927.
- **A row that arrived or vanished whole no longer repeats its own headings.**
  Three fields name a row rather than describe it and each is written above it:
  the one it is titled by, the one it is keyed by, and the one it is grouped by
  -- `Fudd Hat`, `EquipmentHats141`, and the `Premium Helmet` its table is
  headed with. All three are *shown* rather than hidden, so none is owed a
  count.
- **A new row's empty side is blank, not struck through.** The wiki's template
  crosses out whatever second parameter it is given, so `--` came out as `==` on
  every line of every new row. Given nothing to strike, it writes nothing.
- **A monster's sprite geometry and an enemy's navigation are hidden.** Which
  face the sheet uses, how far it is nudged, how tall it is, which frame it
  walks and dies on -- a patch note saying a rat's death frame moved from 21 to
  22 is this project reading an animation table out loud. `navigation` is a
  property of the page order rather than of the monster, and moves whenever
  anything is inserted near it.
- **A drop renders without an exponent.** `Drop.render` used `:g`, which prints
  `3e-07` for a card that falls once in three million.
- **`typeGen` is hidden.** `aHelmetMTX` is the token that picks which of the
  twenty item models gets built -- written for us, and it says nothing to a
  reader that `Type` has not said in their own words.
- **Nothing is capped any more.** A list wrote four elements and a sentence
  counting the rest; `ELEMENT_LIMIT` is gone and every element is written. It
  was not even buying a shorter page in the common case -- a remainder of one
  costs the line it saves -- and the element it withheld was the *last*, which
  on a companion's five-tier `chances` is the five-star number. Eleven of the
  twelve notes on 1.19 -> 1.20 were exactly that. **A field a changelog leaves
  out is declared on the model, with its reason beside it and its count on the
  page; a blanket cap is neither.**
- **A whole list of scalars is one numbered value.** `Chances` took six table
  rows labelled `[0]` to `[4]`; it takes one, reading
  `1) 0.28 · 2) 0.35 · 3) 0.45 · 4) 0.57 · 5) 0.85`. The position is kept
  because it is often what an element *means* -- those are a companion's five
  star tiers -- and numbered from one, because `[0]` is an array index and a
  reader counting a list starts at the first. A list that **changed** still
  goes an index at a time, since there the index is the news, and a list of
  **objects** still opens into an entry per element with its fields beneath.
- **A field nothing declares is still given its words.** `levelReqToCraft`
  reads `Level req to craft`. Two things put an undeclared key on a page and
  neither is a reason to show a reader camelCase: an archived export holding a
  field the model has dropped, and a repository whose rows are **several
  models** -- `SpecificItemRepo` builds one of twenty by `typeGen`, and its
  style comes from the base, which declares five fields of the eighteen a
  helmet has. `x1` and `i2` still stand exactly as they are: they admit that
  nobody knows what the column holds, and "X 1" would make the admission look
  like a name.
- **Every page swept, not just the ones complained about.** All 42 pages of a
  patch, censused field by field with a sample of what each says: **4,826 field
  lines over 290 (page, field) pairs**. Three kinds are now left off a page,
  each entry with its reason -- what the *engine* needs, what *we* wrote, and
  where a thing sits in a menu.

  Two more pages are not published at all, on the same second reason
  `AssetRepo` was: **`BehaviourRepo`**, which is Stencyl's own behaviour table
  (`SceneEvents_160`, whether a block repeats), and **`MapLayoutRepo`**, which
  is how a map is *drawn* -- layer opacity, blend mode, sprite ids, scale.

  **The unnamed columns stay.** `x1`-`x5`, `D`, `K`, `S` are 760 lines and the
  single biggest group, and hiding them would bury real game data nobody has
  named yet. They keep their raw names for the same reason they are in
  `reports/questions-for-the-developer.md`.
- **A container that opens into nothing is dropped, not dumped.** Hiding every
  field inside one left the line falling back to its own value, which for a
  container is a line of JSON -- putting back the thing the opening exists to
  remove. Found by re-rendering after the sweep rather than reasoned about.
- **A changed row with nothing left to show is not listed.** Hiding a field left
  fourteen rows headed and empty -- a heading saying something happened and
  refusing to say what, which is the fault `_new_fields` exists to end arriving
  from the other side. Eleven were tome lines whose interface position moved,
  one an enemy's navigation, two a portal's scene id from either side. A row
  that **arrived** keeps its heading whatever else it has: that it exists is the
  news.
- **A card is a card everywhere, not only in a drop.** `Source.item_name`
  refuses a placeholder and asks the card's own row, so this reaches the pages
  that were already publishing `DONTFILL` -- the NPC quest rewards among them.
  `card_name` hands the id back for anything that is not a card, so it costs
  nothing to ask.
- **Odds that say nothing are not written.** A coin's chance is `0` because
  coins are not rolled at all, and `(0)` beside them reads as *never drops* --
  the opposite of true. A `1` is the other end: a drop already listed is assumed
  to fall, and the number only adds a decimal point. `{{Coindisplay|69}}` and
  `{{ItemDisplay|Rats Tail}}` where `69x Coins (0)` and `Rats Tail (1)` stood.
- **A card is named by the card.** All 278 of them are `DONTFILL` in the item
  table -- the developer's placeholder -- and `{{ItemDisplay|DONTFILL}}` was
  reaching pages. The name is on the card's own row, keyed by the id with
  `Cards` taken off: `CardsZ27` is `Z27` is `Verminous Card`. 271 of the 273
  have a wiki page and 252 an image, so they draw.
- **A placeholder is not a name, in a heading either.** `RowStyle.name_of`
  already refused a name that was the key spelled back; it now refuses the
  project's own `placeholder_names()` for the same reason. Four rows were headed
  `DONTFILL`, which identifies 278 things while looking like a name -- worse
  than the id, which identifies one.
- **Money is drawn as money.** `{{Coindisplay|69}} (0)` where `69x Coins (0)`
  stood -- the wiki's own coin template, which the quest pages have always used
  for a coin reward. `{{DropTable/coin}}` is not it: that expands to a whole
  drop-table row and cannot sit inside a `{{patchnote}}` cell.

  It also found a flaw in what a line was carrying. A subject was *a name and a
  namespace*, and money has neither -- the template takes the **amount**. A
  subject now says three things: what the sentence says, which run of it a
  renderer may replace, and what to hand the drawing. For an item all three
  agree; for a coin drop the run is `69x Coins` and the argument is `69`.
- **An internal name is never written.** It is an address rather than a fact:
  where it is the row's key the heading carries it, and where it is nested the
  same object carries the name a reader knows. `GrasslandaTown` under a heading
  that says Blunder Hills tells them nothing they can act on.
- **Nothing repeats the heading, at any depth.** A monster's `Details` carried
  its own `Name` under a heading that was already that name. Dropped by *value*
  rather than by field, because at that depth nothing declares which field the
  heading came from -- and a value equal to the heading says what the reader
  has just read whatever it is called.
- **`Meta.first_only`, and a monster's `damages` declares it.** The game writes
  the attack as a list of two: all 409 monsters have exactly two and the second
  is `1` on 398 of them. The wiki's own enemy infobox has always read the first
  as the attack and ignored the rest, so `Damages | 1) 2 · 2) 1` becomes
  `Damages | 2`. Cut in the presentation, never in the export.
- **`Meta.hide` is declared by the model that owns the field, and reaches
  wherever that model is held.** `Source` says which of its fields a changelog
  leaves out, and that answer binds on `SourceRepo`'s own rows and on the
  `sources` of an item alike -- `ItemSources` does not and must not restate it.
  `RowStyle` carries the style of whatever each field holds, built from the
  model's annotations.
- **A field left off a page is still counted -- for the readers the count was
  written for.** The terminal, the markdown and the app all print it, and the
  app says outright that the model left it out; the guarantee that a field
  cannot be left out *silently* holds there, and now covers a field hidden
  three levels inside a row rather than only a top-level one. **The wiki page
  does not print it**: a reader of a published patch note told "3 more
  field(s)" learns that three things exist which they are not being shown, and
  can do nothing with it.
- **No page carries JSON at any depth.** The fields of a row that arrived whole
  were opened once and no further, so a container inside one of them was written
  as `{"id": 0, "name": "Drawing", "order": 2, ...}` -- 33 lines across three
  pages, and where the last unformatted `1e-07` was hiding. A container is
  opened wherever it is found now.
- **Every number is written positionally.** `1e-07` is the drop chance of a
  thing that falls once in ten million, and a reader shown that is being shown
  the notation Python happened to print. `core.wiki.values.number` already
  existed for the wiki's own drop tables and gives the changelog's reason as its
  second: a reader comparing a page against the last should see a number that
  changed rather than a notation that did. Reused rather than written twice.
- **`AssetRepo` gets no wiki page.** A catalogue of the engine's packed files --
  paths, byte lengths, a preload flag -- is a true record of something a wiki
  reader did not come for, and what a patch does to the *art* is already
  reported by the assets comparison, matched on content rather than on length.
  3,014 of that patch's 9,268 field lines. It is exported as before and keeps
  its page in the app.
- **A row is drawn as the thing it names.** `{{ItemDisplay|Lucky Candle}}` and
  `{{MonsterDisplay|Ancientfish}}` on the heading, chosen by the namespace the
  repository declares its keys are in. Nothing is guessed -- 52 ids are in both
  of the game's namespaces and mean different things in each.

  **`Template:MonsterDisplay` has to exist on the wiki for the second of those
  to render**, and it did not when this was written; the maintainer is adding
  it. Measured first: of the 384 monsters the game defines, 185 have an
  `Idle.gif`, 123 a `Walking.gif` and 275 a page of their own -- so no image
  convention reaches half, and a raw `[[File:...]]` written from here would
  red-link two rows in three while inventing a presentation the wiki does not
  own.
- **Nothing the game left at nothing takes a line on a row that arrived or
  vanished whole.** Such a row has no comparison to make, so it says what it
  *is*: a null, an empty string, an empty container, a false flag and a **zero**
  all report the absence of a property rather than a fact about one. A new
  nametag was eight lines of `strength: 0`, `agility: 0`, `wisdom: 0` before its
  two real bonuses. A field that really moved to zero is a comparison -- `50 ->
  0` is the whole news of a nerf -- and goes down another path untouched.
- **The three item repositories that resolve their own names now draw their
  items too.** `names_from` answers two questions at once and overwrites
  `display_name` from the shipped table, which is wrong for `SpecificItemRepo`
  -- it is the answer to take where it and `ItemDetailRepo` disagree, on 280
  rows. So the fact a renderer wants is declared on its own as `keys_are`, and
  `Repository.key_namespace()` is what the style asks. `SpecificItemRepo`,
  `ItemDetailRepo` and `ItemSetRepo` say it; nothing they export moves.

- **The changelog can be uploaded, which it could not be.** `wiki-upload`
  walked `Tree.REPO` and nothing else, so a page `wiki-changes` wrote had no way
  to reach the wiki at all. `--tree changes` sends them, and `--only` now
  answers to any of the three names a page has -- the category it is filed under
  (`Item`), the file it is written as (`SpecificItemRepo`) and the page the wiki
  shows (`Items`) -- because refusing a name on the strength of our own filing
  convention is a refusal about nothing.
- **The hub page is written, once.** `Changelog/<version>` was generated by
  nobody, which `foundations.md` recorded as an open question. The live
  `Changelog/1.19` answers it: the whole page is `{{Patchnote/display|1.19}}`,
  and the template asks `Special:PrefixIndex` for the version's subpages itself.
  So it is one template call, written first so a `--limit` run still creates the
  index its pages hang under, and **created and never edited** -- its text does
  not depend on the build, so an edit could only undo somebody's improvement.
- **An upload asks twice, and the second time it knows the count.** `--upload`
  said the run was not a dry run; nothing then asked whether that was still true
  once the plan was on the screen. It now says what it is about to publish --
  *"This will upload the changes between 1.19 and 1.20a as 40 page(s) under
  Changelog/1.20a"* -- and waits. The pair is in the sentence because a
  changelog page is titled with the newer build alone and nothing in the tree
  could say what it was compared against; `wiki-changes` and `update` now record
  it beside the pages they write. A run with nothing attached to its input
  cannot answer, and an unanswered question about a public edit is a no.
- **A page this project did not write is still refused, unless a run says
  `--adopt`.** All six of `Changelog/1.19`'s pages predate the marker, so
  adopting them is a real thing somebody has to do once; the plan prints which
  pages it took over and the confirmation counts them separately, because taking
  over somebody's page is not the same act as editing our own.
- **A credential can live in a file, and the file is checked before it is
  opened.** TOML holding `username` and `password`, under the user's own config
  directory, found through `$IDLEON_WIKI_CREDENTIALS` or named with
  `--credentials`. The environment still wins per field, so nothing on a machine
  that has it set behaves differently. It is refused outright if it sits
  **inside a git working tree** -- `.gitignore` is the rule a person keeps, not
  the rule the next `git add -A` follows -- and, where the platform has mode
  bits, if it is readable by more than its owner. No message quotes a value,
  including a parse failure: an error naming the line it choked on would put a
  password in a traceback. There is still no argument that carries one.

- **`--api` is not typed at every invocation.** There is one wiki, all three
  commands that talk to one talk to it, and repeating the URL by hand is a
  chance to mistype it into a request that goes somewhere else. It is named once
  in `core/wiki/client.py`, beside the user agent that already says who we are;
  `$IDLEON_WIKI_API` and `--api` are how a run says otherwise. Deliberately
  **not** in the credentials file: which wiki a run talks to is worth printing,
  and that file is refused outright when it is kept somewhere unsafe -- which is
  no way to answer a question a read-only command has to ask.

- **The item page is the item page.** `ItemRepo` was excluded as an aggregator
  with no content of its own, which left `SourceRepo` as the only published copy
  of where an item comes from -- the carrier unpublished and the carried the
  page. `ItemRepo.sources` reaches all 1,971 of them, so it publishes and six
  stop: `SourceRepo`; `CardRepo` (`Items.cardData`, all 273 measured on the
  built rows, not the 273-of-312 the ordered view suggests); `CardDropChanceRepo`
  (`Items.dropChance`, all 228, and its own `displayName` is `DONTFILL` on every
  row); `EnemyTableRepo` (`EnemyRepo.drops`, 353 of 365, the twelve missing all
  having no display name -- seven `frogFiller` variants, two birch trees, a
  giant, and `GrasslandsBoss` and `Boss6` with 9 and 10 drops); `SlabItemSortRepo`;
  and `UsesRepo`, whose 1,810 entries are rows of ten repositories nine of which
  publish. The named tables a drop points at were never `EnemyTableRepo`'s: all
  37 of `DropTable1` .. `DropTable39` are `DropTableRepo`'s, which publishes.
- **`Item.slabOrder` is hidden**, on the third allowed reason. Inserting one item
  renumbers every item after it -- 1,514 of a patch's changed rows -- and without
  this the renumbering would move off the page that no longer exists onto the one
  every reader opens.
- **Two facts moved onto the item and two were measured not to be facts.**
  `kind` (Equip 1,188, Quest 1,015, Consumable 222, Item 36) and `craftCategory`
  (82 rows, ten labels) are true of an item and were published nowhere, so
  `BaseItem` carries them and `ItemDetailRepo` stops. The other two stay off:
  `ID` was already declared hidden -- how a row is addressed, not what an item is
  -- and `levelReqToCraft` is an overloaded column that is a craft level only on
  equipment, where `Items` already carries all 967. Elsewhere it is a constant
  per family: **2 on all 280 cards, 3 on all 54 stones, 5 on all 32 statues, 1
  on all 102 carry bags**, and the models that read it publish what it actually
  means -- a chest's slots, a skull's charge, a bag's level.
- **A talent tab carries its talents.** It carried their ids, so its page read
  `1) 0 · 2) 1 · 3) 8`. A tab is also the only place a talent is reachable
  from: the 33 tabs lay out 428 of `TalentRepo`'s 680, and of the 252 they leave
  out **221 have no name at all**; the 21 named ones are unplaced duplicates --
  `Spare Change` and `Beginners Luck` at three ids each, `Kapow!` at four -- whose
  names the placed ids carry. So `TalentRepo` stops publishing. The cost is the
  one the model's own docstring recorded when it held ids: 33 tabs lay out 495
  slots over 428 talents, so **67 slots repeat**, and a change to a talent on two
  tabs is now reported on both. The three text fields the tab newly exposes are
  classified in `bonus_fields.toml` rather than left for the sweep to refuse.

- **A list element is named by what it is, not by where it sits.** `Talents [0]`
  said nothing and buried `Castle Convene` at the bottom of its own entry; the
  element now takes its name from the held model's `Meta.title`, so it reads
  `Castle Convene → Detail → Bonus`. An element nothing names keeps its index,
  which is then the only handle it has. **The name is a heading**, so the field
  that supplied it is not written again underneath -- unless something was there
  before, because a value moving from one name to another is a rename and the
  heading carries only its second half.
- **Three fields the game says twice are hidden**, on a fourth reason: a fact
  the row already carries one level up. `TalentDetail.id` and `.name` are the
  talent's own -- `Detail → Name | Castle Convene` under a heading reading
  `Castle Convene` -- and an attack move's `name` is its talent's name shouted:
  measured on 1.20d, **all 92 differ only in the game's capitals**.
- **`ActiveTalentRepo` stops publishing**, carried by `Talent.active` and so by
  the tab. 92 of its 93; the 93rd is a move no talent has.

  Together these take the tab's page from 209 lines to 158, and every entry on
  it now says which talent it is about.

- **A wrapper holding one thing is written as the thing.** `Enemy.drops` holds
  a whole drop table whose own field is also `drops`, so a page said `Drops`,
  and then `Drops` again underneath with nothing in between. 3.0 unwrapped that
  case by hand -- `# Remove the Drop: Drop: [] iteration`, on a model with a
  single field holding a list. Stated here over the **lines** rather than the
  models, because by then the wrapper's other fields may have gone for reasons
  the model cannot see: `EnemyTable` has three and two of them name the row it
  is already filed under. The labels are joined, and one that repeats its
  parent is written once.
- **`Meta.lift`: a block that *is* the row is written on the row.** A monster's
  `details` and a talent's `detail` are those rows' own columns, carried in from
  the repository that holds them, and `Details` was a word this project put
  between the reader and every field under it. Declared per model rather than
  applied to every wrapper, because a wrapper's name is sometimes the news --
  `Grants` says which of an item's sources these are.

  Asked as the label is made rather than as a pass over the finished lines, so
  it binds wherever the model is held, exactly as `Meta.hide` does: a talent
  lifts its `detail` on its own page and inside the tab that lays it out. Both
  shapes are covered, since a row that arrived carries its fields nested and a
  row that changed carries them as the path `Details -> Afk type`.

- **Seven more stop publishing, each measured.** `ItemSetRepo` (carried by
  `ItemRepo.itemSet`, all 420 -- it is keyed by the item, so every row of it is
  one item's set); `DetDropsRepo` (`ItemRepo.sources` has a Drop source for 773
  of its 826, and the monster's page carries the table it came from, so
  `Coins <- fm_rat 69` was on three pages); `CodeGrantRepo` (`ItemRepo.sources`
  carries 257 of 294 **and names the handler** -- `Killing a monster` against
  this page's every line reading `Quantity: 1`, its reference and call being
  hidden); `GameAttributeRepo` (the engine's save variables, whose rows print
  nothing -- of 254, 18 have a starting length, 10 a starting number, 8 a text,
  6 entries, 5 values); `MapSceneRepo` (`MapRepo` carries every field under the
  map's *name*, which is the difference between `43` and `The Royal Castle`, for
  165 of the 327 indices); `EtcBonusRepo` (a numbered lookup of bonus wordings
  other repositories point into); and `RandoListRepo`, whose changelog is
  dominated by `patch_notes` -- the developer's launcher announcement held as
  one underscore-joined string, so a diff of it is the whole announcement twice.
- **An item carries its set, not its set's name.** `Item.setName` was a string
  and lost the one thing a name does not say: how many items are in the set, and
  so whether a patch put another one there. It carries the `ItemSet` row and
  lifts it, so the item reads `Set name` and `Members` directly.

- **`ItemRepo` carries the specific item, so `SpecificItemRepo` stops
  publishing.** It was the second page about the same 2,461 items -- `Item` and
  `Items`, one letter apart in the wiki's index -- and what it held is on the
  item now: `Fudd Hat` reads its price, type, craft level, class, stats and
  upgrade slots *and* its sources, on one row, with the block lifted so no
  `Specific` heading stands in the way.

  **The annotation cannot name what the field holds, and that took three
  changes to say honestly.** It is one of twenty models chosen by `typeGen`, so
  the annotation can only be their root -- and pydantic then serialises by the
  declared type and drops every subclass field. Measured: a helmet embedded that
  way keeps seven keys of twenty-one. `SerializeAsAny` fixes the JSON, and the
  TypeScript then has to say the same thing or it ships a type narrower than the
  data:

  * an import can name a **symbol distinct from its file**, which is what
    `AnyBaseItemModel` out of `baseItemModel.ts` needs and what the machinery
    could not express -- it emitted `import { baseItemModel }`, the file's name
    as a symbol;
  * a `SerializeAsAny` field **declares** that union, so it exists wherever the
    field is written;
  * and the base's subclasses are collected for it, so `export --only ItemRepo`
    writes all twenty-two arms rather than referring to a type built by a
    repository that is not in the run.

  What a repository actually built still wins where it is known: a full export
  keeps the twenty models `SpecificItemRepo` produces, and the class tree is the
  fallback.

  1.19 -> 1.20a is now **24 pages and 4,172 lines**, from the 40 and 4,894 this
  task started the round with. **48 repositories changed and 24 publish.**

  The bonus index gains 104 grants from `TalentTreeRepo`, which is the
  duplication `bonus_fields.toml` already records for `TalentRepo` (111) and
  `TalentDetailRepo` (109) over the same talents: a count of grants there has
  never been a count of bonuses in the game.

- **A bonus grant is headed by what grants it.** `BonusGrant` is keyed by the
  row's key within its own repository, which is what makes a grant addressable
  and is not what a reader knows it by, so the page read `Grants [33]` and put
  `Chippy` underneath as a field. It declares `Meta.title = "name"` now and the
  element-naming rule reaches it: `Chippy -> Text | 2x Total Damage, and 2x
  Class EXP gain`, one line per grant.
- **A bonus is the section it heads.** The row was `total-damage` -- the stable
  id its page is addressed under, not what a player calls it -- and every bonus
  sat under one heading saying `Bonus`, which is a grouping of nothing.
  `Meta.title` names it `Total Damage` and `Meta.kind` makes it the section, so
  a patch note reads as fifteen headings a reader can scan. Grouping by `group`
  -- Combat, Alchemy -- was the other candidate and says less: a reader wants
  the bonus that moved, not the system it belongs to.

  **A row the section already names is not named twice.** Where a model's
  `Meta.kind` names the same field as its `Meta.title`, the heading has said it
  and the fields move up into the space the second copy was taking.

  The bonus page goes from **216 lines to 129** -- fifteen sections rather than
  one -- and the patch from 4,206 to **4,120**.

- **A grant says which `Green Mushroom` it is.** `+15% Accuracy` from
  `Green Mushroom` does not say whether that is the monster, the card, or a
  companion named after one, and the name alone is the same name in all three.
  `Meta.qualify` names the field that answers -- here the repository the row
  lives in -- and it is written beside the name rather than as a line of its
  own: `Chippy (Companion)`, `Fire Hardhat (Upgrade)`,
  `Anti-Rodent Power Move II (Armory Upgrade)`. The qualifier is a name, so it
  keeps its capitals and drops the `Repo` suffix that only our own class names
  carry, and it joins the heading, so neither half is written again underneath.
- **`column(late=True)`: a column a later build added is absent, not an error.**
  This is the one that mattered. `CompanionDB` is **eight columns in 1.19 and
  twelve in 1.20** -- the game added an upgraded copy, its cost and what it does
  -- and `Companion` declared `Meta.width = 12`. So 1.19 raised **170
  `RowWidthError`s, built nothing, and exported no file**, and the comparison
  read all 174 of 1.20's rows as arrivals: `173 added`, 1,916 lines, nearly half
  the patch, published as the game's news when it was this project's model
  failing to read the older build.

  It was invisible to the format version, which exists for exactly this: both
  sides were re-derived with *today's* code, and today's code cannot read 1.19.

  `expected_width` now counts only the columns that are not `late`, so a short
  row is read as far as it goes and the late fields take their default --
  declared per column rather than by loosening the width, because a row that
  *lost* a column is still the fault `RowWidthError` exists to catch. `late`
  also defaults the field, so "may be absent from the row" and "may be absent
  from the model" are said once. `Companion` declares no `width` at all now: a
  hard number has to be edited every time the game widens the row, and the last
  time it was widened it was edited to the wider row and stopped reading every
  older build.

  Measured on a from-scratch re-derivation of both, 1.19 -> 1.20:

  * `CompanionRepo` is **4 added and 169 changed**, not 173 added. Four
    companions arrived; the other 169 gained the upgrade tier, and King Doot's
    `x1` moved from -53 to -66.
  * its page falls from **1,916 lines to 913**;
  * `BonusRepo` falls from 15 changed to **6**, and its page from 129 lines to
    51 -- the phantom grants were downstream of the same bug. `Total Damage`
    gained three things, not seven: Chippy, Ancient Golem, Frog and Valenslime
    were all in 1.19;
  * the patch as a whole is **24 pages and 3,036 lines**, and its arrivals fall
    from 924 to **755**.

- **9999 is not a price, and a description repeated back is not a second
  bonus.** The game keeps `CompanionDB` a fixed width by writing an upgrade for
  every row whether or not it sells one: `upgradeCost` is `9999` on **87 of the
  169**, and every one of those 87 also carries its own description in the
  upgrade's description column -- **not one row has the sentinel and a
  description of its own**, which is what says the two are one sentinel rather
  than a coincidence. All four upgrade columns go together, because the other
  two are a tournament power and a bonus for a copy the game does not sell, and
  keeping them left 87 rows reported as changed for a `+` that does not exist.
  Read as `None`, so 82 companions changed rather than 169 and the page falls
  from 913 lines to **491**.
- **A companion is filed under the banner it is pulled from.** `CompanionPoolRepo`
  already names them from `overrides/names/companion_groups.toml` -- Legacy,
  Fallen Spirits, Shallow Waters, Exclusive Pets, Spectacular Pets, which is
  what `{{CompanionTable|group=...}}` on the wiki is already called by -- and
  the name was reachable only by joining to that repository, which
  `data_pages` did by hand. `Companion` carries `group` and declares
  `Meta.kind`, so the page sections by banner and the hand-join is gone.

  Its **image needed nothing**: `Template:CompanionTable/image` falls back to
  `<Name> Idle.gif`, which is the file `{{MonsterDisplay}}` already draws.

- **A row the page reports by nothing is counted by nothing.** A page's
  `changed` was the differ's raw count, taken before any hiding, so `Item` said
  **1,520 changed over a page listing four** -- the other 1,516 being the slab
  position it hides, a number a reader cannot reconcile with what is in front of
  them. It counts a changed row where the page either lists it or has a collapse
  note standing in for it, which is what the note's own count was already for.
  `Item` reads **28**; the patch's changed total falls from 3,400 to **1,894**.
- **The game's own empty is not a value.** A text column the game has nothing
  to put in holds `_`, its space, and `Special type | _` was written on every
  enemy that has no special type. It counts as nothing on a one-sided row for
  the same reason a zero does.
- **A position is a number, not an index.** `Elements [40]` reads as code;
  `Elements 41` reads as a patch note. Counted from one, which is the rule the
  numbered scalar lists already go by -- `[0]` is an array index and a reader
  counting a list starts at the first.
- **A page does not comment on what it will not show.** A collapse note --
  `19 rows changed only in Members. It rose by 3.` -- stands in for rows the
  page does not list, so on a page it is a remark about something a reader
  cannot see. Same rule as `RowLine.hidden`, and like it the note still reaches
  the terminal, the markdown and the app, where those rows are shown.
- **A container is a heading, not a path.** A row that *arrived* wrote its
  nested fields under the field holding them and a row that *changed* wrote
  them as `Castle Convene -> Active -> Cooldown`, so the same data read two
  ways depending on which side of the patch it fell. The changed side takes
  the arrived side's shape: `Castle Convene`, then `Active`, then the stats.
  `_inside` and `_elements` build the children and the field that holds them
  becomes the line they sit under, which also gives the collapse and the lift
  one shape to work on instead of two.

- **A card is compared as a card, under the set it belongs to.**
  `CardItem.cardData` is hidden so the same row is not reported twice -- once
  under the card's own name and once under the item that is a card of it -- and
  `Card` declares `Meta.kind = "category"`, so the page reads `Bosses` rather
  than `Card`. **The game does not write the set on the card**: only the card's
  position in `CardStuff`'s outer array says which set it is in, and the
  thirteen names are a person's, already written in
  `overrides/tables/item_tables.toml`, where the category also feeds the
  card's own `category` field.

  Declaring that hide found a blind spot worth more than the hide.
  **A repository's declared model is not always the model of its rows**:
  `SpecificItemRepo` says `Repository[BaseItem]` and builds one of twenty
  subclasses per row, so a style read off the root knew five fields of a
  helmet's eighteen -- and silently dropped whatever those twenty declared.
  `CardItem.Meta.hide` naming `card_data` would have done nothing at all,
  because the root has no such field for the name to match. A style is now
  built over the root **and everything that inherits it**, which is the same
  fault the TypeScript union had one layer down, and it gives a helmet's stats
  their labels as well.

- **Two faults the first real upload found**, both of which had to be fixed
  mid-run:

  * **A byte order mark is not part of the first key.** Every Windows editor
    writes one, and so does `Set-Content -Encoding utf8`; read as plain UTF-8 it
    survives as an invisible character glued to `username`, and a credentials
    file correct in every visible way is refused as unparseable. Read as
    `utf-8-sig`.
  * **A dropped connection is the wiki refusing.** The client raised `OSError`
    straight past the `except WikiError` that exists to keep a half-finished
    upload's record, so an edit that timed out left six pages on the wiki, no
    manifest, and nothing saying which six. A network failure is now a
    `WikiError`, and a **write gets 120 seconds against a read's 30** -- a read
    asks for one page and a write hands one over, and `Changelog/1.20/Companion`
    is 78,511 characters, which is exactly where it stopped.

- **`wiki-changes --rebuild`, and the reason it had to exist.** A re-derivation
  is cached against the format and renderer versions, and **both are assigned at
  merge** -- so every re-derivation taken on a branch that has changed a model
  is served from a cache built before that change, silently, with a line saying
  it read the cache. That is how 25 pages of `Changelog/1.20` went onto the wiki
  carrying the data this task had already fixed, the companion page among them
  reporting the 173 arrivals it had shown were 4. The flag ignores the cache on
  **both** sides, because one side rebuilt against one served is the
  unlike-for-unlike comparison re-derivation exists to end.

- **An empty side is a space, not nothing.** `{{patchnote|Bonus||+0.1 sec|3}}`
  runs two pipes together and reads as a *missing* parameter rather than an
  empty one. The absent side already wrote a space; a side the game itself left
  blank now does too, and no page has `||` on it.
- **A named element keeps its own line.** The collapse was folding `Detonation`
  into `Detonation -> Bonus`. A wrapper is in the reader's way and a name is
  what they navigate by -- and it is where a renderer that can draw the thing
  puts the picture -- so only a wrapper collapses.
- **An ingredient says itself, the way a drop does.** `Component` already
  rendered losslessly and was never asked, so a bubble's requirements came out
  as `Quantity 10000` and `Kind Item` with the item itself eaten as the row's
  key. It joins `SAID`: `10000x {{ItemDisplay|Bubble N Chains}}`, one line, with
  the item drawn. Only an item is drawn -- `Liquid 4` is an index into a table
  of its own and the wiki files no page under that number.
- **A bubble is filed under its cauldron and a card loses its monster.**
  `Bubble.Meta.kind = "cauldron"` sections the page by `Power Cauldron`, which
  also stops `Cauldron` being written on every row. `Card.monster` is hidden: a
  card's name **is** the monster's name with " Card" after it, so the heading
  has said it already, in a word a reader knows rather than `fm_rat`.
- **The item page no longer changelogs its sources.** Where an item comes from
  is a table about the *sources*: one item's line moves whenever any monster,
  shop or handler that gives it moves.

- **A card's two unnamed columns are named, by the wiki's own answer.** They
  were `x1` and `x2` because nothing in the bundle reads them by a name, and the
  model's docstring said so and invited a rename. `Template:InfoCard` takes
  exactly two numbers per card, `reqtier` and `bonus`, and derives everything
  else from them -- and `Green Mushroom Card` publishes `bonus=12`,
  `reqtier=5.0` against that row's `12` and `5`. So `x2` is `bonus` and `x1` is
  `tier_requirement`.

  `core/wiki/item.py` had already been writing `("bonus", data.x2)` and
  `("reqtier", data.x1)` when it wrote a card's own page -- the answer was in
  the project all along and had never reached the model.

  **The seven tiers are `bonus` times one to seven**, which the wiki's template
  hardcodes beside the bare value, so a card's whole bonus table is that one
  number and a patch note printing all seven would report one change seven
  times.

  Naming them took `CardStuff` out of `reports/questions-for-the-developer.md`
  entirely, which is what that report is for; two tests that used it as their
  example of a grouped section moved to `SpelunkRocks`.

- **Three more stop publishing, all of them addresses rather than facts.**
  `MapRepo`, whose every field is one: `The Royal Castle` arriving says `Id 43`,
  `Portal requirements 1) 0` and a transition `To map 2` -- the map's index, the
  numbers the game checks before opening a portal, and where a door goes by
  *number*. `MapPortalsRepo`, which is two of those fields again keyed by the
  index instead of the name. And `CompanionPoolRepo`, whose members are
  positions in `CompanionDB`, so inserting one companion rewrites every pool
  after it -- and which banner a companion is pulled from is on the companion
  now, in a word, with its odds beside it.

- **A bubble's curve is one field, not three.** `x1`, `x2` and a `scaling`
  naming the game's own function are one fact, and `Scaling` -- the model the
  talents already held -- moves out of `talent_detail.py` into
  `models/common/scaling.py` so anything can hold it. `BubbleRepo` assembles it,
  because three columns are not a field.

  **The coefficients are not named, and are not meant to be.** `x1=2, x2=50,
  decayMulti` is *a multiplier approaching 3x, half of it at level 50* while
  `x1=23.5, x2=1.5, bigBase` is *23.5 base, plus 1.5 per level* -- `x2` is a
  rate under one function and an interval under another. `Alchemy/Power_Cauldron`
  calls `{{Bubble}}` with `|x1=1 |x2=0 |func=addDECAY` for *Roid Ragin*, so the
  wiki keeps them together and unnamed too, and `formula.describe` already reads
  208 of the 232 curves into English. This is the opposite answer to the card's
  two columns above, on the same test: the wiki names those and does not name
  these.

  **Bubbles are filed under their cauldron.** `Meta.kind = "cauldron"`, so the
  page reads as the alchemy screen does and the field stops being written on
  every row.

  Six more repositories hold the same shape -- 326 rows whose curve
  `formula` already reads -- and a sweep of all 165 is written up for the
  architect in
  [`.claude/notes/curves-across-the-models.md`](../notes/curves-across-the-models.md),
  with the counts, the two that speak a vocabulary `formula` does not read, and
  the 3,196 rows that carry arguments with no curve beside them and so are not
  candidates. **It is a note and not a task**, at the maintainer's word.

- **A growth curve is one sentence.** A talent's and a bubble's `Scaling` read
  as three lines that say nothing apart -- `Func decay`, `X1 60`, `X2 100` --
  and the three are one fact. `Scaling` joins `Drop` and `Component` in `SAID`,
  and `models.formula` supplies the reading it already had: *approaches 60,
  half of it at level 100 (decay)*, *5, plus 1 every 20 levels (intervalAdd)*,
  *multiplier approaching 7x, half of it at level 300 (decayMulti)*.

  **The function stays beside the reading**, so the line is still traceable to
  the row the game shipped. A curve `formula` has no branch for -- 24 of the
  232 bubbles -- is written as `addDECAY(1, 0)` instead: a name and its two
  arguments is a reference a reader can look up, and a sentence invented for a
  function nobody has read would not be. Written through `values.number`, not
  `Scaling.render`, which writes `1.0` where the game wrote `1`.

- **A lifted block is written at the row's own level.** `_inside` raised one
  one level down and the row path emptied the label instead, so an item whose
  set changed was headed by a blank `{{patchnote/bold||1}}` with its fields a
  level too deep.

- **An item does not say its own name twice.** `display_name` and
  `internal_name` are the only two of `BaseItem`'s seven fields that `Item`
  also has, and `Item` lifts the specific block onto the row -- so a renamed
  ring said `Display name | Bronze Div Ring | Silver Div Ring` and then said it
  again, under a heading that was already the name. Hidden on `BaseItem`,
  because the model that owns a field is the one that declares.

- **A very large or very small number is written as a power of ten.** The
  game's own source says `2e33` for the Ancientfish's health; parsed to a double
  and printed as an integer that is `1999999999999999891150461974085632`, which
  is 34 digits of precision the game never gave. Past `2**53` a double cannot
  hold every digit, so `values.reading` writes `2x10^33` there -- **125 of the
  export's 169,796 numbers**, all monster health, sell prices and the costs of
  upgrades, meals and bribes. And below a millionth, where a positional number
  is leading zeros a reader counts: **991 numbers, every one a drop chance**,
  down to `1e-9`.

  **`values.number` is unchanged and still writes an entity page.** Its stated
  reason holds there and not here: the wiki's templates do arithmetic on a drop
  chance, and there is a previous version of that page to compare against. A
  changelog line is neither -- it *is* the comparison, with both sides on the
  line. `{{Coindisplay}}`'s argument stays positional for the same reason, while
  the sentence beside it reads.

- **An NPC's placement stops being a patch note.** `derived_maps` is worked out
  here from the game's data and `NpcPlace.evidence` records what the working
  rested on, so `Bort` gaining `Blunder Hills` with `Evidence: actor` reported
  this project's inference as the game's news. Still exported, and its
  disagreement with `head.location` is still the finding it was written to be.

- **A build is always read at the current format.** The format version already
  answers exactly this question -- *did the shape of what the pipeline puts out
  change* -- and a worker bumps it in the fragment for the change that moved it.
  What was missing was anything asking.

  `wiki-changes` asked whether the two captures agreed **with each other**, so
  1.20 and 1.20d, both written at format 12 and both old, compared equal and
  were read as each recorded itself. It now asks whether each is at the current
  format, and re-derives when either is not; a pair already at it is not
  re-derived at all, which is what the counter is for.

  An extraction now records the format version it ran at, and `sections_for`
  **re-extracts rather than refusing** when that is not the current one --
  announced in the block a fallback is announced in, before it starts.
  `NotExtracted` now means only that nothing archived can rebuild them. A
  directory recording no version is unknown rather than current, the same way an
  unstamped re-derivation is.

  This reverses `sections_for`'s recorded rule, and its docstring now says so.
  The half of it that was right -- *a run that quietly does a different job
  first is a progress bar lying by omission* -- is kept in full: nothing here is
  quiet.

- **A page with nothing on it is not a page.** A repository whose every changed
  row moved only in fields it hides was still given a heading and two empty
  columns. `NpcRepo` between 1.20 and 1.20d is the case that showed it: two
  NPCs whose derived placement moved, hidden because it is ours rather than the
  game's, leaving nothing at all. Asked the way a renderer asks it -- a row that
  arrived or vanished is written whatever it holds, a row that only changed is
  written when it has something left to say -- and a repository that arrived or
  vanished whole keeps its page on that same reasoning. 1.20 -> 1.20d went from
  7 pages to 6.

`docs/commands.md` is regenerated, which also picks up drift that predates this
task: `--at-the-time`, `--settle`, `wiki-prose` and `wiki-data` are all on
`main` and none of them was in the committed page.

`format: true`, and **the hiding is still not what moved it.** 1.20d exported
by this branch and by `main` into separate trees and compared file by file:
**756 of 783 files byte-identical**, and the 27 that differ are exactly the two
models this task was asked to change and the TypeScript they generate --
`SpecificItemRepo` and `TalentTreeRepo`'s data, plus `talentTreeModel.ts` and
the twenty item models that inherit `BaseItem`. Nothing else in the export
moved.

The maintainer's original constraint -- "ignored in the changelog but not the
exports" -- is unchanged and two tests still hold it: `core/export/` imports
nothing from `core.diff`, checked by walking the syntax tree of every module
under it, and every field any model hides is still in that model's exported
schema. `Meta.hide` has never removed a field from an export and does not now.

`renderer: false`: nothing here reads or writes the deciphered logic.

**The changelog cannot show the two model changes until the format number is
assigned.** A changelog compares archived artefacts, and a re-derivation is
cached against the format version it was written at; both captures' caches say
13, which is what this checkout still reports. The pages read talent ids and an
item's old field list until the merge assigns 14 and the pair re-derives. The
export comparison above is the measurement that does not depend on it.

**Two of the brief's three faults were already gone.** The parent row that
printed its own children's JSON was fixed by commit `6ade7db`; re-rendered
today, a container line carries no value and no page in either pair holds an
ellipsis. The engine symbols in `Reference` were fixed at the source by task 80
-- they still appear on a page because the changelog compares *archived*
artefacts and every capture predates the format 13 bump, so they clear on the
next capture rather than needing anything here.

The collapse lines survive intact, including the one the brief singled out:
`1533 rows changed only in Order. It rose by 2 on 1180 and by 1 on 353.` The
only ones lost are `AssetRepo`'s `Size` collapses, which went with its page and
are what the assets comparison says better.
