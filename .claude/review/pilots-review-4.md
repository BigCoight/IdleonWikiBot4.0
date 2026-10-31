# The three pilots, fourth review (W115b)

Branch `task-W115b` at `eb89ac5ba` (the second stop), tree clean. Compared with `main` and with the merge base `780d4fabe`.

## Verdict

| Pilot | Subject | On the lists | Verdict |
| --- | --- | --- | --- |
| Arcade | `subjects/world_2/arcade.py`, 50 lines | off banned, shortcut and shape lists; 4 Any rows, 1 pyright | accepted (unchanged since review 3 but the `Section`/`Join` folds) |
| Caverns | `subjects/world_5/caverns.py`, 91 lines | off banned, shortcut and shape lists (were 40, 12, 7); 1 Any row (`justice_rules`), 1 pyright | accepted: the monuments are in as a typed `Shown`, the listed leftovers cleared |
| Bonuses | `subjects/all_systems/bonuses.py`, 58 lines | subject off the shortcut list | nearly: one piece left (below) |

## Bonuses: fixed since the last review

- `Shown[BonusListingRow]`, `Shown[StatGroup]`, `Shown[StatListed]`: rows arrive typed, no `row_as`.
- No lookup in a row; `groups` are typed `GroupShown` rows; `vial_sprites()` gone (`VialPictures` view).
- Imports through `declare as d` and the views place index.

## Bonuses: left

1. `core/wiki/bonus_grants.py` stays, holding `group_label`, `bonus_words`, `grant_entries`, `drawn_entry`. `grant_entries` looks up `BonusListing` and returns `dict[str, dict[str, Json]]`; Upgrade Vault, Divinity, `max_levels` and a view read it. The worker kept it in core/wiki because it writes numbers, which a view may not import. **A ruling is needed:** where a shared piece that writes numbers lives (a subject-side shared module, or views allowed the number writer), and `grant_entries` returning typed rows.
2. `group_label` cuts the amount off the game's text with a regex (`LEADING_AMOUNT`).
3. The subject still imports `bonus_grants` and `bonus_display.HIDDEN` directly, not through an index.
4. The stat index (`StatBonusRepo`) still listed: planned after the sandbox pass.

## Lists against the merge base (a rise is a refusal at merge)

- `core/wiki/row.py` pyright: `reportUnknownArgumentType` 1 to 5, `reportUnknownVariableType` 3 to 6 (the typed `Shown`).
- Any: `subjects/world_3/atom_collider/atom_collider.py` misc 38 to 41, `subjects/world_6/compass/windwalker.py` misc 125 to 126 (files not changed: a knock-on of the declaration changes).
- `ratchets.toml` `pending_constants` 57 to 59.
- Allowed: three shortcut kinds the branch added (`unit scaling` 100, `copied fields` 43, `fact lookup` 37); every other list falls per kind, and folded files carry no more than their folders did.

## Not checked here

The page proofs (Arcade, Caverns, Bonuses, Upgrade Vault, Divinity, Construction identical or ruled; 590 repositories' rows identical) are the worker's, from its scratch tools; they are rechecked in the sandbox pass.
