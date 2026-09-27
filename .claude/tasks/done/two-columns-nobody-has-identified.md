# Two columns nobody has identified, and the sentence needs them

Task A105 settled 681 marks. Two are recorded as unsayable for a reason that is
not *the save has it* -- they are numbers sitting in the row, and nothing says
which column.

**`GuildBonuses`, the small-guild bonus.** The sentence is *"+}% GP earned if
your guild has ] members or less..."*. The row is

    [Bonus_GP_for_small_guilds, 194, 335, <text>, 200, 50, decay, 50, 0, 2, 10, 10]

`]` is the guild size the bonus stops at. **200 and 50 both read as a guild** and
nothing in the bundle picks between them: no rule reads `CustomLists.GuildBonuses`
at all. Columns 5, 7 and 6 look like the curve (`50`, `50`, `decay`), which would
leave 200 -- but "looks like" is what this file exists to keep out.

**`CoralReef`, the Gallery upgrade.** *"The Gallery gives +{% higher bonuses, @
and has +} more slots for Trophies"*. Two values on one row, and the row holds
ten unnamed numbers. `{` is presentation like every other `{`; `}` is a slot
count that could be several of them.

Both belong on the developer question list with their section named, which is
where an unlabelled column goes. Answered, each is a one-line change from
`unsayable` to `presentation` in `overrides/tables/readouts.toml`, naming the
column.
