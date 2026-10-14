# The event box's replacing prize is read on no build

**Touches:** `facts/misc/event_boxes.py`, `repos/` (the box rules), the Events tables

## Measured

The `event_boxes` fact's `rare` rule (a prize replacing the roll on every Nth
box below a count, or on 1 in M others, at K-1 in max(A - B x opened, F)) is
`null` for every box on all 53 archived builds, and the old reader's pattern
matched nothing in the 171 pre-1.00 bundles either. It was written for the
Easter egg's Bunny Ears, the 2021 Summer Cooler's Summer Shell and the Phone
Box's Apple Launch Hat.

On 1.22 the counted roll is still compiled into two boxes' branches, with no
prize after it:

    (0 == OptionsListAccount[25] % 5 && 1e3 > OptionsListAccount[25] || 1 == randomInt(1, 3e3))
      && randomInt(1, 0 | Math.max(500 - 3 * OptionsListAccount[25], 1))

(the other: `400 - 2 x opened`, at least 30, 1 in 1e3). Its result is
discarded: the box gives its rolled item whatever the draw.

## What to build

Find on which builds, if any, a box's code awards the replacing prize, from
the bundles. Where none does, the rule is not the game's: drop `rare` from the
fact and every table line drawn from it. Where some do, read it on those
builds and check the tables state the builds it applies to.
