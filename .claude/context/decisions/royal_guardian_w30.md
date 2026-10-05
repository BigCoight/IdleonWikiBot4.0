# W30: Royal Guardian, Statue flairs, Birthday Card, Darts wind, Killroy

The maintainer's answers, 2026-10-05. Measured on build 1.22 (`N.js`
`49a106e5ea60`) and the live wiki the same day; offsets are into that bundle.

**1. An unreleased Royal Statue is one whose game text is a bare number.**
`Research[40]` holds `}千_TOTAL_DAMAGE`, `}千_DROP_RATE`, `}千_EXTRA_KILLS`,
`}千_CLASS_EXP`, then `4`, `5`, `6`, `7`. The subject leaves out a statue whose
text is digits only, so rows 4–7 are hidden today and a statue appears in the
build its text arrives.
- **Rejected:** a "world ≤ 4" cutoff in the subject (an edit at every
  release); a list on the notes page (a game fact on a notes page).

**2. The Royal Statues' names are read off the game's font picture.** The
statue screen (13,273,390) draws the name as one character of font 734
(`"毒,毎,殻,殺,段,殖,残,歳"`, by statue); each glyph is a 562 × 41 picture of
the name. Read off `font-734.png`: Heracles the Mighty, Plutus the Prosperous,
Ymir the Frostborne, Minerva the Resolute, Hephaestus the Unbroken, Odin the
Shrouded, Neptune the Unforgiving; the eighth is blank. No string in the
bundle holds them. They are kept in an override with each glyph's character,
and a test refuses the override when the code's glyph list changes. A hidden
statue's name is not published.
- **Rejected:** the names as the wiki's own on a notes page; the maintainer:
  the font first, notes only if it cannot be read.

**3. Royal Statues, the Orblet Shop, Statue Flairs and Outposts are drawn by a
new `Module:RoyalGuardian`**, from `subjects/royal_guardian.py`:
`{{#invoke:RoyalGuardian|statues}}`, `|orblets}}`, `|outposts}}` on Royal
Guardian and `|flairs}}` on Statues.
- **Rejected:** extending `Module:RoyalArmory`; the Orblet Shop and the
  outposts are not the Armory.

**4. The Birthday Card has its own code fact and `BirthdayCardRepo`**, read
as the Guild Giftbox is, drawn by a new `Module:BirthdayCard`. The table
replaces the article's "This item has no use yet…" line, which is wrong.
- **Rejected:** widening `item_uses` to a branch several items share: the
  Resource Coupons share the card's branch and would become item sources on
  other pages.

**5. Glorification costs 32 Orblets on every purchase.** The purchase
(12,753,553) sets the level to 1 and then takes `OrbletMarketCost`, which at
level 1 is ⌊1 + 25 · 1.25⌋ = 32. The shop's 25 before the first purchase is
the affordability check only. The card says 32; the mismatch goes to the
developer list.
- **Rejected:** "25 first, then 32", as the shop and the issue state it.

**6. Darts gets its own generated Wind table, and the hand-written tables
are replaced where they are wrong.** The wind table: rows at 6 … 60 scoring
hits by 6, then 90, 120, 180, 240, 300; columns scoring hits, wind (mph as the
game prints it), direction. The hand-written ring table and the "Effect /
Throw Number" table both say the Tan ring stops counting after the 25th hit;
the code switches at the 26th (`26==GenINFO[160]`), so both are replaced by
generated tables.

**7. Statue Flairs is a table** (`form = 'table'`): Statue | Marble | Tier 1
(7x) | Tier 2 (15x) | Tier 3 (25x). The multipliers are the same for every
statue and sit in the heads.
- **Rejected:** a card per statue with three cost lines.

**8. A Royal Statue card gives the enchant chance at level 1 and the rule it
rises by**, `1 in 10·⌈(25 + 15n²)·(1 + (L − 1)/4)/10⌉`.
- **Rejected:** a nested table of levels 1–10.

**9. Killroy is a report only.** The live page (`Module:Killroy` rev 101356)
already states the shown and the applied value of Skull Shop rows 16 and 17.
This task writes `reports/killroy-multiplier.md` and makes no wiki change.

**10. Outposts are one sortable table with a World column**, 117 maps in
1.22: World | Map | Kills to clear, kills through `{{Numdisplay}}`. A map has
an outpost unless `HasOutpost` (11,088,808) excludes it: maps 8, 9, 39, 41,
43, 120, 216, 306, every 50th map, a `NonAFKscreens` map, or one whose
`MapDetails[t][2][0]` is 9999. Kills are `RG_KillReq`'s figure where it
names the map (30 of them), else the game's formula.
- **Rejected:** one table per world.

**11. The Command Rank card (Royal Armory shelf 29, `ArmoryUpg[73]`) holds a
table of ranks 1–8 and a rank 9 row saying the order repeats.** `PassiveUnitsz`
(11,100,841) adds unit type `⌈(R − i)/4⌉` for i = 0…3, kinds `0, 2, 3, 4`;
the game's card text (13,272,372) names the order "Worker, Trader, Guard,
then Surveyor". A Glorified outpost has one Worker more.
- **Rejected:** ranks 1–4 and a note.

**12. Placement.** Royal Guardian: "Royal Statues", "Orblet Shop",
"Outposts" after "The Royal Armory". Statues: "Statue Flairs" before
"Bonuses". Each module passes its own captions, so
`Module:GameTable/titles.json` is not touched.
