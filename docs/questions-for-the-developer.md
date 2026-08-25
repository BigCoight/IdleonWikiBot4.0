# Questions for the developer

Things this project cannot work out from the game's own data, gathered so they can
be asked in one go rather than one at a time. The developer holds the master
documentation; everything here is something the bundle either does not say or says
ambiguously.

**The bar for an entry.** Same as `overrides/` — a question carries its evidence.
Ask the developer to *confirm or correct* something, with the working already
shown, rather than to explain from scratch. A question with no measurement behind
it is not ready to be asked.

**How to use this file.** Anything a worker cannot settle from the bundle goes
here with what is already known and what specifically is being asked (decision
67). When an answer comes back, move it into `overrides/` or
`context/decisions_log.md` and strike the entry, leaving a line saying where the
answer went.

Nothing here is blocking. It is all work that is possible but not currently
evidenced.

---

## 1. Which containers are save state, and which are caches?

**Highest value. Everything else in this file is smaller than this one.**

`getGameAttribute` reaches 121 distinct containers across the deciphered rules.
This project prefixes them all `save.` except `CustomLists` and `CustomMaps`,
meaning "this is the player's saved state" — and AJ has confirmed that is wrong
for at least one of them:

> DNSM doesn't exist on the save .. that's usually where the developer caches
> calculated values so he doesn't recalculate them on every game loop.

`DNSM` is **2,409 sites across 302 of 997 rules**, so mislabelling it misleads a
reader more often than any other single thing in the output.

**What we ask:** for each container below, is it persisted in the save file, or is
it runtime/derived state? The top 20 by usage:

| Container | Sites | | Container | Sites |
| --- | ---: | --- | --- | ---: |
| `DNSM` | 2,409 | | `OtherPlayers` | 99 |
| `PixelHelperActor` | 325 | | `Research` | 86 |
| `OptionsListAccount` | 298 | | `Spelunk` | 82 |
| `Holes` | 239 | | `Lv0` | 80 |
| `DummyNumbersStatManager` | 140 | | `Sailing` | 51 |
| `PlayerDATABASE` | 108 | | `GemItemsPurchased` | 48 |
| `GetPlayersUsernames` | 107 | | `CurrentMap` | 45 |
| `UserInfo` | 106 | | `MonsterDefinitionsGET` | 44 |
| `DummyList` | 105 | | `AFKtarget` | 38 |
| `Ninja` | 102 | | `GamingSprout` | 33 |

**A specific sub-question:** the bundle uses **`DNSM`** and
**`DummyNumbersStatManager`** as two separate `getGameAttribute` keys — 6,329 and
994 call sites. Are they the same object under two names, or genuinely different
stores? We render them as two containers because that is what the bundle says.

**What we already worked out**, offered so the answer can be short: `DNSM`
expands to `DummyNumbersStatManager`; **1,040 of its 262 distinct keys end in `DN`
or `zDN`**, which reads as a "do not save" convention; and **55 of the 65
`hasOwnProperty` guards in the corpus target `save.DNSM`**, which is the
lazy-initialise-the-cache idiom. So the working assumption is that anything
`DN`-suffixed is derived. Confirming that would settle most of the 2,409 sites at
once.

## 2. What do the numbered save slots mean?

**Measured:** 1,885 reads of a numbered slot across 55 attributes, needing **372
distinct names**.

This is recorded as a dead end internally (`docs/architecture.md`) and the reason
is worth stating, because it explains why we are asking rather than guessing.
Three of the 55 attributes share a name with a shipped data section, and the slots
the logic uses land *inside* that section's row count 13 times out of 14:

| Attribute | Shipped rows | Slots used | Land inside |
| --- | ---: | --- | ---: |
| `Research` | 40 | 0..12 | 10 of 10 |
| `TowerInfo` | 27 | 2..62 | 2 of 3 |
| `DungItems` | 48 | 46 | 1 of 1 |

So the obvious method — match the attribute to the same-named table and take its
row names — produces confident wrong labels on data that looks perfectly well
behaved, and only trips a bounds check once. That is exactly the failure this
project refuses to ship, so the slots stay unnamed.

**What we ask:** a slot→meaning table for as many of the 55 as exist. Even
partial is worth having; these names would flow straight into the published logic.

Note this list may shrink once question 1 is answered — some of the 55 are likely
caches rather than save state.

## 3. What do the unidentified ragged-section indices mean?

**24 outstanding**, listed with their evidence in `docs/unknown-indexes.md`.

A ragged section holds rows of differing width and the game indexes particular
ones. Where we can prove which index means what, `overrides/section_indexes.toml`
records it and the published logic reads `HolesInfo[42 = BellCosts]` instead of
`HolesInfo[42]`. These 24 are the ones with no proof available.

**This also blocks 28 repositories from being ported** — they are the largest
group in `docs/still-to-port.md`, and they are blocked on exactly this.

## 4. Three suspected off-by-ones

Deferred by AJ on 2026-08-25 — *"leave them for now, lets come back to it"* — so
these are not urgent, but they are the kind of thing the developer settles in one
line. The bindings currently stand on rule evidence alone:

- `Spelunky[34] = SmokeMeat_Multi`
- `Spelunky[37] = CharismaBonus`
- `HolesInfo[52] = MeasurementBonusTOTAL`

**What we ask:** are these the right indices, or are they each off by one?

## 5. Asset family names

**325 unidentified families**, ranked with evidence in `docs/asset-families.md`.

Of those, only **53 have any evidence beyond their size** — meaning the bundle
builds their filename by name somewhere. The proposal loop runs about three rounds
and then stops, because **272 families have nothing but a row count**, and this
project has twice been burned treating a matching size as evidence. 127 families
match some repository's row count exactly and most of those matches are
meaningless.

**What we ask:** a mapping from asset-file prefix to what the family is. This is
the single largest naming win left — 17,936 assets are catalogued and only 4,898
(27.3%) are named.

## 6. Small confirmations

- **Scene-name typos.** `scenes.mbs` gives 159 map names including `Junglej`,
  `GrasslandaTown` and `zDesertaTown`. We publish them verbatim because they are
  the game's own names. Confirm they are intentional and not to be tidied.
- **`scenes[15]`.** Banned and kicked players are sent to `fb.get().scenes[15]`,
  which reads as though it ought to be `PlayerSelect`. Every scene file's own
  string pool says it is `SewerB`, and they agreed 159 times out of 159, so we
  publish `SewerB`. Confirm.
- **Row naming.** Which shipped tables have canonical row names the wiki should
  use, where we currently key on a name taken from the row itself?

## 7. Housekeeping, not for the developer

Kept here so it is not lost, but it is ours to answer:

- **`2.32` reports 14,196 assets while `2.28`, `2.35` and `1.18` report none.**
  The asset manifest comes from the OpenFL manifest embedded in `N.js`, not from
  `default.pak`, so a codefile bundle *can* carry one — but then the other three
  should too. Worth checking before it is quoted as a fact.

---

## Answered

Nothing yet. When an entry is answered, strike it here with a line saying whether
the answer went to `overrides/` or `context/decisions_log.md`.
