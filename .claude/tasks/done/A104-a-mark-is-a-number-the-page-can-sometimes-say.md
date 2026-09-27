# Task A104 — A mark is a number the page can sometimes say

**The survey is `.claude/notes/marks-in-a-description.md`**, measured 2026-09-06
on 1.21 while putting the spelunking shop on the wiki. It is not restated here —
**read it first.** Re-take its counts.

The wiki asked for this. Three rows of the shop table read **`xx more amber`**,
because the bot writes `x` for a mark it cannot fill and the game's own sentence
already had an `x` after it.

## What a mark is

A description ships with marks where the running game puts numbers — six of
them, across twenty-odd sections:

| mark | count | stands for |
| --- | ---: | --- |
| `{` | 4,004 | the per-level bonus |
| `}` | 967 | **section-specific** |
| `$` | 207 | a running total |
| `#` | 93 | a count of the player's own |
| `^` | 35 | a count of the player's own |
| `~` | 24 | a running total |

`{` is the same everywhere and the bot already fills it. `^` and `#` are always
the player's own tally and **can never be a page value**.

## Why this is a task and not a patch

**`}` does not mean one thing.** Five sections, five readings — a second
per-level value in `TalentDescriptions`, the target in `StarQuests`, a running
total in `SummonUPG`, a multiplier in `NinjaInfo` and `Research`. Only the last
holds for spelunking. **A rule read off one section and applied to the other
twenty would put a wrong number on nine hundred descriptions.**

And whether a mark *can* be filled depends on which arithmetic it lands in.
`TOT[19] = max(10, 50 - b)` a page can say; `TOT[44] *= GrandDiscoveries_Total`
it cannot. The note has the indices.

## What to build

The note proposes the shape and it is a good one:

- **A mark vocabulary in one module** — what each mark is, and how it renders
  with no save behind it. `{` and `@` stay for the presentation layer.
- **`overrides/tables/readouts.toml`**, keyed by section, row and which
  occurrence. An entry rewrites a readout into an expression in the game's own
  marks — row 38 becomes `20 + {` — so nothing above it knows a page's
  formatting. **Quote the bundle expression beside each entry**, as
  `spelunking_amber.toml` quotes `AmberDenominator`.
- **Default to `x`.** A section nobody has done keeps exactly today's behaviour,
  and a row whose function reads the save is **written down as unsayable**
  rather than left looking undone.
- **A repository that refuses** when a named index stops holding the row it was
  written for, as `AmberRepo` refuses an upgrade that stops naming a colour.
- **Published beside the raw description, not instead of it.** The Cargo
  `Description` stays the game's sentence, marks and all; a second field carries
  it resolved.

## The maintainer's question, to answer first

Where a readout genuinely cannot be filled the bot writes `x` — the wiki's own
convention from `1 in x` — and next to the game's own multiplier `x` that reads
`xx more amber`. **Either a different placeholder, or the clause is dropped**,
the way the hand-written table dropped it. Ask before building on either.

## What must not happen

- **No rule generalised from one section.** `}` is the trap and 967 uses are
  behind it.
- **The wiki's hand-written table is not a source.** It is **wrong on three of
  these rows** — Nova Blast printed as `(1/Lvl)%` with the base 20 dropped, the
  Toll Tunnel rate without its floor of 10, Duplicate Elixirs without its cap of
  5. Ours will disagree with it, and ours is right.
- **Nothing is uploaded.** The maintainer decides what reaches the wiki.

## Acceptance

- **Every mark in the vocabulary, with what it stands for and its no-save
  rendering.** Six of them.
- **The spelunking rows the note lists as sayable are said**, with the
  arithmetic the bundle gives — and the ones it lists as unsayable are recorded
  as unsayable, not left blank.
- **`xx more amber` is gone**, and the maintainer's placeholder question is
  answered in the file.
- **A section with no entry renders exactly as it does today** — proven by
  comparing the descriptions of one untouched section before and after.
- **The refusal fires** when an index stops naming its row, shown.
- `format` measured — a second published field moves the export. Tests, `ruff`,
  `mypy --strict` clean; test count has not fallen.

## If you need more

`.claude/notes/marks-in-a-description.md` has the per-section readings of `}`,
the `ShopUpgBonus` indices that multiply by the save, and the row-by-row list of
what is sayable. `overrides/tables/spelunking_amber.toml` is the house style for
quoting a bundle expression beside an entry.
