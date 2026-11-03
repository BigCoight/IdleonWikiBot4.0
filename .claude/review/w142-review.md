# W142 review: enemies and items subjects (for W115b)

Branch `task-W142` at `c956421c2`, compared with `task-W115b` (the branch it was cut from). The maintainer ruled that the whole rollout merges to main at once, through W115b, so this review goes to W115b and not to a merge.

## Verdict

**Accepted into W115b once items 1–4 below are done.** The subjects are now declarations, and every list fell.

| Measure | W115b → W142 |
| --- | --- |
| `subjects/` (13 files) | +429 / −1,657 lines |
| `idleonwikibot/` overall | +2,865 / −1,842 lines (+1,023 net) |
| Lists | none rose: `subject_shortcuts` 3,886 → 3,587, `any:subjects` 924 → 861, long functions 81 → 77, `overrides/loader.py` banned 19 → 2, `enemy_places.py` gone |
| Output on 1.25 | SetBonuses, ItemUses and MasterclassDrops are byte-identical. Item, ItemSource, ItemExtras, Enemy, Bosses, SkeletonKey and Vendors parse to the same data, with keys moved within rows; the key-order ruling covers this |

## To do before W115b's merge

1. **Size.** The subjects shed 1,228 lines, but the package grew by 1,023. The new entry repositories (`enemy_entry_repo` 299, `class_drop_repo` 166, `boss_entry_repo` 166, `item_block_repos` 115, and others) and `views/enemies/enemy_articles.py` (256) hold that growth. The show should say which of the added lines replace code elsewhere and which are new reach, as review 5 asked of the Bonuses pilot.
2. **`boss_entry_repo.CYCLES = 2` is a bound of the bot's own, inside a repository.** The repositories rule says no bound of the bot's belongs in a repository: a page's range is the subject's `Sampled`. Move the showdown count to the Bosses subject, or read it from the game.
3. **`FOLDER_OF` is now `FILES_IN`, but the docs still say `FOLDER_OF`.** `CLAUDE.md` (the seams table) and `.claude/rules/repositories.md` both name `FOLDER_OF`; update them in the same change. Main has also added override files since this branch was cut (`overrides/tables/pet_mart_gem_multipliers`, more `names/text_effect` entries), so merging main means moving them into the new shape.
4. **Typed game paths need their checks.** `COIN_SPIN` (`Scenery/Sprites/ItemDrop/Coins.gif`), `TALENT_BOOK` (`assets/data/TalentBook1.png`), `PICTURED_BY = "SpecificItemRepo"`, `DRAWN = ".png"` and `SkeletonKeyPrizeRepo.KEY = "Quest120"` are typed values. Each needs a check that refuses when a build no longer has the asset or row it names.

## Noted, no change asked

- `views/enemies/enemy_articles.py` joins game rows with the wiki's enemy-page overrides as a `View`, which is never exported or diffed. That is the place for such a join.
- Main has moved on since this branch was cut: W2, W3, part of D1, and a new guard `tests/test_wiki_tables_use_gametable.py` that fails any new table a wiki module or template builds by hand. W115b merges main into its branch before the merge to main.
