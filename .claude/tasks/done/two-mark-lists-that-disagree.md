# Two mark lists in the tree, and they disagree

`core/bonuses/text.py` has held `MARKERS = "{}$^~[]"` since the bonus index was
written, for taking marks *out* of a line before matching it. Task A104 added
`core/bonuses/marks.py`, which says what each mark *is*, for putting a number in.

**They are not the same eight characters.** `text.py` omits `#`, which
`marks.py` has and which the game writes 44 times in the sections it ships in
English -- *"You've found # of these so far"*, and 8 of `GamingPalette`. So a
bonus line carrying `#` reaches `matchable()` with the mark still in it and
matches on a character that is not a word.

**Why this is a task and not a one-character edit.** `plain()` feeds the bonus
index, and adding `#` changes its output for every string that has one. What
that does to the groupings is not obvious and is not guessed at: `reports/`
counts bonuses per topic, and a line that starts matching differently can move
between topics or stop matching at all. Measure the index either side and say
what moved, then make the edit.

The other half is whether the two lists should be one. `text.py` wants a set to
strip; `marks.py` wants a vocabulary with a meaning and a no-save rendering per
mark. One module can serve both -- `MARKERS` becomes `frozenset(VOCABULARY)` --
and then they cannot drift again, which is the actual point.
