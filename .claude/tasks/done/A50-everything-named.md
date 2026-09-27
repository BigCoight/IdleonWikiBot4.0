# Task A50 — Everything named, and a way to judge it

**Status: ready.** The largest task on this board. Ordered after 48 and 49 if
either is running; it touches `overrides/`, `core/tools/`, `core/logic/` and the
app.

The maintainer, 2026-08-30: *"I want a task that will name every single unknown
index… weighted by how confident it is. I dont care how long it takes I just want
every row to be named… By the end of the task each one should have a proposed
name… I want everything collected and everything named. We can fix it later. I
want a way to see what proposals are good and what are bad… Perhaps we also need
a way in gui to edit the proposals."*

**Worktree: yes** (decision 190). This task writes nothing to `archive/`, so take one and skip the queue. Commit and stop -- you cannot merge from a worktree and must not try.

---

## What this changes, and why it is still safe

**This inverts the project's default.** Until now nothing is named unless the
evidence proves it. From here, **everything carries a proposed name and the
evidence is what you sort by.**

That is not a repeal of decision 22. **Decision 22 is about what *binds*** — what
reaches the export, the pages and the wiki — and that does not move.

**The maintainer, 2026-08-30: *"We still have `--with-proposals`… If we dont want
proposals we do not have to have it."* Verified, and it holds in three layers:**

1. **Opt-in.** `--with-proposals` is off by default; nothing proposed appears
   unless it is asked for, and each one is marked `?` rather than `=`.
2. **Structurally unreachable from the pipeline.** `core/store/` never passes the
   flag — so `update` and `rederive`, the patch-day path that fills the archive,
   **cannot write a proposal into a capture even by mistake.** That is better
   than a warning: there is no code path.
3. **A warning where a person can still do it.** `logic --markdown
   --with-proposals` run by hand prints a loud warning naming the destination,
   because `_rules.json` is what `archive capture` reads verbatim into a capture
   that can never be regenerated. It survived Task A40's move and Task A44's
   docstring sweep with its reasoning comment intact.

So the leak path is closed, and the check stays as the proof: **`logic
--markdown` without `--with-proposals` must be byte-identical** before and after
this task.

- **Only `confirmed` binds.** A proposal is read by the reports and refused by
  the annotator, exactly as today.
- **Confirming stays a human act.** Nothing in this task promotes anything.

**So the remaining risk is not leakage — it is confirmation at scale.** Hand-editing
a 2,228-line TOML is doing safety work right now: it is slow, and slowness has
been stopping bad names. A review view with an edit button removes that friction
deliberately, so the friction has to be replaced by something better —
**evidence in front of the eye at the moment of the decision**, and no way to
accept in bulk.

## The scale, measured on 1.20c

| Unnamed | Count |
| --- | ---: |
| **bare numeric subscripts with no name at all** | **1,693** |
| index annotations only proposed | 197 |
| **input parameter sites** (5 distinct letters: `t` 433, `i` 126, `s` 11, `r` 1, `n` 1) | **572** |
| asset families unidentified | **268 of 304** |
| ragged section indices in the report | 48 |
| `_customBlock_` functions the corpus does not cover | **179 of 236** |
| string equality comparisons in rendered rules | 97 |
| resolved spans | 12 |
| index annotations already confirmed | 124 |

`overrides/save_indexes.toml` is **2,228 lines** and `section_indexes.toml` is
**940** — the two that make the folder split worth doing.

---

# Part 1 — the store, and it comes first

Everything else writes into this, so it is built and settled before a single
name is proposed.

## One folder per table, one schema for every subject

`overrides/save_indexes.toml` and `section_indexes.toml` become directories, one
file per container or section. **The maintainer asked for this and the reason is
merge behaviour**: one file per subject means a regeneration touches only the
subjects that moved, and a hand edit to `Holes` is never in the same file as a
regenerated `OptionsListAccount`.

**Every proposal, whatever it names, carries the same fields:**

| Field | |
| --- | --- |
| `name` | the proposal, or absent |
| `verdict` | `confirmed` · `proposed` · **`rejected`** · **`unreachable`** |
| `confidence` | see below — derived, never assigned |
| `source` | which route produced it, **never blended** |
| `evidence` | what that route actually saw |
| `tried` | for `unreachable`: the routes that were run and found nothing |

**`rejected` is the field the maintainer did not ask for and will want by
week two.** Without it, every regeneration re-proposes the name you already
declined, and the review queue never shrinks. A rejected entry keeps the name
that was rejected, so the same suggestion is never made twice.

