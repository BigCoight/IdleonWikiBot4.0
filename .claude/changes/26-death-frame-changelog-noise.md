---
task: 26
bump: minor
format: false
---
- The walking GIFs no longer stutter. The frame at `DeathFrame - 1` is the walk
  loop's repeated closing frame -- pixel-identical to the frame at `MovingFrame`
  on 170 of the 219 sheets -- and the game shows it in neither the walk nor the
  death. Walking now matches `IdleonSprite` on 98 of 102 animations, from +1 on
  98; the death is unchanged at 111 of 114 and the idle at 94 of 114.
- A death fades over six dissolve steps and then an empty frame, which is what
  the code's own comment had always claimed. Rat's death reads
  693, 564, 470, 349, 218, 125, 0.
- `changelog old new` writes its pages into `generated/exported/<new>/` instead
  of writing nothing. `--markdown DIR` sends them elsewhere, `--no-markdown`
  suppresses them, and a re-run replaces that capture's pages rather than
  merging into them.
- `update` refreshes the committed `generated/exported/latest/` from the capture
  it just wrote -- a real copy, `images/` excluded, replacing rather than
  merging. 720 files and 54 MB, 0.6s.
- "The build before this one" is now read from `overrides/versions.toml` rather
  than from capture order, which stopped meaning anything when 49 builds were
  recovered in one afternoon. A bare `changelog` reported `1.00a -> 1.00`; it
  reports `1.20a -> 1.20b`.
- Changelog pages backfilled for 1.19, 1.20 and 1.20b.
- The logic changelog reads one term to a line. **30 of 96 change lines carried
  more than one term on 1.19 -> 1.20; 6 of 129 do**, and the worst line went from
  22 terms to 3. Rules shown whole fell from 9 to 7.
- A rule the term matcher cuts through is now read off its own wrapped line
  diff, pairing each changed line with the near-identical line it rewrote.
  `KillPerKill` and `RooCatchFishQTY` stop claiming the change could not be
  isolated, and `DamageDealed.Max` reads
  `Added Companions 170 (Magician Grub), as a multiplier` where it printed two
  200-character lines.
- Compiler renames are masked in the whole-rule diff as well as the term one.
  11 of 34 changed lines on that pair were `o` becoming `_`.
- A balanced fragment that is half a branch -- `if X >= 1 then 1e21 else` -- is
  no longer reported as a term. 52 such fragments across the archive's 48
  adjacent pairs; the 13 that are a whole clause are parsed, and one names its
  condition and lists its reads a line each.
- The compiler's associativity brackets are dropped where a rule is shown whole,
  so a 21-bonus sum reads as 21 lines rather than 21 closing brackets stacked on
  the last one.

`format` measured, not judged: `export --version 1.20b` into a scratch tree with
this branch's code differs from the committed export in **0 files** across
`repo/`, `list/` and `ts/`, and `_rules.json` is untouched. Every change here is
to how a comparison is displayed, or to `sprites/`, neither of which is exported
data.
