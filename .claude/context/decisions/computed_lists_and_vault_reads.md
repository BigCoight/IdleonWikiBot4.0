# Reads past a computed list, and the vault upgrades' reads

Rulings of 2026-11-03, the maintainer's answers to the question round.

- **A read past a computed list's end is no source.** The term reader keeps every
  literal index of a table read (`CalcTalentMAP[42][9]` is `(42, 9)`); the
  `CalcTalentMAP` source reads the second as the slot. The `talent_computed_lists`
  fact reads each talent stored as a list a loop fills, with the loop's length.
  The bonus flow keeps a read at a slot past that length as an unresolved term,
  reason `past the list's end`. Measured on 1.25: talent 42's list has 9 entries;
  Cooking EXP reads entry 9.
- **Its own multiplier summed with others is a general text-effect kind.** A row
  whose text shows `}x` and every read of which is one term of a `1 + (…)/100`
  sum with other rows is reported for every repository; only the Upgrade Vault
  draws its note now, the other rows wait on the update checklist for a
  judgement. Measured on 1.25: 32 rows in 19 repositories.
- **Reads outside the flow come from a vault reads fact.** `upgrade_vault_reads`
  holds every literal `VaultUpgBonus(n)` read in the bundle with the expression
  around it; reads by a computed index must all sit in one place (the vault's
  screen) or the fact refuses. An upgrade no read names has no effect; the
  stacking of each expression gives the sum it joins.
- **A grant's scale.** The flow records the literal a term is multiplied by
  (`scale`); a vault read at a part of its value is noted with the part. No
  note says what a bonus is not tied to: no fact checks it.
- **A read routed through another list.** A Royal Armory upgrade no written read
  names (`royal_armory_reads`: `ArmoryUpgBonus(n)` and `RoyalG[2][n]`), whose
  index the code reads in the Spelunking shop's list (`spelunking_shop_reads`)
  past that list's end, in a place that also reads the Armory, never applies;
  its row carries a generated note naming the shop read and the shop's length.
  An absence alone is no note: the Militias and the unlock rows are read by a
  computed index. Measured on 1.25: upgrade 77 (shelf 60), shop of 68.
