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
- **Every companion group is named, and the three that looked nameless were the
  game's all along.** The buy screen draws no heading over the three pulled
  pools, which is why they were recorded as having no name; the Pet Park draws
  their banner headings, and the maintainer read **Legacy**, **Fallen Spirits**
  and **Shallow Waters** off them. Each name is **confirmed against the wiki by
  membership rather than by order** -- all 11 of Legacy's, all 12 of Fallen
  Spirits' and all 12 of Shallow Waters' companions are in the pool named,
  **35 of 35**. Each entry now says where its name was read: `glyph` and `font`
  for one drawn as a bitmap character, `seen` for one read off a running screen,
  and a test holds that every entry carries exactly one of the two.
- **`{` is the game's plus, not a slot to fill.** It writes `{5% All Skill
  Efficiency` where the wiki writes `+5%`, and the number is already in the
  string: on every row that opens with one, **23 of 26 equal the row's own
  `bonus` field**. **71 braces across 30 of the 93 companions** reached the data
  page as literal `{`. No companion string contains a `}`, and `+` already
  appears 35 times, so the two characters are distinct rather than one being the
  other's marker. Companion text substitutes it; **`core/wiki/item.py` still
  strips it and drops the plus with it**, which is recorded rather than fixed
  here -- it was measured on companions only.
- **The game runs two companion banners on two different pricing systems, and
  only one of them had been read.** Legacy gives **each companion its own
  weight** and scales it over **five** food tiers; Fallen Spirits and Shallow
  Waters split a band's share between its members over **four**. The two share
  no numbers at all. `core/extract/companion_legacy_odds.py` reads the second
  system off the syntax tree: the weights the companion screen pushes onto its
  own `_GenINFO[137]`, and the multipliers in the `COMP_foodtypeOdds` branch.
- **The weights are reciprocals, which is why three searches missed them.**
  The game stores `350` and the screen divides -- `100 / 350` is King Doot's
  0.28%. **None of the percentages the wiki prints is in the bundle in any
  spelling**, so a sweep for 0.28, 11.11, 15.1 and every band edge returned
  nothing and meant nothing. The number to have looked for was `6.62`. This was
  got wrong twice in this branch before the maintainer's screenshot settled it:
  first Legacy's chances were blanked as underivable, then restored as though
  the four-tier table priced them.
- **All three banners now reproduce the wiki**: Legacy **11 of 11** over five
  tiers, Fallen Spirits **12 of 12**, Shallow Waters **12 of 12** -- **31 of 35
  to the digit** and the other four a hundredth apart, all of them the commons
  at the first tier alone. **The game floors where this rounded**: its screen
  computes `Math.floor(x * 1e4) / 100`, and matching it turned agreement-within-
  tolerance into agreement outright on 31.
- **A band is clipped, not scaled past the end**, which is where the two odd
  bands come from: the greens rise with the tier but take only what is left, so
  they reach 27.04 rather than the 33.33 the multiplier alone gives, and the
  commons are the remainder and fall to nought. **"Tier 5 removes Legacy Common
  Companions" is that arithmetic** rather than a rule of its own.
- **Which banner is up is a saved option.** `PetSetInfo(999, n)` reads pool 2
  when `OptionsListAccount[351]` is nought and pool 0 otherwise -- Shallow
  Waters or Legacy, **never pool 1**, which is why Fallen Spirits shows in the
  Pet Park and cannot be bought. All 78 calls pass 999.
- **A fact may now read the whole file.** `Fact.block` takes None for a value
  the game keeps on an actor rather than in a `_customBlock_`; the weights are
  in no dispatch function, and refusing to look outside them would have made
  them unreadable.
- **The extracted odds reproduce the wiki exactly where they apply**: Fallen
  Spirits **12 of 12** and Shallow Waters **12 of 12**, within the wiki's own
  rounding. The only disagreements left are Legacy's, which is the finding
  above, and Exclusive's, where the wiki writes an explicit `0` for a companion
  that cannot be pulled and this writes nothing -- the same claim, differently
  spelled.
- **A talent said what it did and never by how much.** `TalentDescriptions`
  gives each of 680 talents four parallel lists and `TalentDetailRepo` read two of
  them; the second is ``[x1, x2, form1, y1, y2, form2]``, the two scalings a
  description means by *(Table 1)* and *(Table 2)*. They are now read, as a
  nested `Scaling` -- a function name and its two coefficients, which belong
  together and are meaningless apart, since `x2` is a rate under ``add`` and an
  interval under ``intervalAdd``.
- **Checked against the wiki's own hand-written parameters: 63 of 63.** Every
  parameter of all fifteen Barbarian talents, through the repository rather
  than off the raw table. The functions are the game's own and
  `models/formula.py` already evaluates every one, so nothing new was needed to
  turn them into numbers.
- **The question guard caught the first shape and was right to.** Loose `x1`
  and `x2` fields on `Talent` are placeholder names the unnamed-column report
  must be able to address, and they are not columns of its row. Grouping them
  under the model that owns them is both what the guard wanted and the better
  shape: a scaling is three things, not three fields that happen to sit
  together.
- **The talents go to Cargo in two tables, because a talent and its
  arrangement are two things.** `Talents` is one row per talent, **keyed by id
  and not by name** -- 680 rows carry 390 distinct names and one talent appears
  on as many as four tabs, so a name key would lose rows and join the wrong
  ones. `TalentTabs` is the arrangement: **485 slots**, 28 class tabs of 15 and
  5 special tabs of 13, holding 379 distinct talents.
- **Every number on every class page was checked against the data first:
  1,569 agree and 3 differ**, across the nine parameters the wiki types by
  hand. All three are the wiki being stale rather than the data being wrong --
  `Gilded Sword` has three rows and only one is on a tab, and `Charge Syphon`
  has no twin at all, so the page's `100 / 10` is the game's `4000 / 1000` from
  an older build.
- **`{` is *(Table 1)* and `}` is *(Table 2)*.** Across every class page the
  brace a description carries and the marker the wiki writes agree **342 of
  347**, and the five are one talent name reused by rows on no tab. **This is
  the opposite of what a brace means in a companion's text**, where the number
  is already written and the brace stands for a plus, so the two are converted
  by different code and neither guesses.
- **The pipe is the game's line break and cannot survive a template call**,
  where it would start a new parameter and take the rest of the sentence with
  it. It becomes `<br/>` in the data page, which is the same place the game's
  underscores are taken out.
- **A whole tab could be one query, and that was tried and dropped.** **90 of
  the 347 talent calls carry a note** and five carry a `max` -- a quarter of
  them -- and a one-query tab has nowhere to put any of it. `TalentFromStore`
  is one call per talent instead: every number comes from the store and
  everything hand-written is passed through, so a migration cannot silently
  delete a quarter of what people wrote.
- **Six talent names were spelled wrong, and a wrong name is a missing
  picture.** `TitleText` is `string.capwords`, which uppercases every word: the
  game's `FIST_OF_RAGE` became `Fist Of Rage` where the wiki writes `Fist of
  Rage`. `Template:Talent` builds `[[File:<name>.png]]` and MediaWiki forces
  only the *first* letter, so the two are different files. Measured against the
  live class pages, **347 of 353 were already right and exactly six were not** --
  four small words, one acronym, one letter after an apostrophe. They are
  spelled in `overrides/tables/talent_names.toml`, and the field stopped being
  `TitleText`, which would have re-derived every correction away.
- **The wiki spells one of them both ways, and only one image exists.**
  `Barbarian` writes `STR Summore` and `Squire` writes `Str Summore`; only
  `File:STR Summore.png` is uploaded, so **the Squire page has a broken talent
  icon today**. Publishing one spelling fixes it rather than choosing between
  two right answers.
- **`source` is not unused after all.** Nothing on the class pages sets it, and
  **all 43 special talents do** -- that page also sets `max` on all 43. Counted
  over both kinds of page the hand-written matter is `note` on 96, `max` on 46
  and `source` on 43, which is what `TalentNotes` declares. `parentTab`, on 41,
  is not stored at all: it names the tab a borrowed talent came from, which the
  two-call arrangement already says.
- **`TalentTable` renders a whole tab from one line**, and the notes survive
  because they are a **second table nothing generated writes**. Cargo's `join
  on` is an inner join, so joining the notes into the tab query would silently
  drop the **389 of 485 slots** that have none; the row template looks each one
  up instead.
- **The talents and their arrangement are two data pages, not one.**
  `Module:Talent/data.json` is 680 talents and `Module:TalentTab/data.json` is
  485 slots, on the maintainer's call and for the reason the tables are two: a
  build that only moves a talent between tabs leaves the talents untouched.
- **Whether one page could hold them was measured rather than guessed.** The
  wiki's own limit report for `Data:Companions` -- 93 stores in one parse --
  reads **6,273 of a million visited nodes, 12,646 of 2 MB of template
  arguments, and expensive-function count 1 of 100**. `#cargo_store` is not an
  expensive parser function, which is what would otherwise have capped a page at
  a hundred rows. At 1,165 stores the worst ratio is about **7.5%**, so one page
  would have worked and two is a choice about what changes together.
