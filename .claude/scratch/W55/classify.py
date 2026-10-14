"""Render survey.md: every hand row by the change that would draw it, and the `?` stacks by cause."""
import collections
import json
import pathlib
import re

d = json.load(open(".claude/scratch/W55/survey.json", encoding="utf-8"))
A, B, C, D, E, F = ("A term read, no source", "B save read skipped", "C already drawn elsewhere",
                    "D list has no stat", "E no stat formula reads it", "F not found")
M = {
    "% All Stats|BobGoldPickle Chain": (A, "keychain roll; % All Stat is read per stat (EtcBonuses('46') in STR/AGI/WIS/LUK), not in AllStatPCT"),
    "% All Stats|Keychains": (A, "as above"),
    "% All Stats|Strung Tooth of the Divine": (C, "EtcBonuses('46') in STR, AGI, WIS, LUK lists"),
    "% All Stats|Slush Skull": (C, "EtcBonuses('46') in STR, AGI, WIS, LUK lists"),
    "% All Stats|Dreadnaught Skull": (C, "EtcBonuses('46') in STR, AGI, WIS, LUK lists"),
    "% All Stats|Hyper Pyre Obol": (F, "obol: not in AllStatPCT; obols feed TotStatMAP"),
    "% All Stats|Magma Core Wavemaille": (C, "EtcBonuses('46') in STR, AGI, WIS, LUK lists"),
    "% All Stats|Magma Core Lavarunners": (C, "EtcBonuses('46') in STR, AGI, WIS, LUK lists"),
    "Alchemy EXP Gain|Sharing Some Smarts": (C, "TalentCalc(493) in ExpMulti (Class EXP list); no Alchemy EXP rule"),
    "Anvil Production|Infinity Hammer": (E, "anvil slots, not ProdSpdBonus"),
    "Anvil Production|Anvil Production Pipeline": (E, "automation"),
    "Anvil Production|Acme Anvil": (F, "talent; not in ProdSpdBonus"),
    "Artifact Chance|Ender Captain": (A, "CaptBonusCalc(3, ·) in Sailing.BoatArtiMulti, no source (SailingCaptainBonusRepo exists)"),
    "Artifact Chance|Skull Shop": (A, "RandomEvent('KillroyBonuses', 0, 0) = 1 + OLA[228]/(300+OLA[228]), no source (KillroySkullShopRepo exists)"),
    "Bonuses Multipliers|W6 Merit": (D, "Summoning.WinBonus reads save.Tasks[2,5,4] (named '5:4')"),
    "Bonuses Multipliers|Emperor Bonuses": (D, "Summoning.WinBonus reads Thingies('EmperorBon', 8, 0) (named '8')"),
    "Breedability & Fenceyard Slots|Breedability Pulse": (F, "breeding upgrade; BreedabilitySpdMulti's Breeding term"),
    "Breedability & Fenceyard Slots|Breedabilli": (A, "DNSM.StarSigns['57a'] 'no row' in BreedabilitySpdMulti"),
    "Breedability & Fenceyard Slots|Fenceyard Extension": (D, "Breeding.FenceYardSlots has no source term"),
    "Breedability & Fenceyard Slots|Fenceyard Space": (D, "Breeding.FenceYardSlots has no source term"),
    "Breeding XP|Breeding Upgrade": (B, "save.Breeding[2, 0] skipped in skillstats2.BreedingEXPmulti"),
    "Bubble Cauldrons|Cranium Cooking": (E, "active skill"),
    "Bubble Cauldrons|Ch-13 (Bob Build Guy)": (C, "StarSigns['TownSkillSpd'] in Town Skill Production"),
    "Bubble Cauldrons|Ivory Bubble Cauldrons": (A, "cauldronp2wbonuses('CauldronBonus', 0, n, '0') no source"),
    "Bucket Fill Rate|Infinite Resources": (A, "Holes('LampBonuses', 99, 0) 'no row'"),
    "Buildings|Redox Rates": (F, "talent; not in PlayerBuildSpd"),
    "Buildings|Tower Building Slots": (E, "slots"),
    "Catching EXP Gain|Yea I Already Know": (E, "level-up start EXP, not an EXP multiplier"),
    "Choppin AFK Gain and Capacity|Choppin' Bag Stamp": (E, "carry capacity, not AFKgainrates"),
    "Choppin Prowess, Multi-Log Chance|Log On Logs": (C, "GetBuffBonuses(460, 2) in AFKgains.CHOPPIN, ChoppinOreValue; not multi-log"),
    "Cogs|Zen Cogs": (E, "items"),
    "Cogs|Cog Inventory Space": (E, "slots"),
    "Cogs|Fluorescent Flaggies": (F, "flaggy rate, not CogBuildSpdBonus"),
    "Coins|Flurbo Shop Upgrade": (C, "FlurboShop term in MonsterCash, named 'Flurbo'"),
    "Construction EXP Gain|Hy-9 (Sawsaw Salala)": (C, "named 'Sawsaw Salala'"),
    "Construction EXP Gain|Geared for Success": (F, "no AchieveStatus term in PlayerConExp"),
    "Cooking Speed|Cook SPD multi": (C, "ArcadeBonus term in CookingSPEED, named 'Bonus N'"),
    "Crafting|Godly Creation": (C, "GetTalentNumber(1, 283) in SkillStats.SmithingSpecCraftPCT (unnamed)"),
    "Crafting|Blacksmith Box (Bonus 3)": (F, "box's 3rd bonus; not in CraftedStatRoll"),
    "Critter Percentage, Utility|Eagle Eye": (C, "GetTalentNumber(1, 310) in TrappingStuffs.CollectAllPCT (unnamed)"),
    "Critter Percentage, Utility|Trapper Drone": (E, "remote trap collection"),
    "Crop EVO|Evolution GMO": (F, "exotic market; FarmingStuffs terms"),
    "Crop EVO|Skull Shop": (A, "RandomEvent('KillroyBonuses', 1, 0) no source"),
    "Crop Value|Value GMO": (F, "exotic market; FarmingStuffs terms"),
    "DNA Gains|Genetic Splicing": (D, "no DNA rule named"),
    "DNA Gains|DNA Stamp": (D, "StampBonusOfTypeX('DNAsplice') in Labb.GeneSpiralQTY (unnamed)"),
    "Divinity EXP|Divinity Sparkie": (B, "save.GemItemsPurchased[130] skipped (gem source limited to 120-121)"),
    "Divinity Gain|Divinity Sparkie": (B, "save.GemItemsPurchased[130] skipped"),
    "Egg Cap & Incubator Time|Royal Egg Cap": (D, "Breeding.TotalEggCapacity (unnamed); the gem purchase is not among its terms"),
    "Egg Cap & Incubator Time|W4 Merit Shop Upgrade": (D, "Breeding.TotalEggCapacity reads save.Tasks[2,3,2]"),
    "Egg Cap & Incubator Time|Egg Capacity": (D, "Breeding.TotalEggCapacity reads Breeding('PetUpgBONUS','0',2,0)"),
    "Farming Speed|Speed GMO": (F, "exotic market; FarmingStuffs terms"),
    "Fishing EXP Gain|Whatamelon Chain": (A, "keychain roll"),
    "Fishing EXP Gain|Keychains": (A, "keychain roll"),
    "Fishing EXP Gain|Fishing EXP": (C, "ArcadeBonus term in FishingEXPmulti, named 'Bonus N'"),
    "Forge Cap and Speed|Forge Upgrades": (B, "save.FurnaceLevels[0..5] skipped in ForgeStats"),
    "Guaranteed Crystal Spawns|Skull Shop": (F, "no Killroy term in Thingies.GuaranteedCrystalMobs"),
    "Laboratory Connection Range|Dream_Upgrade_7": (B, "save.Dream[8] skipped in Labb.Dist"),
    "Laboratory Line Width|Wild Boar": (C, "MealBonus('PxLine') in Labb.Dist (Laboratory Connection Range)"),
    "Library|Talent Book Library": (B, "save.TowerInfo[1] skipped in BookReqTime"),
    "Library|Burning Bad Books": (F, "minimum book level; no rule"),
    "Library|Burning Bad Books (2)": (F, "minimum book level; no rule"),
    "Library|Superbit Upgrade": (C, "GamingStatType term in BookReqTime"),
    "Library|Skull Shop Purchase": (E, "instant checkouts"),
    "Liquid Cauldrons|Cranium Cooking": (E, "active skill"),
    "Liquid Cauldrons|Salt Lick": (A, "SaltLick(5) 'no row'"),
    "Liquid Cauldrons|Bleach Liquid Cauldrons": (A, "cauldronp2wbonuses('CauldronBonus', 1, n, ·) no source; save.GemItemsPurchased[106] skipped"),
    "Meal Bonuses|Summoning_Skill_Icon": (D, "CookingR.CookingMealBonusMultioo reads Summoning('WinBonus', 26, 0)"),
    "Mining AFK Gain and Capacity|Lil' Mining Baggy Stamp": (E, "carry capacity"),
    "Mining EXP Gain|Taco Chain": (A, "keychain roll"),
    "Mining EXP Gain|Keychains": (A, "keychain roll"),
    "Mining EXP Gain|Mining EXP": (C, "ArcadeBonus term in MiningEXPmulti, named 'Bonus N'"),
    "Mining Power & Efficiency|Big Pick": (E, "active skill"),
    "Multi-Fish Chance & Prowess|Sealed Fishheads (Bonus 2)": (C, "BoxRewards['FishProw'] in ArbitraryCode.FishProwess"),
    "New Pet Odds|Royal Egg Cap": (B, "save.GemItemsPurchased[119] skipped in TotalBreedChance"),
    "OverGrowth|Overgrowth": (E, "unlock"),
    "OverGrowth|OG Fertilizer": (F, "FarmingStuffs terms"),
    "Pet Damage|Curviture of the Paw": (C, "getbonus2(1, 373, -1) in Breeding.PetQTYonBreed; not PetBonusDMG"),
    "Printer and Samples|More Sample Spaces": (E, "slots"),
    "Printer and Samples|Harriep": (C, "Divinity('Bonus_MAJOR', ·, 3) in WorkbenchStuff.ExtraPrinting (unnamed)"),
    "Printer and Samples|Printer Go Brrr": (E, "active skill"),
    "Printer and Samples|Skill Mastery": (A, "RiftStuff('RiftSkillETC', 3) no source"),
    "Prowess|Prowesessary": (D, "AlchBubbles['ProwessMulti'] in ArbitraryCode.*Prowess (unnamed)"),
    "Prowess|Leek": (D, "MealBonus('Sprow') in ArbitraryCode.*Prowess (unnamed)"),
    "Refinery|Frostbite Merit": (E, "salt cost"),
    "Refinery|Skull Shop Purchase": (E, "instant cycle"),
    "Refinery|Consturction Mastery": (F, "not in CycleInitialTime"),
    "Sample Output|Skill Mastery": (A, "RiftStuff('RiftSkillETC', 3) no source"),
    "Sample Size Bonuses|More Sample Spaces": (E, "slots"),
    "Shiny Chance/Speed|Paint Bucket": (F, "breeding upgrade; ShinySpdMulti's Breeding terms"),
    "Shiny Chance/Speed|Giant's Eye": (F, "artifact; no Sailing term in ShinySpdMulti"),
    "Shiny Chance/Speed|Breedabilli": (A, "DNSM.StarSigns['57b'] 'no row'"),
    "Shiny Critters|Shiny Chance": (F, "no ArcadeBonus term in TotalRareChance"),
    "Shiny Critters|Shiny Snitch": (F, "no prayer term in TotalRareChance"),
    "Shiny Critters|Come 'ere Critters!": (B, "save.Tasks[1, 2, 5] skipped"),
    "Sigil Speed|Sigil Supercharge": (B, "save.GemItemsPurchased[110] skipped"),
    "Skilling EXP Gain|Crystal Countdown": (E, "EXP requirement"),
    "Skilling EXP Gain|Double EXP Scheme": (E, "claim chance"),
    "Skilling EXP Gain|Black Pearl": (E, "item use"),
    "Skilling EXP Gain|Salt Lick (Bonus 4)": (A, "SaltLick(3) 'no row'"),
    "Skilling EXP Gain|Salt Lick Bonus": (A, "SaltLick(3) 'no row' (the same row twice)"),
    "Skilling EXP Gain|Flurbo Shop Stats": (C, "FlurboShop term, named 'Flurbo'"),
    "Skilling Efficiency|Skill Mastery": (A, "RiftStuff('RiftSkillETC', 2) no source"),
    "Skilling Speed (Tool swing speed)|Diamond Honker Chain": (A, "keychain roll: EtcBonuses('61') 'no row' in Mining Speed"),
    "Skilling Speed (Tool swing speed)|Keychains": (A, "keychain roll"),
    "Smithing EXP|Yea I Already Know": (E, "level-up start EXP"),
    "Trapping EXP Gain|Yea I Already Know": (E, "level-up start EXP"),
    "Trapping Power & Efficiency|Trapping Obols": (F, "obols feed TotStatMAP (working)"),
    "Trapping Power & Efficiency|Arcade Bonus": (F, "no ArcadeBonus term in TrappingEfficiency"),
    "Utility|Miniature Soul Apparatus": (E, "automation"),
    "Utility|Prayer Slots": (E, "slots"),
    "Utility & Minigame|Fuscismatia": (F, "no EtcBonuses term in FishingMinigame"),
    "Worship Power & Efficiency|Worship Obols": (F, "obols feed TotStatMAP (working)"),
    "Worship Tower Defense|Dream_Upgrade_6": (E, "tower damage"),
    "Worship Tower Defense|Carbon": (E, "tower damage"),
    "Worship Tower Defense|Cannoli": (F, "no MealBonus term in WorshipStartPoints"),
    "Worship Tower Defense|Salt Lick (Bonus 7)": (F, "no SaltLick term in WorshipStartPoints"),
    "Worship Tower Defense|Fat Souls": (F, "no AchieveStatus term in WorshipStartPoints"),
}


