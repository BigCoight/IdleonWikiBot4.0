# Task 16: Take wiki data out of the repository layer

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M · **Touches:**
`models/item/specific/keychain_item.py`, `repos/item/specific_item_repo.py`,
`models/enemy/drop.py`, `repos/enemy/monster_drop_repo.py`, `tests/`

## What and why

The maintainer, 2026-10-03: **"Wiki data should never be in the repo layer."**
`repos/` and `models/` hold what the game says. Links, templates, page names and
the wiki's number formatting belong to `core/wiki/subjects/`.

Measured on 1.22, there are two leaks:

1. **Keychains.** `models/item/specific/keychain_item.py:13` sets every
   keychain's `misc_2` to `MISC_2_TABLE = "[[Keychains#Misc 2 Rolling|Misc 2 Table]]"`.
   This link, inherited from the 3.0 fork's override, is the **only wikitext in
   the 1.22 repository export**: 30 keychains in `repo/Item/ItemRepo.json` and in
   `SpecificItemRepo.json`. It also hides real game data. The bundle's `UQ`
   fields per keychain:

   | Keychains | `UQ1` / `UQ2` in the bundle | Published today |
   |---|---|---|
   | 0–24 | `"0"` / `"0"` | `misc1` the rolled first bonus (`DungeonKeychainBonusRepo`), `misc2` the link |
   | 25–28 Eye Owe Ess, Key to Desert/Mountains/Purgatory | `"0"` / `"0"` | `misc1` **empty**: no `DungeonKeychainBonusRepo` entry; `misc2` the link |
   | 29 Spiritlord Horn Chain | **`%_MONEY` 30 / `%_DAMAGE_MULTI` 5** | `misc1` **empty**, `misc2` the link: both wrong |

2. **The drop formatter.** `models/enemy/drop.py:7` and
   `repos/enemy/monster_drop_repo.py:5` import `core.wiki.values.number`, the
   wiki's number formatter, to render drop strings inside the repository layer.

The wiki overrides (`overrides/wiki/*.toml`) are read only by `core/wiki/`. That
is correct, and they are not part of this task.

## What to build

1. **A keychain publishes its game bonuses.**
   - A keychain whose `UQ` fields carry a bonus is built like other equipment
     with `UQ` bonuses, so keychain 29 shows +30% Money and +5% Damage Multi.
   - A rolled keychain keeps its rolled first bonus in `misc1`. Its second bonus
     is recorded as rolled, as data and not as a link; the round settles the
     shape.
   - `MISC_2_TABLE` is deleted.
2. **Keychains 25–28: find where their rolls come from in the code.** Read their
   pickup or roll code; Task 11's `logic/handlers/` is a good place to start.
   If the rolls come from a table or a code literal, the repository reads it.
   If they cannot be settled, write the question into
   `reports/questions-for-the-developer.md`, naming the section.
3. **Repositories and models format no numbers for the wiki.** Remove the
   `core.wiki.values` import from both files. A repository holds the value; any
   rendered text it must carry is formatted by code outside `core/wiki/`, or
   the wiki subject renders it. Show the choice on one drop in the round.
4. **A test enforces the rule**, beside `test_wiki_subjects.py`:
   - no module under `repos/` or `models/` imports `idleonwikibot.core.wiki`;
   - no string in the 1.22 repository export contains `[[` or `{{`.
5. **Hand the wiki side what it lost.** The wiki agent's subjects will no longer
   receive the keychain link. In the state file, list each wiki JSON or
   template output that changes, so the wiki agent can add the link on its side.
   Do not edit `core/wiki/`.

## Already decided

- Repositories first; the wiki reads repositories. The repository layer holds no
  wiki data (memory, 2026-10-03).
- The bot publishes what the game says.

## Acceptance

- The 1.22 repository export contains no `[[` or `{{`, enforced by the test.
- Keychain 29 exports +30% Money and +5% Damage Multi from its `UQ` fields.
  Keychains 0–24 export their rolled bonus unchanged. Keychains 25–28 are
  settled, or appear on the developer list.
- No module under `repos/` or `models/` imports from `core/wiki/`.
- The export of 1.22 is compared before and after, with every changed key
  accounted for. `format: true` if keys changed.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