**`unreachable` is a real answer, and it is the maintainer's call** (2026-08-30):
*"no method reaches this"* is the verdict, recorded with which routes were tried.
`save.TowerInfo[9..17]` is the worked example — `TowerInfo` has **one** indexed
write in the whole bundle, and `idleon-efficiency` names no `Tower` index. **Nine
slots, no route.** Every row still gets a verdict; none of them gets a fabricated
name.

## Confidence is derived from the evidence, never assigned

**A number nobody can define is decision 22 with a decimal point, and worse,
because a number looks objective.** So confidence is a function of *which routes
agree*, and the function is written down:

- two independent routes agreeing (a write, and the transcription) — highest
- one route with strong evidence — the game's own code naming the slot
- one route with weak evidence — a container name, a content shape
- a size or shape coincidence alone — **not a proposal at all** (decision 24)

**Two routes agreeing only counts when the routes are independent.** Task A24
already checked this for `idleon-efficiency` — 3.0 never named a save index, so
nothing we hold shares an origin with their atlas. **Any new route must be
checked the same way before its agreement is allowed to raise a score.**


## Organise the overrides folder

**The maintainer, 2026-08-30: *"I want them to be in their own folders. Organise
might be the word I was looking for."*** 30 flat TOML files, and the flatness
hides that they are five different kinds of claim.

**A proposed layout, with every one of the 30 placed and nothing left over:**

| Folder | Files | Entries | What a file in it claims |
| --- | ---: | ---: | --- |
| **`names/`** | 8 | 3,128 | *this unnamed thing is called X* — inference, governed by decision 22 |
| **`tables/`** | 15 | 1,780 | *the game ships no data for this, so a person wrote it* |
| **`sprites/`** | 3 | 702 | which sheet is which monster, and how it is cut |
| **`layout/`** | 3 | 74 | *you would rather look for these in one place* |
| **`archive/`** | 1 | 262 | what a build is called |

```
names/    save_indexes/ section_indexes/ (folders, per Part 1)
          asset_families · logic_inputs · logic_ids · logic_names
          save_containers · port_map
tables/   npc_heads · randolist · custom_sources · drop_inserts · enemy_tables
          item_tables · dungeon_traits · hole_tables · gem_shop · sailing_islands
          spelunking_chapters · colosseums · cauldrons · post_offices · worlds
sprites/  sprite_grids · sprite_sheets · sprite_groups
layout/   scale_families · placeholders · asset_groups
archive/  versions
```

**The `names/` against `layout/` split is the one that carries information**, and
it is already recorded rather than invented here. Decision 124 says
`asset_groups.toml` is *"the one override here that needs no evidence"* —

> *"a family binding claims the game's data says something and can be wrong about
> the game; a group claims only that you would rather look for these pictures in
> one place, and can only be wrong about what is useful."*

**Putting those in different folders makes that visible in the tree** instead of
only in a decision file nobody opens. A worker adding to `names/` knows it needs
evidence; a worker adding to `layout/` knows it does not.

**`port_map.toml` is the one placement worth arguing about.** It is in `names/`
here because a rename is a claim about correspondence that must be evidenced — a
claimed rename must name a 4.0 repository that exists and reads a section the
fork's did, or the report raises. **If you think it belongs elsewhere, say so.**

**Every import path and every reader changes.** That is the same shape as
decision 102's move and the same risk: the code fails loudly, and **nothing tests
a document.** Grep the briefs, prompts, decisions and reports for the old paths.

## The one real defect in there

**Otherwise the folder is healthier than "cleanup" suggests**, so nothing else
here is a sweep. All 30 files open with a header, the field vocabulary is
consistent (`evidence` 481, `verdict` 249, `source` 227, `note` 201), and no key
names a section or repository that no longer exists.

**A header that lies.** `versions.toml` says

> *"**Unlike every other file in this directory, this one is written as well as
> read** … Everything else here is hand-written only."*

**Two files are written by code, not one.** `section_indexes.toml` is written by
`core/tools/reports/index_atlas.py:write_overrides` — and that function's own
docstring records why it matters:

> *"Before this, a run replaced the file outright. **Five hand-worked entries
> were lost that way** the first time it was run after they were added,
> silently, which makes 'edit freely' a trap rather than an invitation."*

So a worker reading `versions.toml`'s header believes `section_indexes.toml` is
safe to regenerate wholesale. **It is not, and the incident has already
happened.**

