---
task: named-bonus-terms
bump: minor
format: true
renderer: false
---
- New: bonus terms the game names nowhere get the wiki's name. `overrides/names/named_bonuses.toml` holds each one's name, category, page, family and text with the code that reads it; `NamedBonusRepo` serves them, and a `bonus_terms.toml` source pinned to the term's own key (`Have_ban_k`, `PetArenaCrucBonus:4`) points the term at its entry. A bonus system may fill its category, page and family from the row (`{field}`).
- The Lumi Gains list now holds every term of the game's Lumi formula, 20 on 1.23: the three Gem Shop packs named from their banner pictures (Alpha Omega Pack 2x, Imperial Power Pack 3x, Pack of Magnificence 3x), Pink Jelly (+1% each), the Menagerie's fourth build (+3% a level) and the Breeding Crucible's bonuses 5 and 15 (+10%, +25%). A test runs the game's `LumiGainRate` rule and checks every amount a named entry states.
- The Luminous Menagerie's rules fact also reads `PinkJellyBonus` and `ConstBuildBONUSES`.
- Format: `NamedBonusRepo` is a new repository; `StatBonusRepo`'s Lumi Gains row gains seven grants. Tests ran in a worktree holding only 1.23's sections: tests naming 1.22 skipped there.
