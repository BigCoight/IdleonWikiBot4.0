# Task 15 — Generate and maintain the developer question list

**Status: ready.** The document exists and is seeded by hand; this task makes it
generated, so it stays true as the corpus moves.

The instruction behind it: *"Go through all logic files and find the save
references that we don't know. Go through the indexes we are not sure of and add
the tables they come from, be very specific with the questions we ask."*

## The rule that shapes everything

**The document is independent of this codebase.** It is a list of questions about
Legends of Idleon's data, for the person who wrote the game. It is not a status
report on this project, and a reader who has never heard of this project must be
able to answer every question in it.

So the generator must **not** emit:

- repository, module or class names from this codebase — `BubbaGiftRepo`,
  `AssetRepo`, `tools/port.py`
- file paths from this project — `docs/still-to-port.md`, `overrides/`,
  `_rules.json`
- decision numbers, task numbers, or anything from `.claude/`
- how many ports a given answer would unblock, or any other internal consequence
- the word "we" doing project work — "we prefix them all `save.`", "our proposal
  loop"

It **should** emit: the game's own section names, index numbers, actual values at
those indices, call-site counts, and a plainly worded question. Section names and
index numbers are the game's own vocabulary, so they stay.

The first hand-written draft failed this — it opened with "blocks
`BubbaGiftRepo`" and cited internal docs throughout. The rewrite is the target to
match.

The internal consequences are still worth knowing, so keep them — just not here.
Write them to a second file for this project's own use, and let the two share one
analysis pass rather than being computed twice.

## Style

**Condensed dot points.** Asked for specifically, after the first draft came back
too prose-heavy. One bullet per question, evidence inline, no paragraph preamble.
Group by container or section, not by question type. Every bullet should be
answerable in a word or a line, by someone with limited patience.

## What to build

`tools/questions.py`, rendering the document the way `tools/asset_families.py`
renders its report and `tools/port_coverage.py` renders the tracker. Follow those
two — they are the house pattern.

The measurements the hand-written version rests on, so yours can be checked
against them:

| | |
| --- | ---: |
| Containers read with a literal index | 55 |
| Of those, **not** a shipped section — nothing can name them | **52** |
| Sites in those 52 | **1,794** |
| Unidentified ragged indices | **24** |

### 1. Numbered save slots

Walk every rule for `save.<Container>[<literal>]`. Group by container; collect the
distinct slots used and the site count.

**Split shipped from unshipped.** A container that is also a section can
potentially be named from its own table; one that is not cannot be named by
anything, and those are the questions. Today that is 52 of 55.

Drop anything already bound in `overrides/section_indexes.toml` — an answered
question must not be asked again.

### 2. Ragged indices, with the data at them

For each unidentified index, pull the **actual row** from the extracted section
and show a preview with its width. This is what turns "what is `Spelunky[36]`?"
into "`Spelunky[36]` holds `Hustle, Rizz, Joy, Courage, Mindful, Savvy` —
Charisma trait names?", which is answerable in one word.

Include the **already-named neighbours** in the same section as the basis for a
guess — `[37]` being known made `[36]` guessable, and that did most of the work in
the hand-written version. The neighbour's name may be used to reason, but do not
print this project's binding table as if it were the game's.

### 3. Propose an answer where the data supports one

A question carrying a guess is answered faster than one that does not. Propose
only from evidence actually shown: values that plainly read as names, or a width
matching a named sibling index in the same section.

**Never propose from a size coincidence.** 127 asset families match some row count
exactly and nearly all of those matches are meaningless. A width matching a named
sibling *in the same section* is evidence; a width matching an unrelated table is
not.

Mark a proposal as a proposal. Nothing here may reach `overrides/` unconfirmed.

## Follow-up questions to add

None of these has been run; each needs a pass the current analysis does not do.

- **Which containers are written but never read, and vice versa?** A slot only
  ever written is probably a cache; one only ever read is probably save state or
  shipped data. The cheapest discriminator available for question 1, and it may
  answer most of it without asking anyone.
- **Which slots are read with a computed index** rather than a literal? Those are
  invisible to this analysis, so report the count — otherwise 1,794 reads as the
  whole problem when it is only the part that can be enumerated.
- **Which sections have rows the game never reads?** Either dead content or
  something read from a part of the bundle that is not deciphered. Both are worth
  asking about.
- **The `DN` / `zDN` suffix.** If it is confirmed to mean "not saved", every such
  key can be flagged automatically and question 1 largely answers itself.

## Acceptance

- `python -m tools.questions` regenerates the document.
- **A reader who knows the game and not this project can answer every question.**
  Grep the output for this project's vocabulary and fail the run if any appears —
  that is a cheap test and it is the one that matters most.
- Every ragged-index entry shows real data and its width.
- Every proposed answer rests on stated evidence, and none on a bare size match.
- Answered entries survive regeneration. Decide how — a marker file, or a
  hand-maintained section the generator writes around — and say why.
- Sections stay short. Past a screen of bullets, split rather than prose.
- Tests, ruff, mypy clean. `tools` is already in `pyproject.toml`'s mypy list.

## Depends on

Nothing hard. Reads the deciphered rules, the extracted sections, the index
overrides and the port tracker, all of which exist.

Better after **Task 11** — a cleaner corpus makes text matching less fragile. Not
blocked on it.
