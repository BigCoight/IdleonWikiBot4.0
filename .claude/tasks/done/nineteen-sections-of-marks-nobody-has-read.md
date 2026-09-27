# Nineteen sections of marks nobody has read

Task A104 built the vocabulary, the override file and the repository that checks
it, and filled in one section: `SpelunkUpg`, 6 readings said and 9 recorded as
unsayable. Every other section renders exactly as it did, which is the safety
property the default was built for -- and it means the work is one section of
twenty-odd done.

Measured on 1.21, over the sections the game ships in English:

| mark | uses | sections |
| --- | ---: | ---: |
| `{` | 4,393 | 81 |
| `}` | 794 | 52 |
| `$` | 215 | 31 |
| `~` | 26 | 13 |

**`}` is the one that pays and the one that bites.** It means at least six
different things and one of them is not a number: `TaskShopDesc` writes
*"Unlocks recipe to craft Amarok }"*, where the game substitutes a name.
`TalentDescriptions` alone holds 178 of them, `Research` 55, `HolesInfo` 50,
`StarQuests` 49 -- and `StarQuests` is a fifth reading again, the target of
`Progress:{/}`.

**Take one section at a time and read its own rule.** The order worth doing them
in is by what the wiki publishes: `TalentDescriptions` is the largest and the
most read, `Research` and `NinjaInfo` are a plain `1 + b/100` multiplier at every
use site checked so far, and `SummonUPG`'s `}` is a running total that no page
can carry and should be written down as unsayable rather than left looking
undone.

`ReadoutRepo.sections` has to name each section as it is added, and refuses an
override entry for a section it does not declare.
