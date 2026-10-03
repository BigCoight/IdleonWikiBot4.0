# Keychains and the repository layer

Task 16, 2026-10-03. Answered by the maintainer. Not numbered: another worker is live.

- **A rolled keychain publishes its first bonus in `misc1` and an empty `misc2`; `second_bonus_rolled` is true.** `keychainn` draws the second bonus from the same tier's rows as the first, and copies the first 22.5% of the time. Publishing the first bonus again in `misc2` would be wrong 77.5% of the time, and a stored probability has no table to come from. The wiki writes the link and the sentence.
- **A keychain with no `DungeonKeychainBonusRepo` entry publishes its `UQ` fields.** Keychain 29 exports `30% Money` and `5% Damage Multi`. Keychains 25 to 28 export empty bonuses; the roll source is on the developer list.
- **`Drop.render` stays and `models/numbers.positional` writes its numbers.** A model carrying text in a field formats numbers through a `models/` helper, not `core.wiki.values`. `core/wiki/values.number` is not edited and duplicates `positional`.
- **The wikitext test reads the 1.22 export and is marked `archive`.**
