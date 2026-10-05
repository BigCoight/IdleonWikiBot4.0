# W36: Gaming's Fertilizer upgrades priced in bits, the bit display, the Seashell rank box

The maintainer's answers, 2026-10-05. Measured on build 1.22 (`N.js`
`49a106e5ea60`), its server reading of 2026-09-28, and the live wiki the same
day.

**1. The Fertilizer curves come from the game's rules, through a repository
W36 builds.** `GamingUpgradeRepo` holds each upgrade's name and text only. The
curves are branches of `GamingStatType`: `FertilizerUpgCosts` (by upgrade),
`SproutValueBase`, `SproutGrowthTime` and `SproutCapacity`. They join the
`gaming_rules` fact beside `ShellRankREQ`, and a repository runs them per
level with `Gaming[1..3]` bound to the level. Each gadget formula the subject
publishes is tested equal to the rule's output at every level it covers.
- **Rejected:** waiting for a repository task from the architect. The fact is
  the one the subject already reads.

**2. A bit amount is written as the game writes it.** `NotateNumber(x, "Bits")`
divides by 1e18 while the amount is above 1e18, at most five times, and the
colour is `CoinStrings[5 + times]`. It then floors on the ladder: under 1e4
whole, then K, M, B, T and Q at three figures. There is no QQ in any colour,
and gold past 1e18 is `X.XXeN`. Sprout Value Lv 25 costs 15,555: the game
shows `15.5K` white, where `{{Numdisplay}}` would show `15.6 K`. Bit amounts
therefore go through the bit display, not `{{Numdisplay}}`, with the full
figure on hover.
- **Rejected:** `{{Numdisplay}}` per colour, which rounds up and writes QQ.

**3. The bit colours are one list, `Module:BitDisplay/bits.json`**, read by
`Module:BitDisplay`, the calculator gadget and every bit price, the way the
coins are read from `Module:CoinDisplay/coins.json`. There are six colours,
each 1e18 of the one before. The game names none of them. Each is matched to
the wiki's existing file by its glyph's pixels in font 472, in this order:
₣ White, ¥ Green, £ Red, € Purple, ₹ Blue, 迷 Gold.
`Template:Bitsdisplay` (an editor's template, on Gaming and Divinity) becomes
one `#invoke` of the module in a one-off edit.
- **Rejected:** leaving the template with its own six `#ifexpr` branches.

**4. Sprout Speed shows the base cycle time**, 5,000 s ÷ (1 + 2% × level),
before the other bonuses. Its level box gives the time at any level.
- **Rejected:** the game's shown time divided by the base growth chance 0.13.
  A calculator taking the other bonuses (Palette, Acorn Shop, Divinity,
  imports, mutations) was declined; it would be a task of its own.

**5. The Seashell box writes a rank's requirement in full**, total and to rank
up, with thousands separators like the table's exact counts. Past 15 digits
the figure is the double's value.
- **Rejected:** the `{{Numdisplay}}` ladder.

**6. Sprout Capacity's level box stops at 21** and draws a To Max line:
capacity is `min(24, 3 + level + Lava Sprouts)`, so level 21 reaches 24
without gem purchases. Sprout Value and Sprout Speed have no max and no To
Max line.
- **Rejected:** no max on any of the three.

**7. Sprout Value's cost is published with the server's value.** It reads
`GamingFertCostExpA`, which was 132 in the reading, a base of 1.132 after the
game's clamp to 1.13–1.25. The table says the developer sets this value on the
server.
- **Rejected:** publishing it as a plain constant with nothing said.
