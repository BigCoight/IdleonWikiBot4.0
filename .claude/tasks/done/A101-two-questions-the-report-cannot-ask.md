# Task A101 — Two questions the report cannot ask

**Found while doing task A93, 2026-09-06. Numbered 101 by the architect at merge.** Both are single lines to put in front of the game's developer, and
neither fits any question the report already derives -- question 3 asks about
columns of a table, and these are not that.

## Which `Qindicator` number means what

`Qindicator0.png` through `Qindicator6.png` are the markers drawn above an NPC.
The game picks between them and **nothing records what each number means.**

It is the missing half of `MainQuests` column 2. That column is compared against
the player's dialogue position to decide whether `Qindicator6.png` is drawn, so
the honest reading is *"the index at or past which this NPC shows indicator 6"* --
and what indicator 6 means is exactly what is not written down. One line settles
the column: it stays `x3` until then, on task A93's rule that **one call site is
enough where the site's own words name the value**, and here they do not.

The same line would settle `x1` more firmly. That one *was* named -- `marker`,
because its second element goes to `setYForImage`, which is the game naming a
sprite's vertical position -- and its first element is pushed alongside and read
nowhere observed.

## Which `PetStats` column `RandoLIST #55` fills

The developer's notes annotate `PetStats` as
`[ Name, Base Gene type, Filler, Filler, Filler, Index of pet in the chain ]`
and add *"filled in via RandoLIST #55"*, with the breeding-difficulty remark
beside it. **Which column is not said**, and the two candidates are the gene type
and the chain index.

Measured, `RANDOlist[55]` matches neither positionally -- 3 of 71 against the
gene type, 4 of 71 against the chain index -- so the game applies it at load and
the shipped column is a placeholder. That is worth knowing and it does not answer
the question. The entry keeps the name task A69 gave it and carries the finding as
a comment.


---

## What the work is, added at numbering

**Every question in the report is derived.** `core/tools/reports/questions.py`
builds each one by sweeping the models and the bundle, which is why the file
says *"Do not hand-edit"* and why it can be regenerated on any build. That is the
right design and this task does not change it.

But these two questions cannot be derived. They are not about a column of a
table, so question 3's shape does not hold them, and nothing in the bundle says
what `Qindicator6.png` means or which `PetStats` column `RandoLIST #55` fills.
**A question nobody can generate has nowhere to live**, and the two above are
sitting in a task brief instead of in the document that goes to the developer.

- **Give the report a place for a written question**, in the project's own
  idiom — an overrides file the report reads, the way
  `overrides/names/section_indexes/` feeds the derived ones. It carries the
  question, what is already known, and why it cannot be derived.
- **Put these two in it**, and check whether anything else has been carried in a
  brief for want of a home.
- **The report's header says `1.20d`** and the archive's newest capture is 1.21.
  Check whether it names the build it was generated from or a build somebody
  typed once.

## Acceptance

- **A written question appears in the report** alongside the derived ones, and
  is visibly a written one — a reader must be able to tell which questions the
  code found and which a person added.
- **Regenerating the report keeps it.** A hand-written question that a
  regeneration silently drops is worse than one in a brief.
- **Both questions above are in it.**
- **The report's build is the build it read**, or is said to be a pinned one on
  purpose.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.


---

## Two more, from Task A105

105 settled 681 marks and recorded two as unsayable **for a reason that is not
*the save has it*** — they are numbers sitting in the row, and nothing says
which column. The residue is kept at
`.claude/tasks/done/two-columns-nobody-has-identified.md`.

**`GuildBonuses`, the small-guild bonus.** The sentence is *"+}% GP earned if
your guild has ] members or less"*, and the row holds the number — but which
column is the member threshold is not written anywhere.

These are the same shape as the two above: a question the report cannot derive,
because the answer is not in the bundle. **Whatever home this task builds should
hold all four**, and the count in question 3's opening line should not pretend
they are column questions it can generate.