def auto(x):
    k, lst = x["key"], x["list"]
    if lst.startswith(("General ", "Percentage ")) and ("Chain" in k or k == "Keychains"):
        return A, "keychain roll: EtcBonuses('51'/'52'/'53') 'no row'"
    if lst.startswith("Percentage ") and "Obol" in k:
        return F, "talent '% from Obols': obols feed TotStatMAP (working)"
    if lst.startswith("Percentage "):
        return F, "talent '% from Equipment': TalentCalc over TotStatMAP (working)"
    if lst == "Forging":
        return D, "no forge speed / extra bar stat named"
    if lst == "Skill AFK":
        if k in ("Time Candy Chain", "Keychains"):
            return D, "keychain roll; each skill's AFKgainrates"
        if k in ("Amarok Card", "Bunny Card", "Persephones Bouquet", "Blunder Hero", "Zerg Rushogen", "Sleepy Skiller"):
            return C, "drawn in every <Skill> AFK Gains list"
        return D, "no all-skill AFK stat; each skill's AFKgainrates"
    if lst == "Laboratory Line Width":
        return D, "Labb.BonusLineWidth (unnamed; one grant)"
    return None


rows = []
for x in d["hand"]:
    got = M.get(f"{x['list']}|{x['key']}") or auto(x) or (F, "")
    rows.append((got[0], x, got[1]))