- **96 notes, 46 caps and 43 sources were lifted off the live pages** into
  `{{TalentNote}}` calls rather than retyped -- 133 calls over 132 talents.
  **`source` is not unused after all**: no class talent has one and **all 43
  special talents do**, which a sweep of the class pages alone had missed.
- **One talent needs two notes and the table says so.** `Happy Dude` is
  explained one way on `Beginner` and another on `Journeyman`, so `TalentNotes`
  carries an optional `Page`: a row naming a page wins there and the general row
  is used everywhere else. The maintainer's own field list had `Page` in it and
  this branch had dropped it.
- **Both tables carry a `NameKey`, written here rather than derived on the
  wiki.** An apostrophe cannot reach a Cargo `WHERE`: backslash escapes are
  stripped before the SQL is built, and two apostrophes are italic markup,
  which eats the opening quote as well. Deriving it in wikitext was tried and
  is fragile -- a value reaching a template may arrive as the character or as
  `&#39;`, so the same strip has two spellings to catch. **18 talent names
  carry an apostrophe and no companion name does**, but the two lists are the
  same author writing about the same game, so companions get the key too rather
  than wait to discover the first one as a broken page. 390 talent names and 93
  companion names, no collisions either side.
- **The notes tables display what they hold.** `Data:Talent notes` and
  `Data:Companion notes` render a sortable table as well as storing, so an
  editor can see the 133 entries that already exist instead of reading template
  calls. Checked before publishing: **no value would break a table cell** --
  six notes span several lines and one embeds a table of its own, and none
  begins a line with a pipe.
