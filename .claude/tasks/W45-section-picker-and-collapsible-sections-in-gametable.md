# Task W45 — Section picker in GameTable, and subject fixes: Caverns, Summoning, Tome, Research, Breeding, Vendors, item pages

**Merged 2026-10-12** (the maintainer: fewer, larger tasks): this brief now also holds W47, each below as it was written. One survey stop covers all of it; the parts may be built in any order.

**Model:** Opus · **Size:** XL · **Touches:** `Module:GameTable` and `Template:GameTable/styles.css` (a sections function), its doc page, a new editor template, `Module:Caverns`'s Justice cases and the Monument Of Justice tab, `MediaWiki:Gadget-GameCalculator.js` (a link opening a collapsed section), the articles the rollout converts

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

**Starts after W34 merges** (the maintainer, 2026-10-07): `Module:GameTable` is
W34's until then. W34's direction: the data page keeps data only, the layout
lives in `Module:<Subject>`, generated once by the bot and then the wiki's, and
`Module:GameTable` is a library. Read W34's decisions and
`Help:Bot Data/Modules` when it merges, and merge `main` first.

## What the maintainer asked

On the Monument Of Justice tab (`The Caverns/Glowshroom Tunnels`):

> I am thinking we could have all NPCs at the top of the list of the NPC
> interaction and a user can click on an npc and it takes them to their table.
> Each individual NPC should be collapsible ... perhaps these work better as
> tables at full width.

After the sandbox rounds: "We can probably have them uncollapsed now, since we
have the TOC", and then:

> I really like this new collapsible styling, we should use it more often

Answers (2026-10-07):

