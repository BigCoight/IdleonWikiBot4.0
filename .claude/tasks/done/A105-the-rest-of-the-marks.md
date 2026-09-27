# Task A105 — The rest of the marks

**Absorbs four findings Task A104 left** (decision 94). All four sit in the same
subsystem — `core/bonuses/marks.py`, `overrides/tables/readouts.toml`,
`core/wiki/data_pages.py` — and all four are kept at `.claude/tasks/done/`:

- `nineteen-sections-of-marks-nobody-has-read.md`
- `two-mark-lists-that-disagree.md`
- `the-readers-own-tally-still-reaches-the-page.md`
- `no-rule-reads-spelunking-upgrade-22.md`

**Read all four.** Re-take their measurements.

## The bulk of it — nineteen sections

104 built the vocabulary, the override file and the repository that checks
them, then filled in **one section**: `SpelunkUpg`, six readings said and nine
recorded as unsayable. Every other section renders exactly as it did, which is
the safety property the default was built for — **and it means one section of
twenty-odd is done.**

The rule 104 established and this must keep: **a reading is written per row and
never generalised.** `}` is a second per-level value in `TalentDescriptions`,
the target in `StarQuests`, a multiplier in `NinjaInfo` — and in `TaskShopDesc`
it is **a name and not a number at all**. That fourth reading was found by doing
the work, not by reasoning about it.

## Two small faults in the same machinery

**Two mark lists disagree.** `core/bonuses/text.py` has held
`MARKERS = "{}$^~[]"` since the bonus index was written, for taking marks *out*
of a line; 104 added `core/bonuses/marks.py`, for putting a number *in*. They
are not the same characters — `text.py` omits `#`, which the game writes 44
times in the sections it ships in English. **One of them is wrong and they
should not both exist without one deferring to the other.**

**The reader's own tally still reaches the page.** `data_pages.py:_says` splits
a shop description into the sentence and the game's live readout, publishing the
readout separately. It splits exactly two shapes — a part beginning *"Total
Bonus"*, and a parenthesised clause containing `^`. **A clause that is neither
still reaches the reader**, which is the same class of leak as `xx more amber`.

## The one that may not be a fact about the game

**`Rope Subsidy` is spelunking upgrade 22** and nothing reads it. Searching
every rule for `Spelunk("ShopUpgBonus", 22` finds nothing, while 18, 19, 21, 25,
27, 28, 38, 40, 43, 49 and 65 all have a use site, several in other files.

> *"either the escape-rope path is engine code the decipherer does not reach, or
> a rule that reads it is being dropped somewhere in extraction. **The second
> would be a hole in the export and not a fact about the game.**"*

**That is why it is in this task and not on a question list.** An upgrade the
game sells and no rule reads is the shape a missing rule has. 104 recorded the
mark unsayable on exactly this evidence and named the search in the entry's
`from`; if a rule turns up, that entry becomes a `says`.

## Acceptance

- **The nineteen sections worked**, or as many as the maintainer wants in one
  pass — bring them in batches, as 104 did, with the sayable and unsayable
  counts for each.
- **One mark list, not two.** Say which was wrong and what now defers to what.
- **`_says` no longer lets a third shape through**, shown on the clause that
  gets through today.
- **Upgrade 22 answered**: a hole in the export, or the game's own engine code.
  If it is a hole, that is a finding and probably its own task — say so rather
  than fixing it here.
- **A section with no entry still renders byte-identically.** That property is
  what makes this safe to do incrementally and must survive every batch.
- `format` measured. Tests, `ruff`, `mypy --strict` clean; test count has not
  fallen.

## If you need more

`.claude/tasks/done/A104-*` is what was built and why; the four findings above
carry their own measurements. `overrides/tables/spelunking_amber.toml` is the
house style for quoting a bundle expression beside an entry.
