---
task: W55
bump: minor
format: true
renderer: false
---
- **Every bonus in a stat list says how it stacks.** The stacking reader looks through a map read's
  `.h` step, the last value of a comma sequence, `x|0` and a roll's bounds; follows a value stored to
  a map entry through a local holding the field, pushed onto a list (an entry by its push, or the
  whole list where the pushes branch), or summed with `+=`; stops a plain local at its next write on
  the read's path; and lets a computed-key read stand for every entry. A term used as the index that
  picks an entry is a gate, and a sum is a `1 + x` factor only where the 1 is added. Unread stacks
  on build 1.22: 631 in 124 stats before, 0 after. The value-flow helpers are their own module,
  `core/bonuses/flow.py`.
- **A bonus the rule only stores elsewhere leaves the stat**: 14 talents that raise a talent's max
  level (Str Summore, Agi Again, Wis Wumbo, …) no longer list under Talent Points.
- **New bonus sources in the lists**: keychains by their tier amounts (DungKEYCHAINS); every Salt
  Lick upgrade (`SaltLickRepo` is keyed by place: two upgrades share each salt, and every second one
  was lost); Killroy's Skull Shop bonuses on their purchase curve (`bonus.bonusCurve` on the offer);
  Rift Skill Mastery's account-wide lines (Skill EXP, All Skill Efficiency, Printer Output); Equinox
  upgrades, Construction buildings with their per-level amount, breeding upgrades, captain bonuses,
  Lamp wish 7 and every Gem Shop purchase the formulas read. The `star_sign_keys` fact reads a key
  written quoted (Breedabilli's `57a`, `57b`). A bonus system's field path takes `[n]`, and a term
  source's `where` takes `a|b`.
- **Twelve stats named** for the lists that held only hand rows: Winner Bonus Multi, Meal Bonus
  Multi, Egg Capacity, Fenceyard Slots, DNA Gain, Mining, Choppin, Fishing and Catching Prowess,
  Extra Crafted Stat Chance, Printer Output Multi, Remote Trap Collection.
- `Module:Bonuses/data.json`: 4,445 bonuses to 4,591 (172 added, 26 renamed or gone), 161 stats to
  173.
- Tests run in the worktree with its own copy of build 1.22's sections (facts re-extracted for
  `star_sign_keys`): the files importing the changed modules, 378 passed; 3 skipped need the real
  corpus. `test_cli`'s command list fails the same on `main`.