**The rule to leave behind: every override file's header states whether code
writes it, and what a regeneration does to a hand edit.** That is a property of
the file, and it is exactly what a person needs before typing in one.

**Two smaller things:**

- **`reason` against `note`.** 6 sites in `port_map.toml` against 201 uses of
  `note` elsewhere. It may be legitimate — a rename's justification is not a note
  about a name — so **decide and record which, rather than unifying on sight.**
- **Ten files hold under twenty entries.** Consolidating them is *not* wanted:
  each is a distinct subject and decision 73's rule holds here too — a thing
  filed by convenience is a thing nobody finds. **Say you considered it and
  left it.**

**This part is bounded and does not grow.** If the folder split in Part 1 turns up
more, report it rather than absorbing it.

**Above all: `write_overrides`' merge behaviour survives the split.** A
regeneration keeps every entry already present, including ones this run cannot
name and ones it can. **Prove it by regenerating twice with a hand edit in
place** — the verification already asks for this and it is the same guarantee.


## And the rule browser gets a dropdown, like the data browser has

The maintainer, 2026-08-30: *"I also want the app to have a dropdown for the
rules as is for the repos."*

**The asymmetry is real: the data browser lets you pick, the rule browser makes
you type.** `data.html` has `<select id="repo">`; `rules.html` has a search box
and a "residue only" checkbox and nothing to choose from.

**The unit is the logic function, not the rule** — measured:

| | |
| --- | ---: |
| repositories in the data browser's dropdown today | **165** |
| **logic functions** | **57** |
| rules | 1,069 |
| rules per function | median **11**, max **102** (`Holes`), 11 functions have exactly 1 |

**A logic function is the rule browser's repository.** `Sailing` holds 23 rules
the way `ItemRepo` holds 2,458 rows, and **57 is less than the 165 the existing
dropdown already carries**, so the shape is proven at larger scale. A flat
dropdown of 1,069 rules is not the ask and would not work.

Picking `Holes` still gives a page of 102 rules — which is exactly what picking
`ItemRepo` does, and the data browser already lives with it.

**Keep the search box** — the maintainer, immediately after: *"But I also want
the search, may be useful."* A dropdown serves *"I know where I am going"*;
search serves *"I do not"*. They answer different questions and neither replaces
the other.

**And they compose rather than being two modes.** The dropdown narrows to a
function; the search filters what is shown. Searching inside `Holes`' 102 rules
is more useful than either alone, and it is the case a reader actually has —
*"the one in Holes about wells"*.

**The dropdown carries an "all functions" entry**, which is today's behaviour and
must stay reachable: searching the whole corpus is how you find a rule when you
do not know which function it lives in. **`residue only` keeps working with
both.**

---

# Part 2 — the naming rounds

**Order them by how much evidence exists, strongest first**, so the store fills
with good entries before the guesswork starts and the review queue is worth
opening on day one.

### Section and save indices — the bulk

**1,693 bare subscripts and 197 existing proposals.** Routes, in evidence order:
the game's own writes; `idleon-efficiency` transcribed **by hand, key by key**
(Task A47 finished this sweep — build on it, do not redo it); content shape where
the entry names itself; the container name as a last resort.

**`idleon-efficiency` is a second opinion, never a source** (decision 76c). A
name from it alone is still a proposal, agreement with our own inference is
strong evidence, and disagreement is a finding to report rather than a tie broken
in their favour.

### Spans — a name for the group

`save.TowerInfo[9..17]` should name **the range**, not nine slots. The span is
already derived (Task A27) and noted on the loop header (Task A29); what is missing
is that the group can hold a name of its own. **12 spans exist today** — small,
and the shape matters more than the count, because it is a different kind of
entry: one name over many slots.

**A span's name and its members' names are not the same claim.** Naming the group
does not name slot 11.

### Input parameters — 572 sites, five letters

`t` in 433 rules, `i` in 126. The mechanism exists — `overrides/logic_inputs.toml`
and `docs/logic-inputs.md`, built by Task A27 phase 3, which shipped **the proposal
side only** and deliberately left the applier for a round with confirmed entries
in it.

**The evidence rule is already settled and must not be relaxed:** a match requires
the container prefix, because without it `e[t]` reads as evidence that `t` indexes
a container called `e`. That cost 11 of 141 candidates and **all 11 were decision
22's failure exactly**.

### The dispatch keys

**179 of 236 `_customBlock_` functions are not in the corpus at all**, because
they take their arguments straight with no string key for `logic.dispatch` to
see. The 97 string equality comparisons in the rendered rules are the visible
half of the same thing.

