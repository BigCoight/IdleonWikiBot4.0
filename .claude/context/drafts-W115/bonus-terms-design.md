# What the stat formulas read: design for sign-off

## Today

`overrides/names/bonus_terms.toml`, now `BonusTermRepo`'s rows: 143 sources (121 calls over 72 code names, 10 DNSM tables, 12 save reads), 6 equipment totals, 34 working terms, 1 cavern name. Each source has two parts:

- **Term side**: the call, its key argument and offsets, and the evidence in the code.
- **Row side**: match, text, where and via, written as field paths into exported JSON.

Of the 143 sources, 75 have evidence that names the list the called code indexes. 70 match their row by position or by key.

## Proposal

1. **The chain is read from the game.** The game's code links a term, the dispatch branch it calls, the list that branch indexes by the key argument, and the repository that reads that list:
   - A new code fact reads each called block's branch (`Holes("CosmoBonusQTY", …)` → its body) and records the list it indexes by the argument, e.g. `CustomLists.h.HolesInfo[…][key]`.
   - Repositories already declare their sections, so the registry gives the repository for each list. Nothing is declared twice.
   - `BonusTermRepo` builds its source rows from that fact.
2. **The file keeps only what the code can't show.** That covers keys the code computes, save reads, the 6 totals and the 34 working terms. It stays a typed override file, checked against each build: the call must exist in that build's formulas, and the repository must build. A row the fact now reads is refused from the file, so the file only shrinks.
3. **The row side lives on the models.** A protocol `TermRow` gives `term_keys(slot)`, `term_text(slot)` and `counts`. The defaults read by position or by key, which covers the 70. Models matched by a field of their own (`index`, `id`, `bonusKey`, `line`, `rank`), or by a nested or compound read (`specific.*`, `bonuses[].x`, `passives[].x`, `bonus,curse`), implement the methods. The 18 `where` filters become `counts`. The 3 via lookups (an item's misc stat) become one typed join on `ItemRepo`'s model. A grant's name is the model's `Meta.title`.
4. **The resolver reads typed models**, the ones `exported_rows` already builds, and returns `BonusKey`.
5. **`[[cavern]]`**: one cavern name (The Cove) that the game's text shows only in a villager line. It moves to `overrides/names/` as its own small file, read by `core/bonuses/places.cavern_names`.

## Order

1. The fact over called blocks, and the chain to repositories through the registry. A survey reports how many of the 143 sources it reads.
2. `TermRow` and its defaults, then the special models.
3. The resolver on typed rows; `StatBonusRepo`'s list rows fall.

Proof at each step: `dump_repos.py`, every repository's rows identical; the ten pages identical.

## Questions

- Is the fact over called blocks a new shape (`/capture`), or an extension of the rules facts' reader?
- Should `[[working]]` stay data (an override) or become code beside `GUARD_CALLS`?

## Survey (1.24 scratch build; signed off the same day)

The `stat_formulas` fact's branches, with each list a branch indexes mapped to the repositories whose sections read that list:

| Sources | What the chain finds |
| --- | --- |
| 52 | the list leads to the toml's own repository: readable now |
| 7 | the list is read by several repositories, and the toml names a Combined over one of them (`CompassUpgrade` over `CompassUpgradeRepo`): readable once a Combined's primary counts |
| 25 | the called block is not in the fact (it keeps only the blocks where sources meet): extend the fact to every block a term calls |
| 28 | the branch indexes a save or calls another block: follow the call one level, or keep the source in the file |
| 9 | the branch is chosen by an argument the survey did not pick out of the evidence |
| 22 | DNSM tables and save reads: no called code, so they stay in the file, checked against each build |

So 59 sources can be read from the game now; the file's residue is about 84 before the fact is extended.
