# Task A86 — A name is evidence, or it is a position

The maintainer, 2026-09-06: *"can we merge 84 and 85 together, then make 85 more
broad into a naming pass, try again and rename all variables that are currently
unnamed"*.

**Absorbs Task A84 and Task A85** (decision 94). They were two halves of one
question — *does this declaration rest on anything?* — and the broad pass is the
third.

**Everything below was measured 2026-09-06 on `main` at `88c58ca`, 1.20d. Re-take
it.**

## The machine has done its half and nobody worked the queue

`idleonwikibot naming` proposes names by route and confidence. Today:

| kind | rows | confirmed | proposed | unreachable |
| --- | ---: | ---: | ---: | ---: |
| save slot | 2,862 | 0 | 1,952 | 910 |
| rule input | 850 | 0 | 555 | 295 |
| section index | 500 | 84 | 347 | 69 |
| asset family | 354 | 36 | 28 | 290 |
| dispatch function | 236 | 73 | 0 | 163 |
| slot span | 207 | 3 | 10 | 194 |
| unread table | 133 | 0 | 6 | 127 |
| **total** | **5,142** | **196** | **2,898** | **2,048** |

**196 confirmed against 2,898 proposed, and nothing rejected — the queue has
never been worked.** By confidence:

| confidence | proposals |
| ---: | ---: |
| 0.9 | **763** |
| 0.7 | **233** |
| 0.4 | 14 |
| 0.2 | 1,888 |

**Nearly a thousand at 0.7 or better are sitting unreviewed.** That is the
"try again" — not a new mechanism, a queue.

`--write-proposals` writes them as `proposed` and its help says outright that
**nothing is promoted to `confirmed` here or anywhere else**. That is the working
agreement in code: a report proposes, a person confirms. **This task does not
repeal it.**

## What "all unnamed" can and cannot mean

Say the honest thing early: **it cannot be all.**

- **2,048 are unreachable** — every route was tried and none reached them.
- **187 columns across 51 tables** are read with nothing naming them
  (`reports/questions-for-the-developer.md`, question 3; 208 readers, some
  tables read twice). They are `x1`, `x7`, `i9` because nobody has worked out
  what they hold.
- The 1,888 proposals at **0.2** are the weakest route firing, not a near-miss.

**Naming one of those is the failure this task exists to prevent** — decision 22,
and `x1` admits nobody knows while "X 1" makes the admission look like a name.
The win is the 996 at 0.7-and-up, plus however many of the 187 a reader of the
bundle can actually settle.

## The three pieces

**1 — A declaration that does nothing.** `META_KEYS` accepts `leaf`,
`Model.is_leaf()` exists, and **27 declarations sit across 26 models**. Nothing
calls it but its own two tests, which assert the accessor reads the key and never
that the key does anything — which is how it survived 27 declarations. **A green
suite is not evidence here.** Wire it up or take it out, but find in the history
what 27 authors meant by it first.

**2 — Five names that came from neither the game nor the wiki.** `StampData`
carries `upgrade_interval`, `start_value`, `material_cost_exponent`,
`starting_cost` and `coin_cost_exponent`; the wiki writes all five as `i4`,
`i6`–`i9`, and `core/wiki/item.py` says in its own words that **nobody has worked
out what four of the nine mean** — in the same file whose model names five.
`upgrade_text` (`i11`) holds text and is not in doubt. Find the evidence or drop
the name; a name nothing backs goes back to `i7`, which is what the wiki writes
anyway.

**3 — The broad pass.** Work the queue, highest impact first, and chase the
187 columns to whatever reads them in the bundle. 83's note said the route:
*find the function that consumes the table, and the answer either produces a
curve name or produces real field names* — which is exactly how `{{InfoCard}}`
settled the card's `x1`/`x2`.

## The standard, unchanged

**A name comes from the game or the wiki, never from what sounds right.** The
three routes that count are the game's own code reading the column, the wiki's
templates publishing it under a name, and a value that can only mean one thing
across every row that carries it.

Decision 22 cuts both ways here. A name nothing backs goes — **and a name a table
does back must not be stripped for tidiness.** This is not a cleanup pass.

## Acceptance

- **`Meta.leaf` accounted for**: what it was for, from the history, and every one
  of the 27 declarations either removed or doing something.
- **The five `StampData` names**, each with its evidence or its absence, and what
  happened to it.
- **The queue worked, highest impact first.** Confirmed and rejected counts, by
  route and confidence, against today's 196 and 0. **Every promotion carries its
  evidence**, and the maintainer confirms batches — nothing is bulk-accepted.
- **The 187 columns re-attempted against the bundle**, with the count settled and
  the count still open. The ones still open stay `x1` and stay on the developer
  list.
- **Nothing at 0.2 is promoted** on confidence alone. If one is, it is because a
  route was found, and the route is named.
- **How a measured name is told from an inherited one, on the field itself.**
  That is the durable half: today a reader cannot tell them apart, which is what
  made piece 2 possible.
- `format` measured — renames move the export. Tests, `ruff`, `mypy --strict`
  clean; test count has not fallen.

## If you need more

`core/tools/reports/unnamed_columns.py` explains why the question is asked per
column of a section rather than per field, and why `StampData` and
`PostOfficeUpgrade` cannot be addressed that way. `idleonwikibot naming --report`
writes the whole table with each row's evidence and, where nothing reached it,
the routes that were tried. `models/card/card.py` is the worked example of a
rename that had backing; `.claude/notes/curves-across-the-models.md` is 83's
survey and its Group C is this task's list.
