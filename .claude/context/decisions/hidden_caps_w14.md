# Hidden caps under doublers, and Datadigging's Organic Label (W14)

Asked 2026-11-13, answered by the maintainer.

1. **Datadigging with an Organic Label.** The code doubles every Exotic Market bonus on a labelled upgrade (`ExoticFarmBon[i] = 2 * ...`), so Datadigging's `ceil(5 L / (1000 + L))` becomes `ceil(10 L / (1000 + L))`. The Land Rank Fifth Column table's Adds reads "+5 (+10 with Organic Labels)" and the Max level row counts +10, the most reachable.
2. **Which caps get a note.** Every cap, solved back to the upgrade's own amount. A cap the upgrade meets alone is noted where its amount reaches it (with the doubler named where only the doubler reaches it); a cap shared with other bonuses is noted with the other bonuses named (the upgrade systems' rows and the bonus flow), the rest counted.
3. **How caps are read.** One rules fact (`upgrade_caps`) collects every `min(cap, expression)` and `max(cap, expression)` around a call of the five upgrade branches (`ExoticBonusQTY`, `PaletteBonus`, and the three `UpgradeQTY`), plus the Exotic Market's own cap in `ExoticBonusQTY`; the doublers' multipliers are read beside them. A new cap in a patch appears by itself.
4. **Black Stars.** A colour holds two (`1 == stars && CanWeDoubleBlackstar && (stars = 2)`), multiplying by `1 + s + floor(s/2)`: x4 at most. The note counts the most.

Measured on 1.25: 34 capped expressions; 25 solve, 9 refuse (a stored rule the environment cannot run, a local of the code around it) and are reported as problems. Noted: Exotic Better Day II and Better Night II (90, Organic Labels only), Freexotic (50, Organic Labels only); Palette Zesty Green (75, shared), Lemon Yellow (82, shared), Balmy Red (300), plus the Palette/Exotic chance pair (100, shared); Minehead Numbahs (8; 9), Bettah Numbahs (120; 1800), Moar Moar Multi's (140; 1200), Crown Craze (50), Always Adding (120; 1200); Sushi's four Firelighters (1); Jelly's eight Cultivation upgrades (8 together).

## Second round (2026-11-13, the maintainer)

5. **Plain words.** Notes are written for the general reader: "Stops at 300.", "Stops at 90, which it reaches only with Organic Labels.", "Shares a limit of 100 with Bud Courier.", and, where an upgrade reaches its cap alone and has a doubler, "Stops at 1, so Sushi Doublers add nothing to it." A name the game writes in capitals is shown as the table shows it.
6. **Minehead's capped places, with their formulas, in W14.** An upgrade whose amount the game reads in several capped places (Bettah Numbahs: the starting tile number, `min(12, amount/150)`; the step-up chance, `min(.06, amount/2000)` and `min(.5, amount/(amount+1500)*.5)`) gets one line per place: the wiki's words for the place (`overrides/wiki/upgrade_cap_parts.toml`, checked against each build), its value in per-level form, and where it stops ("up to +6% at level 12", or "never reaching its 50% limit"). The shape is fitted by running the expression and checked at a third amount: a straight line or a growth toward a top; anything else refuses.
7. **A step is no cap.** `min(1, floor(amount/9))` (Numbahs) is a one-off +1 the amount unlocks: a cap reached by a jump is dropped.
8. **Build.** Sushi Station, Minehead and Jelly Operator go out on 1.25 with `--include` (their live pages are 1.24; the diff is only these keys).