- **Two presentation choices moved out of the row template and into the
  editors' table.** The World 7 embargo image on nine companions and the colour
  on the exclusives were the wiki's decisions, not the game's -- the game gives
  those companions no rarity band at all -- and they were hard-coded against a
  group name. They are `CompanionNotes` rows now, so lifting the embargo is an
  edit to a data page rather than to a template.
- **`docs/publishing-to-the-wiki.md` records the shape and the traps.** Six
  pages per subject -- a data page the bot writes, a module and a store template
  that put it into Cargo, a data page that fires them, and a notes table only
  editors write -- and the wiki constraints that are documented nowhere a reader
  would look: that an apostrophe cannot reach a Cargo query by any escape, that
  `LENGTH()` is refused, that `join on` is an inner join, that a parser function
  strips the whitespace a heading needs, that a declaration does not build a
  table, and that `#cargo_store` is not an expensive parser function so size is
  not the limit anybody expects it to be. **Each cost a round of debugging**,
  and `action=parse` -- which renders without saving -- is written down as the
  way to find the next one before a page does.
- **The upload path is narrowed to the data pages, and the narrowing is
  enforced rather than remembered.** The bot will eventually send
  `Module:X/data.json` and nothing else: the module, the store template, the
  display templates and the notes page are written once by a person and then
  belong to whoever maintains the wiki. `data_pages.only_data` **refuses** a
  page that is not a `Module:*/data.json` under the `json` model, stopping the
  run rather than skipping it -- a page reaching that list is a change somebody
  made on purpose, and dropping it quietly would hide the decision. Today's
  three pages already satisfy it; the guard is for the fourth.
- **A Cargo query's result is a strip marker rather than text**, which is two
  more traps written down. `{{#if:}}` can test it; `{{#ifeq:}}` against the
  value it plainly holds returns false, and inside `[[File:...]]` the link
  never forms and the markup renders as literal text. A value has to be handed
  to a template with `format=template`, which delivers it as an ordinary
  parameter. And every single-value query needs `more results text=`, or the
  value arrives with a **More...** link stuck to it -- which is what put
  `[[File:World 7 Embargo.gif` on the page as text.
- **Extractable is not publishable, and the difference is the maintainer's to
  draw.** Asked for twelve companion pictures, this branch cut those and then
  offered eighteen more it had found -- which are **withheld from the wiki
  while sitting in the game files**, perfectly cuttable. The embargo is the
  wiki's, not the game's. **19 of 93 companions** are held behind the embargo
  image, each an `image` row in `CompanionNotes` so lifting one is deleting a
  line rather than editing a template. Written into
  `docs/publishing-to-the-wiki.md` because it is the one mistake here a null
  edit cannot undo: an uploaded image needs a sysop to remove.
