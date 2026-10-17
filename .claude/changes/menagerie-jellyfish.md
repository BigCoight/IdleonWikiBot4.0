---
task: menagerie-jellyfish
bump: minor
format: true
renderer: false
---
- New: the Luminous Menagerie's six side jellyfish. `MenagerieJellyRepo` holds each one's colour and its screen's words (from the screens' banners), the unlock that lets it out (the game's `SideJellyUnlocked`, run with each unlock owned) and that unlock's Lumi Rank, and Blue's, Red's and Yellow's calculators as formulas of the game's rules. `MenagerieJellyPanelRepo` holds what they sell or upgrade: Pink's Shell and +1% Lumi for coins, Silver's two Obol upgrades for Obol Fragments, Yellow's four builds.
- New code fact `menagerie_ladles` (a shape): each Cooking Ladle the Blue Jellyfish holds gives 3,600 seconds of Cooking every day. `menagerie_rules` also reads the jellies' rules (`PinkJellyCosts`, `SilverJellyCosts`, `RedJellyReadingMulti`, `ObolMISCmulti`, `ObolAutoTrashRate`, `ConstBuildREQ`, `SideJellyUnlocked`).
- The Luminous Menagerie page has a Jellyfish section: each jellyfish under its heading with its picture, opening unlock, words, cards and calculator. Measured on 1.23: Pink's first Shell 1e35 coins, Silver's first levels 200 and 25 Obol Fragments, Red x5 at 10 days, Yellow's builds +25%, +15%, +10% and +3% a level, the next build 100 K then 785 K.
- Format: two new repositories and one new fact; the Menagerie data page gains two tables. Tests ran in a worktree holding only 1.23's sections: tests naming 1.22 skipped there.
