"""Term sources for Equinox upgrades, buildings, breeding upgrades, captains and Lamp wish 99."""
import pathlib


def edit(path: str, old: str, new: str) -> None:
    p = pathlib.Path(path)
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60])
    p.write_text(t.replace(old, new), encoding="utf-8")


TERMS = "idleonwikibot/overrides/names/bonus_terms.toml"
SYSTEMS = "idleonwikibot/overrides/wiki/bonus_systems.toml"

edit(TERMS, '''dispatch = "LampBonuses"
key = 1
key_times = 2
key_offset = -4''', '''dispatch = "LampBonuses"
key = 1
key_max = 99
key_times = 2
key_offset = -4''')

edit(TERMS, '''# --- Save reads that are a shop's purchases ---------------------------------
''', '''# --- Save reads that are a shop's purchases ---------------------------------

[[source]]
call = "Holes"
dispatch = "LampBonuses"
key = 1
key_min = 99
key_max = 100
key_times = 0
key_offset = -7
repository = "LampWishRepo"
match = "#position"
text = "desc"
evidence = "Holes(\\"LampBonuses\\", 99) is 25 * Holes[21][7] (times the Zenith Market's bonus): the level of wish 7, Infinite Resources, read by the Well's Bucket Fill Rate."

[[source]]
save = "Dream"
key = 0
key_min = 2
key_max = 16
key_offset = 2
repository = "EquinoxUpgradeRepo"
match = "#position"
text = "upgrade"
evidence = "Dream[2 + t] is Equinox upgrade t's level: a full bar raises Dream[2 + RoyalG[3][6]] by one while below Dreamstuff(\\"UpgMaxLV\\", t). Laboratory Connection Range adds Dream[8], upgrade 6, Laboratory Fuse."

[[source]]
save = "TowerInfo"
key = 0
key_max = 27
repository = "ConstructionBuildingRepo"
match = "#position"
text = "bonus"
evidence = "TowerInfo[b] is building b's level for the 27 buildings: Library Checkout Speed adds 5 * TowerInfo[1], the Talent Book Library's +{% Checkout Refresh Speed, its bonusIncrement 5."

[[source]]
save = "Breeding"
dispatch = "2"
key = 1
repository = "BreedingUpgradeRepo"
match = "#position"
text = "description"
evidence = "Breeding[2][u] is breeding upgrade u's level: Breeding EXP adds 2 * Breeding[2][0], upgrade 0, No Upgrade Selected, whose text says it boosts breeding exp."

[[source]]
call = "CaptBonusCalc"
key = 0
repository = "SailingCaptainBonusRepo"
match = "#position"
text = "bonus"
evidence = "CaptBonusCalc(e, t) totals the bonus of captain t whose first or second bonus type (Captains[t][1] or [2]) is e: Artifact Chance reads type 3, CaptainBonuses row 3, +{% Artifact Find Chance."
''')

edit(SYSTEMS, '''[[system]]
repository = "ClamworksPromotionRepo"''', '''[[system]]
repository = "EquinoxUpgradeRepo"
system = "Equinox"
page = "Equinox"
name = "{name}"
curve = "bonusPerLevel"
cut_from = "Total Bonus"
family = "World 3"

[[system]]
repository = "ConstructionBuildingRepo"
system = "Construction"
page = "Construction"
name = "{name}"
curve = "bonusIncrement[]"
family = "World 3"

[[system]]
repository = "SailingCaptainBonusRepo"
system = "Captains"
page = "Sailing"
name = "Captain Bonus"
family = "World 5"

[[system]]
repository = "ClamworksPromotionRepo"''')