- **A row that exists with an empty field is not the same as no row.** A
  single-value lookup that matches such a row returns something `{{#if:}}`
  treats as present, so the label renders with nothing after it -- the
  companions holding an `image` row and no source printed a bare **Source :**.
  Every lookup now carries `AND <Field> LIKE '_%'`, which is true only for a
  non-empty value; `<Field>!=''` is italic markup and `LENGTH()` is refused.
- **Documentation carries the rule, not the story of finding it.** `docs/` and
  the wiki pages' own documentation are rewritten to state constraints and
  instructions, with measurements kept and the process around them dropped.
- **`{{#switch:}}` fails against a query result too**, which is why a colour
  override did nothing: the row switched on the stored colour name and always
  fell to its default. A query result does work inside an HTML attribute, so
  `CompanionNotes` stores `ColourValue`, a CSS value worked out by the note
  template from a plain parameter, and the row uses it as it stands. Same
  shape as `NameKey`: compute the awkward form where it is easy, use it
  verbatim where it is not.
- **A companion's tournament power is two of the columns nothing read.**
  `_customBlock_Stuff2("PetTournyPOW", row, upgraded)` reads `CompanionDB`
  column **7** for a companion and column **9** when its second argument is 1 --
  and that argument comes from a field of the owned pet's own record, which is
  the upgraded copy sold in Pet Mart+. **93 of 93 companions have a higher
  upgraded power**, and power falls with the rarity band: King Doot 165, Rift
  Slug 125, Dedotated Ram 120, Slime 50. Both are published and the table shows
  them. **Column 8 remains unnamed** and stays on the developer question list.
- **Column 8 is the Pet Mart+ upgrade price, named from the game rather than
  the code.** Nothing in the bundle reads it by index, so it stayed a question
  until the maintainer read five prices off the shop: Pufferblob 3500,
  Dedotated Ram 2100, Molti 1400, Bloque 700, Santa Snake 450 -- **5 of 5
  match exactly**. The field is `upgrade_cost` rather than a currency name: it
  was reported as both green gems and Pet Crystals, and the number is the same
  either way. **A sentinel is not a price**: seven rows carry 9999 and are
  Glunko Supreme and the six Champion tiers, none of which the shop sells, so
  they publish no cost. 86 of 93 have one, 450 to 7,200 gems.
- **Nothing in the game says which `+` versions are released.** The game holds
  an upgraded copy, an upgraded power and a price for **all 93**, and no shipped
  list separates the released from the rest: the two sets' costs overlap
  exactly -- 1000, 1200, 1400, 1750, 2100, 2700, 3000, 3500 and 4500 each
  appear in both -- and a sweep of every extracted section found none that
  selects them. `PetUpg` is Breeding's, not companions'.
- **So the released set is `hasUpgrade` in `CompanionNotes`**, 19 rows the
  maintainer supplied. A companion without one shows no upgraded bonus, no
  upgraded power and a dash for its cost. **The upgraded bonus is also hidden
  when it is word for word the current one**, which is how a companion whose
  upgrade adds only tournament power reads -- 8 of 93 are written that way.
- **The talent table draws its own icon grid.** `Template:TalentPageTable` takes
  thirteen positional parameters and a Cargo result cannot be passed as
  parameters, so `TalentTable/icon` emits the same grid from the stored tab --
  five to a row, driven by `Position`, so a tab of any length lays out the same
  way. It sits **above** the two-column container rather than inside it, so the
  talents below still flow in two columns; a `bare=y` call draws none, because
  its output goes inside the page's own container, and such a page adds one with
  `iconsonly=y`. The hand-written template's thirteen slots fit a special tab and not a
  class tab's fifteen.
- **A seventh talent name was spelled wrong**, found by case-checking the
  special talents, which the first sweep had not covered: `Quest KAPOW!`, whose
  image is uploaded under that spelling and would have been missing under ours.
  **42 of 43 were already right.**
- **A tab slot whose talent the game never named is left out.** 50 of the 485
  slots hold an id with no name; without the guard the fourth special page
  rendered its four talents and nine blank blocks. `Special Talents` is now
  four calls -- 14,072 bytes to 1,951 -- and its four sections map one to one
  onto the first four special tabs, 13 + 13 + 13 + 4 = **43**, the count the
  page already had. The fifth tab holds one placeholder and no page.
- **The pages this project does not generate are kept in `wiki/`.** Twenty-one
  templates, modules and data pages, with a README saying which page each file
  is and who writes it. Nothing else on disk recorded them.
