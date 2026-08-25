# Task 15 — Generate and maintain the developer question list

**Status: ready.** The document exists and is seeded by hand; this task makes it
generated, so it stays true as the corpus moves.

AJ, 2026-08-25: *"Go through all logic files and find the save references that we
don't know. Go through the indexes we are not sure of and add the tables they come
from, be very specific with the questions we ask."*

## What exists already

`docs/questions-for-the-developer.md`, written by hand on 2026-08-25 from a
one-off script. It is right today and will be stale after the next patch, which
is the reason for this task.

The measurements behind it, so you can check yours reproduce them:

| | |
| --- | ---: |
| Containers read with a literal index | 55 |
| Of those, **not** a shipped section — nothing can name them | **52** |
| Sites in those 52 | **1,794** |
| Unidentified ragged indices | **24** |
| Repositories blocked on those 24 | 28 |

## What to build

`tools/questions.py`, rendering `docs/questions-for-the-developer.md` the way
`tools/asset_families.py` renders its report and `tools/port_coverage.py` renders
the tracker. Follow those two — they are the house pattern.

### 1. Numbered save slots

Walk every rule in `_rules.json` for `save.<Container>[<literal>]`. Group by
container; collect the distinct slots actually used, the site count, and which
logic files they appear in.

**Split shipped from unshipped.** A container that is also a section under
`sections/<v>/` can potentially be named from its own table; one that is not
cannot be named by anything, and those are the questions. Today that is 52 of 55.

**Do not ask about slots that are already answered.** Cross-check
`overrides/section_indexes.toml` and drop anything bound there.

### 2. Ragged indices, with the data at them

For each entry in `docs/unknown-indexes.md`, pull the **actual row** from
`sections/<v>/<Section>.json` and show a preview. This is what turns "what is
`Spelunky[36]`?" into "`Spelunky[36]` is
`Hustle, Rizz, Joy, Courage, Mindful, Savvy` — Charisma trait names?", which the
developer can answer in one word.

Include, for each:

- the row width and the section's row count
- a truncated preview of the actual values
- **the already-named neighbours** from `overrides/section_indexes.toml`.
  `Spelunky[37] = CharismaBonus` is what makes `[36]` guessable, and that
  neighbourhood context did most of the work in the hand-written version.
- **which repositories the index blocks**, read from `docs/still-to-port.md`.
  This is the line that turns a curiosity into a priority — 28 ports are blocked
  on these 24 indices.

### 3. Propose an answer where the data supports one

A question that carries a guess is answered faster than one that does not.
Propose only from evidence actually shown — a matching width against a named
neighbour, or values that plainly read as names.

**Do not propose from a size coincidence.** Decision 24 exists because 127 asset
families match some repository's row count and nearly all of those matches are
meaningless. A width that matches a *named sibling index in the same section* is
evidence; a width that matches some unrelated table is not.

Mark a proposal as a proposal. It goes to the developer to confirm, and it must
never leak into `overrides/` unconfirmed.

## Style

**Condensed dot points.** AJ asked for this specifically, and the first draft was
too prose-heavy. One bullet per question, the evidence inline, no paragraphs of
preamble. Group by section or container, not by question type.

The reader is the game's developer, who has the master documentation and limited
patience. Every bullet should be answerable in a word or a line.

## Follow-up questions to add

Not in the hand-written version; add them as the generator can support them.

- **Which containers are written but never read** in the deciphered logic, and
  vice versa? A slot only ever written is probably a cache; one only ever read is
  probably save state or shipped data. This is a cheap discriminator for question
  1 and nobody has run it.
- **Which numbered slots are read with a computed index** rather than a literal?
  Those cannot be enumerated the same way and are currently invisible to this
  document. Report the count so the 1,794 is not mistaken for the whole problem.
- **Which sections have rows the game never reads?** An unread row is either dead
  content or something read from a part of the bundle we do not decipher, and
  both are worth asking about.
- **The `DN` / `zDN` key suffix.** 1,040 of DNSM's 262 distinct keys carry it.
  If the developer confirms it means "do not save", the generator can flag every
  such key automatically and question 1 mostly answers itself.

## Acceptance

- `python -m tools.questions` regenerates the document.
- Every ragged-index entry shows real data, its named neighbours, and the
  repositories it blocks.
- Every proposed answer names the evidence it rests on, and none rests on a bare
  size match.
- Answered entries survive regeneration — the "Answered" section is not clobbered
  by a rerun. Decide how (a marker file, or a hand-maintained section the
  generator writes around) and say why.
- The document stays condensed. If a section grows past a screen of bullets,
  that is a signal to split it, not to prose it.
- Tests, ruff, mypy clean. `tools` is already in `pyproject.toml`'s mypy list.

## Depends on

Nothing hard. Reads `_rules.json`, `sections/<v>/`, `overrides/section_indexes.toml`
and `docs/still-to-port.md`, all of which exist.

Better after **Task 11** — a cleaner corpus makes the regex over rendered text
less fragile. Not blocked on it.
