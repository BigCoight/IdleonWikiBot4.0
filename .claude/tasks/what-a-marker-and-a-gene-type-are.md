# Two questions the developer's notes raised and did not answer

**Found while doing task 93, 2026-09-06. Unnumbered; the architect numbers it at
merge.** Both are single lines to put in front of the game's developer, and
neither fits any question the report already derives -- question 3 asks about
columns of a table, and these are not that.

## Which `Qindicator` number means what

`Qindicator0.png` through `Qindicator6.png` are the markers drawn above an NPC.
The game picks between them and **nothing records what each number means.**

It is the missing half of `MainQuests` column 2. That column is compared against
the player's dialogue position to decide whether `Qindicator6.png` is drawn, so
the honest reading is *"the index at or past which this NPC shows indicator 6"* --
and what indicator 6 means is exactly what is not written down. One line settles
the column: it stays `x3` until then, on task 93's rule that **one call site is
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
the question. The entry keeps the name task 69 gave it and carries the finding as
a comment.
