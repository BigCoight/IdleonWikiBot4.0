# W43: every game fact on a notes page read from the code

The read-only survey is `.claude/scratch/W43/survey.md` (measured 2026-10-12,
1.22 and the live wiki). Answers below, given by the maintainer on 2026-10-12
in a question round; each shows the reasoning it was chosen on.

## Measured

- 68 `Data:` notes pages; 140 pages holding note calls; 2,480 note calls
  (TableNote 1,891), 3,480 filled arguments.
- By class: the wiki's own 1,449; bonus-list rows 711 (244 rows, and Coral
  Reef's Daily Coral 3); free-text remarks 633; game facts 504; game text with
  the wiki's links 116; buff types 67.
- Notes in article calls: 10, all on the Caverns articles (6 `noteN=`, 4
  `{{Tooltip}}` in `headN=`).
- Card titles from a note: GameTable takes the first plain column as a card's
  title; on Bonus Ballot that is the `Type` note.

## Decisions

1. **A remark is read for values and rules.** A remark restating a value the
   code holds becomes a field (a quest's "Requires Lv. 35 Fishing", a talent's
   cap); a remark stating a rule the code applies becomes a field too, traced
   from that system's code (Meteor Shower's "+1 additional meteor every 10
   levels", Killroy's 100-second base time). Strategy, hints, locations and
   explanations of names stay the wiki's own. Chosen over values only because
   the maintainer wants as much as possible of what notes hold to come from
   the code.
2. **A card's title is the game's name; where the game has none, the wiki's
   name; a note that is not a name is never a title.** Where the wiki's name
   differs from the game's (Breeding's "Grasslands", the game's "The Grass
   Gang"), the game's name is the title and the wiki's stays a note. A table
   with neither has no title on its cards. The bot publishes what the game
   says; the wiki's names are kept where the game is silent.
3. **Bonus Ballot's cards have no title.** A ballot bonus has no name in the
   game, and its `Type` note is not a name (decision 2). `Module:BonusBallot`'s
   layout sets `title = false`, which `Module:GameTable` already takes.
4. **A heading tooltip passed in an article's call becomes a line under its
   table**, drawn from the subject's notes page: the Caverns tables' `Cap`
   tooltip, and the Caverns `noteN=` arguments, move to `Data:Caverns Notes`
   and the module stops taking them. A table-level note needing a
   `Module:GameTable` or `Module:Notes` change is agreed with W34 first.

## Ownership (proposed with the survey, not overruled)

- Buff-type notes (Caverns monuments' `type=`, Bonus Ballot's `type=`) are
  W40's, merged with W44.
- The Pet Mart notes (`inPetMart`, `petMartPrice` on `Data:Companion notes`)
  are W42's, merged with W46.
- The bonus lists' notes rows are traced into `StatBonusRepo` after W40
  merges; the other game-fact groups go first.

## Talent sources and caps (asked 2026-10-12)

5. **A talent's routes and caps come from the game, books or not.** Beside
   the books `TalentBookRepo` reads, a talent takes the other routes the
   game gives it: the Talent Library's VIP shelf (its membership threshold),
   a merit shop row (the merit names the talent; its cap is the amount per
   purchase times the most purchases: Goblet of Hemoglobin 5 x 10 = 50), a
   Dream Cloud's reward and an Upgrade Vault upgrade. The caps are worked
   out too: the VIP cap from the Library's own formula at its highest (396
   on the wiki today), and the 200 of Book of the Wise, Fist of Rage and
   Quickness Boots from the bubbles and talents that raise them. Chosen over
   sources alone so that no talent's cap stays a typed number.

## Rules read from the code (asked 2026-10-13)

6. **A rule read from the code is published as structured fields**, not as
   a sentence: the data names the parts (how often, the chance as the
   game's expression, each condition as a stat, a comparison and a number),
   with the game's variables named in an override table; the subject's
   module words them. Chosen over a bot-written sentence (the bot writes no
   prose) and over keeping the notes and checking them (a rule note can be
   wrong, as Justice case 25's omits the Popularity above 2 it needs).
