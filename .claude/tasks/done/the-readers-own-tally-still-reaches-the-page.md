# The reader's own tally still reaches the page

`core/wiki/data_pages.py:_says` splits a shop description into the sentence
about the upgrade and the game's live readout, and the readout half is published
separately as `totalBonus`. It splits exactly two shapes: a part beginning
*"Total Bonus"*, and a parenthesised clause containing `^`.

**A clause that is neither still reaches the reader.** On the spelunking shop,
1.21:

    27, 28   "@ You've found # of these so far."
    54-56    "which is currently ^!"

Those are a count of the reader's own, which is what `^` and `#` always are, and
the page has no reader. They render `?` since task A104 -- *"You've found ? of
these so far"* -- where before they rendered `x`. Both are noise; neither is
wrong in a way that misleads.

**Why this was left alone.** `_says` decides what `Description` holds, and
`Description` is a published Cargo field whose bytes task A104 was required not
to move. Widening the split changes it for every row it fires on, which is a
measurement and a decision of its own: whether a clause the game writes without
parentheses is a readout, or whether the rule should be *any clause holding a
mark that can never be a page value*.

The second of those is the better rule and it is one line, but it has to be
counted over `SpelunkUpg` and `gemshopDesc` -- the two sections `_says` runs on
-- before it goes in.
