# Hidden caps under doublers, and Datadigging's Organic Label (W14)

Asked 2026-11-13, answered by the maintainer.

1. **Datadigging with an Organic Label.** The code doubles every Exotic Market bonus on a labelled upgrade (`ExoticFarmBon[i] = 2 * ...`), so Datadigging's `ceil(5 L / (1000 + L))` becomes `ceil(10 L / (1000 + L))`. The Land Rank Fifth Column table's Adds reads "+5 (+10 with Organic Labels)" and the Max level row counts +10, the most reachable.
2. **Which caps get a note.** Every cap, solved back to the upgrade's own amount. A cap the upgrade meets alone is noted where its amount reaches it (with the doubler named where only the doubler reaches it); a cap shared with other bonuses is noted with the other bonuses named (the upgrade systems' rows and the bonus flow), the rest counted.
3. **How caps are read.** One rules fact (`upgrade_caps`) collects every `min(cap, expression)` and `max(cap, expression)` around a call of the five upgrade branches (`ExoticBonusQTY`, `PaletteBonus`, and the three `UpgradeQTY`), plus the Exotic Market's own cap in `ExoticBonusQTY`; the doublers' multipliers are read beside them. A new cap in a patch appears by itself.
4. **Black Stars.** A colour holds two (`1 == stars && CanWeDoubleBlackstar && (stars = 2)`), multiplying by `1 + s + floor(s/2)`: x4 at most. The note counts the most.

Measured on 1.25: 34 capped expressions; 25 solve, 9 refuse (a stored rule the environment cannot run, a local of the code around it) and are reported as problems. Noted: Exotic Better Day II and Better Night II (90, Organic Labels only), Freexotic (50, Organic Labels only); Palette Zesty Green (75, shared), Lemon Yellow (82, shared), Balmy Red (300), plus the Palette/Exotic chance pair (100, shared); Minehead Numbahs (8; 9), Bettah Numbahs (120; 1800), Moar Moar Multi's (140; 1200), Crown Craze (50), Always Adding (120; 1200); Sushi's four Firelighters (1); Jelly's eight Cultivation upgrades (8 together).
