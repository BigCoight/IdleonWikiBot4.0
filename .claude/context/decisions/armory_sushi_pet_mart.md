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

**259. The 14 upgrades on no shelf are published without a shelf and drawn in a
collapsed table beneath the 69.** The maintainer's choice over leaving them
undrawn. The `8800` on shelves 70–83 is a sentinel and is not published.

**260. Costs are the table's raw columns.** The maintainer's choice over a
computed first-level price. Published: base cost (column 1) and cost scaling
(column 2) for the Armory. The game's price also carries a slot term,
`25 × 1.24^k × (3+5k)`, discounts read from a save, and fixed opening prices on
two upgrades; none of that is published.

**261. Resource names are the wiki's; the icons are the game's.** The game names
no royal resource: the resource panel draws `RGres{N}.png` and an amount, ten
to a world page, and no string in the bundle names one. The bot publishes the
index. `Module:RoyalArmory` holds an editor-kept index → name map, and the table
draws `File:RGres{N}.png`, which is uploaded from the 1.22 capture (80 files)
under its own go.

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
  (String, any value is yes) and a price (Integer). The Pets table shows the
  price or a dash.