**Establish what these actually are before proposing anything.** The harness
(Task A38) reaches 237 rule functions and is the only route to them; whether they
belong in the corpus is a finding, not an assumption.

### Asset families — 268 of 304

Unchanged rules: a family enters a round only if the bundle **builds its filename
by name** (decision 75), and a family every file of which another route already
names is not proposed (decision 122). **Rounds run out of evidence before they
run out of families**, and under this task that produces an `unreachable`
verdict rather than a padded proposal.

### Proposed repositories

*"New repos to be made that, if they cannot infer what a row does, proposes one
too."* `reports/unread-sections.md` ranks **149 tables nothing reads**, and it
says in its own header that plenty of them are interface scaffolding.

**A proposed repository is a proposal like any other**: it carries a verdict and
evidence, it does not get generated into `repos/`, and *"this table looks like a
`TieredUpgrade`"* is a width match — **a hint and nothing more**.

---

# Part 3 — seeing and judging it

## A review view, whose job is ordering rather than listing

**There will be thousands of proposals. A list is unusable.** The view earns its
place by deciding what to show first, and the ordering is the design question:
**impact × uncertainty** is the obvious axis — a slot read by forty rules and
scored low matters more than one read once and scored high.

Every row shows **the evidence, not just the score.** The score is a summary; the
decision is made on what the routes actually saw.

## Editing in the app

*"Doing it text based could be hard and tedious."* Agreed, and the app already
runs commands, so the machinery is there.

**Three constraints, and the first is the one that matters:**

- **No bulk accept.** Not "accept all above 0.8", not "accept page". The friction
  being removed was doing real work, and one-by-one with the evidence visible is
  what replaces it. **A confirmation is a claim about one thing.**
- **An edit writes the same file a human would edit**, in the same format, so the
  text route keeps working and the two never disagree.
- **Rejecting is as easy as accepting**, or the queue only ever grows.

---

## What "every row is named" is allowed to mean

| Verdict | |
| --- | --- |
| `confirmed` | a person said so. Binds. |
| `proposed` | a route produced it, with evidence and a score |
| `rejected` | a person said no. Never proposed again. |
| `unreachable` | **no route reaches it**, with the routes tried recorded |

**Coverage is measured over rows with a verdict, not rows with a name.** A run
that reports 100% named and includes fabrications has failed the task it was
given.

## Do not

- **Do not let a proposal reach default output.** The check is that
  `logic --markdown` is byte-identical without `--with-proposals`.
- **Do not promote anything to `confirmed`.** That stays the maintainer's act.
- **Do not invent a name for something no route reaches.** `unreachable` is the
  answer and it is the maintainer's own call.
- **Do not blend sources.** Where a name came from is part of what it is worth.
- **Do not let a size or shape match become a proposal** (decision 24).
- **Do not build a bulk-accept control**, however much the numbers invite one.
- **Do not re-derive the three deferred off-by-ones** as fresh findings.
- Do not regenerate over a hand edit. The folder split exists to make that
  impossible; prove it.

## Verification

- **`logic --markdown` without `--with-proposals` is byte-identical**, before and
  after. Paste it.
- Every row in every subject carries a verdict. **Report the split** — confirmed,
  proposed, rejected, unreachable — per subject, and the unreachable ones with
  their `tried` lists.
- The confidence function is written down and **a worked example is given for
  each band**, from the real corpus.
- Regenerate twice and show a hand edit surviving — in the split
  `section_indexes` **and** in `save_indexes`.
- Every override file's header says whether code writes it. `versions.toml` no
  longer claims to be the only one.
- The review view orders rather than lists; say what it orders by and show the
  first screen.
- The rule browser has a **function** dropdown of 57, the search box still works,
  and picking one shows that function's rules.
- **There is no way to accept in bulk.** Say so, and show what the accept path
  looks like.
- Tests, `ruff`, `mypy --strict` clean; the archived `_rules.json` untouched.

## If you need more

`context/decisions/foundations.md` — decisions 22 and 24, which this task is
under, not around; `context/decisions/identification.md` for every naming route,
what `idleon-efficiency` is and is not, why the transcription stopped, and the
save-slot verdict scheme this generalises; `context/decisions/app.md` 151–153 for
what the app may do and how a destructive act is confirmed;
`context/state/logic.md` for the span and input measurements;
`reports/unread-sections.md`, `save-slots.md`, `unknown-indexes.md`,
`asset-families.md`, `logic-inputs.md` for the live backlogs.
