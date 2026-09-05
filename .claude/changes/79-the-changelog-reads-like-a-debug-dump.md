---
task: 79
bump: minor
format: false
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

`docs/commands.md` is regenerated, which also picks up drift that predates this
task: `--at-the-time`, `--settle`, `wiki-prose` and `wiki-data` are all on
`main` and none of them was in the committed page.

`format: false` measured, not assumed: 1.20d exported by this branch and by
`main` into separate trees and compared file by file. **783 files, every one
byte-identical.** That is the maintainer's constraint -- "ignored in the
changelog but not the exports" -- and two tests now hold it: `core/export/`
imports nothing from `core.diff`, checked by walking the syntax tree of every
module under it, and every field any model hides is still in that model's
exported schema.

`renderer: false`: nothing here reads or writes the deciphered logic.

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
