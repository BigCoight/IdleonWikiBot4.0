# No rule reads spelunking upgrade 22

`Rope Subsidy` is upgrade 22 of the spelunking shop and its sentence is
*"Taking the Escape Rope exit will get you }x more amber than you actually
found!"*. Searching every rule in `generated/exported/latest/logic/` for
`Spelunk("ShopUpgBonus", 22` finds **nothing** -- while 18, 19, 21, 25, 27, 28,
38, 40, 43, 49 and 65 all have a use site, several in other files
(`Summoning`, `RoyalG`).

So either the escape-rope path is engine code the decipherer does not reach, or
a rule that reads it is being dropped somewhere in extraction. **The second
would be a hole in the export and not a fact about the game**, which is why this
is worth an hour: an upgrade the game sells and no rule reads is the shape a
missing rule has.

Task A104 recorded the mark as unsayable on exactly this evidence, and named the
search in the entry's `from`. If a rule turns up, that entry becomes a `says`.
