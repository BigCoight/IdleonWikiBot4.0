---
task: 70
bump: minor
format: false
renderer: false
---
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
- **The gem shop's section names were two lists out of step.** A section is its
  position in `MTXinfo`'s three-by-six grid and nothing else, and the override
  named six lists where the game has eight -- so every section after the gap
  wore another's name. The game's own tabs settle it: **all 111 purchases now
  land in a named section**, against 16 sections on 3 tabs.
- **33 of the shop's 144 slots are empty and were being published.** The wiki
  drew them as rows reading "Name Of Item" against a cost of -1. `NAME_OF_ITEM`
  marks them; the item id does not, because `Blank` is also the id on a real
  purchase. **A named slot holding no item is not a purchase either** -- that is
  two more, and dropping them makes Time Candy 4 and Limited Specials 7, which
  is what the game's own panel and the wiki's own typed table say.
- **The shop and the game name the same thing differently** -- a Legion
  Commander Hat is a Legion Commander Bicorne -- on 31 purchases, and which
  name a picture is filed under is whoever uploaded it's choice. The table tries
  both, spending `#ifexist` only where they differ: **105 of 109 find a
  picture**, against 103 of 111 before.
- **The Tome's unlock levels are the game's own formula.** `Summoning.TomeLvReq`
  reproduces **all 118** levels the page listed by hand, and a metric added in
  the middle moves every level after it -- by hand, an edit to the whole table.
  Against that page, **313 of 315 field values agree**; both differences are the
  wiki holding older numbers.
- **A scaling shape the enum does not know no longer drops the tome line.**
  Refusing to name a shape is right; throwing away the name, quantity and total
  with it fails in the one direction nobody notices, because a new metric simply
  would not appear. The five known shapes are also no longer a guess:
  `Summoning.TomePCT` branches on that number and each branch is the shape its
  name claims.
- **An NPC's birth weight, star sign and maiden name are not the game's.** No
  section holds a zodiac name and no rule makes one -- they are assigned at
  random. They were carried in an override lifted from 3.0's export, which meant
  carrying that export's damage: `str.strip("$$NEWLINE$$")` strips a *set* of
  characters, so 41 values beginning `$ N E W L I` had lost their first letter.
  All three are now rolled from the NPC's name, and the table carries none.
- **The NPC quests, infobox and dialogue are published**: 346 quests across 94
  NPCs, 121 NPCs and 1,550 lines. Against the wiki's own quest table the
  requirements and the consumed flag agree on **344 of 344**; the three
  difficulties that differ read 1 where the game says 10, which is a truncation
  the wiki inherited.
- **Notes are written where somebody would look for them.** For a subject with
  its own page the note lives on that page and is keyed there, not gathered on a
  data page; `Data:NPCNotes` queries them back so they can still be reviewed in
  one place. It asks twice, because Cargo's `join on` is an inner join and a
  note whose number names no quest would vanish from a joined table silently.