cnt = collections.Counter(g for g, _, _ in rows)
pages = collections.Counter(x["page"] for x in d["hand"])
L = ["# Bonus list hand rows and unread stacks: survey", "",
     "Read-only, live 2026-10-14, data from 1.22. Scripts: `.claude/scratch/W55/`.", "",
     "## Counts", "",
     f"- Hand rows (a TableNote naming a bonus its list does not draw): **{len(rows)}**: "
     + ", ".join(f"{p} {n}" for p, n in pages.items()),
     f"- Lists carrying them: {len({x['list'] for x in d['hand']})}. Notes naming no list: {len(d['orphans'])}.",
     f"- `?` stack pairs in `Module:Bonuses/data.json`: **{sum(map(len, d['q'].values()))}** in {len(d['q'])} stats.", "",
     "| Group | Rows |", "|---|---|"] + [f"| {g} | {cnt[g]} |" for g in sorted(cnt)] + [""]
for g in sorted(cnt):
    L += [f"## {g}", "", "| List | Row | System | Code |", "|---|---|---|---|"]
    for gg, x, ev in sorted(rows, key=lambda r: (r[1]["list"], r[1]["key"])):
        if gg != g:
            continue
        sysn = re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]|\[\[([^\]]*)\]\]", lambda m: m.group(1) or m.group(2), x["system"])
        L.append(f"| {x['list']} | {x['key']} | {sysn} | {ev} |")
    L.append("")
pathlib.Path(".claude/scratch/W55/survey.md").write_text("\n".join(L), encoding="utf-8")
print(cnt)
