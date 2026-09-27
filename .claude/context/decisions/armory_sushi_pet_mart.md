# The Royal Armory, Sushi Station and Pet Mart tables

Read for task W1: the three tables moved onto the bot's arrangement. Numbers are
global across this directory. Measured on build 1.22.

---

## The Royal Armory

**258. An Armory row is a shelf, and two of `ArmoryUpg`'s columns belong to the
shelf rather than to the upgrade on it.**
- The upgrade on shelf *k* (from 0) is `ArmoryUpg[Research[43][k]]`: name,
  description, base cost, cost scaling, max level, bonus per level.
- Column 3 (the resource) and column 6 (the total upgrades the shelf needs) are
  read at `ArmoryUpg[k]`, in table order. The game's own text:
  `"Shelf_#"+(k+1)+"_of_the_Armory_requires_"+(ArmoryUpg[k][6]-total)+"_more_upgrades"`,
  and the resource icon is `"RGres"+ArmoryUpg[k][3]+".png"`.
- Column 6 rises through table order: 0, 1, 4, 10 … 2800, then `8800` on the
  last 13 rows. `ArmoryUpgUNLOCKED` counts the rows at or below the total and
  caps the count at `Research[43].length` (69), so a shelf past 69 never opens.
- Read per upgrade instead, shelf 1 would need 480 upgrades and cost resource
  14; the game shows 0 and resource 0.
- `Research[43]` holds 69 distinct rows; the live wiki's 44 shelves follow it
  exactly.

**259. The 14 upgrades on no shelf are published without a shelf and not
drawn.** *(Revised: first drawn in a collapsed table beneath the 69.)* They stay
in `data.json` and the `RoyalArmory` table. The `8800` on shelves 70–83 is a
sentinel and is not published.

**260. Costs: the raw columns, and the game's first price and cost to max
beside them.** *(Revised: first chosen as raw columns only.)*
- Raw: base cost and cost scaling (Armory), cost exponent and cost multiplier
  (station, where `0` means 1).
- Computed from the game's price rules, before every discount that reads a
  save: Armory `25 × 1.24^k × (3+5k) × base × scaling^level`, with upgrades 46
  and 58 priced flat (2 and 3) for their first 3 and 1 levels; station
  `max(0.1, mult or 1) × (5+k+max(0,k−1)²) × (1.5+max(0,k−3)/16)^max(0,k−4) ×
  1.3^max(0,k−20) × exponent^level`.
- Published as exact strings (the largest passes 1e60) and drawn through
  `Module:NumberFormater`, exact figure on hover. No cost to max where there is
  no limit; no price at all for an upgrade on no shelf or with a max of 0.

**261. Resource names are the wiki's; the icons are the game's.** The game names
no royal resource: the resource panel draws `RGres{N}.png` and an amount, ten
to a world page, and no string in the bundle names one. The bot publishes the
index. `Module:RoyalArmory` holds an editor-kept index → name map, and the table
draws `File:RGres{N}.png`. A resource the map does not name is labelled by
world, ten to a world as the resource panel pages them: index *i* is World
⌊i/10⌋+1 Resource (i mod 10)+1, so 0 is World 1 Resource 1 and 13 is World 2
Resource 4. The maintainer uploads the icons (80 in the 1.22
capture).

## Sushi Station

**262. Sushi upgrades are listed in `Research[32]`'s order, with the Research
level the game's `UpgLvREQ(slot)` computes.**
- `Research[32]` is a permutation of all 46 rows and matches the live order.
- `UpgLvREQ(t) = floor(1 + min(2,t) + min(4,t) + 3t − max(0,t−4) − max(0,t−8) + ⌊t/6⌋ + ⌊t/17⌋)`
  reproduces the live column: 1, 6, 11, 15, 19, 21 for slots 0–5.
- Costs are raw, per 260: cost exponent (column 2) and cost multiplier
  (column 4, where `0` means 1). The live "Base Cost" column holds column 3,
  the bonus per level.

**263. Sushi 60–64 carry the knowledge the game computes for them.**
`Research[33]` holds 59 categories and `MaxTier` is 63, so the knowledge loop
reads `Research[33][59..63]` past the end. `asNumber` returns 0 for `null`, so
those five feed category 0 (More Bucks Generated, base 20) and the screen
labels them with it. The maintainer's choice over leaving them empty.

## Pet Mart

**264. The Pet Mart price is the wiki's, kept on `Data:Companion notes`.**
- The bundle holds no Pet Mart price. The day's stock comes from the server
  (`getShopData()`: companion, full price, sale price) and is paid for with
  `getMyStars()`.
- Pet Mart+ is priced by `CompanionDB[8]`, already published as `upgradeCost`.
- Two columns on `CompanionNotes`, in the style of `hasUpgrade`: `inPetMart`
  (String, any value is yes) and `petMartPrice` (Integer). The Pets table shows
  the price in Pet Crystals, the maintainer's name for the currency, or a dash.

## Display

**265. Max levels are the game's own numbers: 999999 on the Armory, 9999 at
the station.** *(Revised twice by the maintainer: first ∞, then the numbers.)*
Those rows carry no cost to max, drawn as a dash: the station's `CanWeBuyUpg`
lets any row above 998 through, so 9999 is no stop; the Armory's check is a
plain `level < 999999`, and the total to 999999 runs to about 176,000 digits.