- **Justice went live first** (the maintainer, 2026-10-07: "You can go live
  with this with one more change - I want the empty reject box to say Nothing
  ... and then let the task migrate it"): this task moves it onto the shared
  function.
- **Scope**: the module function, an editor template, and a rollout survey.

## What there is, measured 2026-10-07

- **The Justice tab, live 2026-10-07**: `Module:Caverns` 103625 (`p.justiceCases`),
  its own stylesheet `Template:Caverns/styles.css` 103624, and the tab text on
  `The Caverns/Glowshroom Tunnels` 103626. A verdict with no effect says
  Nothing (37 Reject boxes). Built from the draft agreed in the sandbox:
  `User:BigCoight/sandbox/Justice Cases` (with `/Changes`, the tab text red and
  green), drawn by `Module:Caverns/sandbox` and styled by
  `Template:Caverns/sandbox`. The files are in
  [`context/drafts/justice-cases/`](../context/drafts/justice-cases/):
  `Module_Caverns.lua` (live 103342 with a new `p.justiceCases`), `styles.css`
  and `justice_tab.wiki`. What it draws:
  - **A case box** (`T.pageInput`, `justicecase`) that recomputes every amount
    growing with the case, in the gadget: `ceil(case / 5)`, and The Harbinger's
    Court Coins on approving also `× (1 + 0.25 × floor((case − 1) / 13))`
    (`JusticeAccept`, read in the 1.22 code).
  - **A picker**: 17 NPC cards in game order (portrait 48 px, name, case
    count), each a link to its section.
  - **One section per NPC**, starting expanded: the whole head (portrait,
    name, count, ▾/▸) is the toggle (`mw-collapsible-toggle`, set to
    `float: none`, since MediaWiki floats a toggle right); a full-width table
    flush inside (Case 50%, Approve, Reject).
  - **A phone** (below 850 px): each case's text across the section, Approve
    and Reject side by side under it; currency words hidden, icons kept.
  - **The game's facts**: `{` and `}` in what an NPC says are the larger Court
    Coins and Popularity amount of the two verdicts; 43 cases tagged with what
    Approve needs (`coincheck`, `popcheck`, `chestcheck`, `dismisscheck`); signed
    amounts green and red, × with a tooltip where they grow; the editors' 20
    `note=` notes under their case.
- **Later the same day, live**: `Module:Caverns` 103644,
  `Template:Caverns/styles.css` 103643, the tab text 103638. Added since the
  draft: a **case calculator panel** (title, what it does, the box, a hint);
  Approve and Reject heads at 130 px; editors' notes in the theme's note colour
  (`--note` in `MediaWiki:Timeless.css` 103635: `#4fd8e8` dark, `#0e7c86`
  light), which any table's notes can use; **sets**: cases an NPC brings with
  the same words (Grumblo's 44–47 and 71, and 70 and 87) drawn together, the
  words once with "One of N outcomes", later lines starting with a plain bold
  OR, no divider inside a set (`tr.cj-in-set`). The function carries all of
  these. `MediaWiki:Timeless.css` also gives a tab panel 2 px of room on the
  right (the maintainer's revision 103631): a full-width table in a tab kept
  losing its right border.
- **W34 converted `Module:Caverns`** to its final form (103680, 2026-10-07):
  tables read with `T.rows('Caverns', ...)` and values with `T.values(...)`,
  `p = T.subject('Caverns', {})`; `p.justiceCases` unchanged apart from those
  reads. Build on the live revision, never on the drafts in
  `context/drafts/justice-cases/`, which predate it.
- **The gadget**: main's copy of `Gadget-GameCalculator.js` has an addition not
  yet published (commit `b058140c`): a link to a place inside a collapsed block
  opens it. The live gadget is revision 102951. Tested by the maintainer from
  the console ("Works!"). It is published with this task, with a go.

## What it builds

1. **A sections function in `Module:GameTable`**: groups of rows (each with a
   name, picture, count line and its rows) drawn as a picker and one
   collapsible section each, in the Justice shape: the head as the toggle,
   expanded by default, a table flush inside, the phone layout. The classes
   are GameTable's (`gt-…`), in `Template:GameTable/styles.css`. Options at
   least: picker on or off, start collapsed, the picture size.
2. **An editor template** wrapping any hand-written section in the same block
   (head with picture, name, count line, ▾/▸; content inside), named in
   capwords.
3. **Justice moved onto it**: `Module:Caverns`'s `p.justiceCases` drawn
   through the function, the same on the page; `Template:Caverns/styles.css`
   emptied of what GameTable now holds, and listed for the maintainer to
   delete if nothing is left; the gain and loss colours and the case
   box are general enough to be GameTable's too, if the survey finds other
   users.
4. **The rollout survey, a stop**: every long grouped list on the wiki (a table
   split by heading rows, a run of same-shaped tables under subheadings), with
   its length and a proposal per page; converted only with the maintainer's go.

## How it runs

1. **Read-only, a stop**: the function's spec and the template's parameters,
   drafted on the Justice tab and two other real lists in the sandbox at
   375 px and desktop; the rollout list.
2. **Publish, with a go per change**: `Module:GameTable` and its styles, the
   template, the gadget, then `Module:Caverns` on the function, then the
   rollout pages in batches.

## Coordination

`Module:GameTable` is W34's until W34 merges. W44 (bonus stacking tags) may
draw tags in GameTable cards: agree the order of GameTable changes with it.
Messages to the wiki agent only when it must act (ready to merge, a clash, a
blocker).

## Acceptance

- The Justice tab draws as it does live today, through the GameTable
  function, with no error at 375 px or desktop.
- A link to a section inside a collapsed block opens it.
- The template and the function are on `Module:GameTable/doc` and
  `Help:Bot Data/Modules`.
- **CHECK, DON'T RECALL**: every count above re-read from its source.


---

## Merged in: W47 — Issue #4 subject fixes: Caverns, Summoning, Tome, Research, Breeding, Vendors and item pages

**Model:** Opus · **Size:** L · **Touches:** the subjects and modules named below, repositories and code facts where none hold the data (the maintainer's go asked at the first stop), the item pages' recipe part, the `Vendors` article

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** Subjects follow W34's form; a new fact is a shape first (`/capture`). **Lean**: fewest calls, short reports.

### Source

GitHub issue #4 (tomxc), items found 2026-10-12, quoted in short:

1. Sentinel Passages: a table of efficiencies for each Trench layer in Cavern 17, like the Evertree efficiencies table.
2. The Caverns, Minau Measurement: a second calculator per card giving the multiplier formula for each measurement type at each quantity (e.g. Ancient Golem kills to multiplier).
3. Summoning upgrades (each colour): a card shows its max level where there is one, and the calculator stops there.
4. The Tome, "Current Leaderboard % Thresholds": the hand-typed intervals become a table of the next 12 dates from today and the 1 before.
5. `{{#invoke:Research|shapes}}`: no `description`; each card reads "Multiplies Grid Bonuses by (multiplier)x", 2 decimals, as the game writes it (`Research[5]`, `NotateNumber(..., "MultiplierInfo")`).
6. Breeding: the group `BRuh` hidden from the Territory Fights and Territory & Spices tables.
7. Items: a Misc effect text with `Xp` writes `XP`.
8. Item pages: an item from a Recipe unlock shows the unlock requirement above its Recipe table, automatically.
9. `Vendors`: every table drawn from the game's code (prices, stock), no hand rows or notes.

### How it runs

1. **Read-only, a stop**: each item's code lines and plan, which need a new repository or fact, drafted in the sandbox at 375 px and desktop.
2. **Build and publish** in batches, with the maintainer's go per change.

### Coordination

W40 (Gaming, bonus lists), W43 (notes), W45 (sections) and W46 (pets) run beside it: agree any shared module first. Messages to the wiki agent only when it must act.

### Acceptance

Each item done as quoted, from the game's code, with no error at 375 px or desktop. **CHECK, DON'T RECALL.**
