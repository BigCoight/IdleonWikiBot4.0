"""Every bonus-list hand row's outcome, traced against the code (survey.md, decisions file).

Writes hand_rows.json (every row) and hand_rows_kept.json (the rows that stay, with why),
which notes_hand_rows.py reads. Outcomes:

- drawn: the list draws the bonus from the game now, under the name given; the note goes.
- misfiled: the game adds it to another stat, not this list's; the note goes.
- stat: the list's call gets the stat that reads it; the note goes with that edit.
- keep: the note stays, for the reason given.
"""
import collections
import json
import pathlib

HERE = pathlib.Path(__file__).parent
hand = json.loads((HERE / "survey.json").read_text(encoding="utf-8"))["hand"]

MECHANIC = "a mechanic, not a bonus to the list's stat (moves to its own notes page)"
EQUIPMENT = ("read inside the equipment and obol total the formula takes whole "
             "(TotalStatsDN, TotStatMAP), which no repository splits by item or talent")
ALL_AFK = ("drawn in every skill's AFK Gains list; the all-skill part (AFKgainzzALL) is summed "
           "inside each skill's rule and is no stat of its own")
FORGE = ("forge speed and extra-bar chance are ForgeStats' other branches, which the repository "
         "reads as one stat, Forge Capacity")
NOT_FOUND = "not found in the code"

O: dict[str, tuple[str, str]] = {
    # % All Stats: read per stat by EtcBonuses('46'), not in ArbitraryCode.AllStatPCT
    "% All Stats|BobGoldPickle Chain": ("misfiled", "EtcBonuses('46') in STR, AGI, WIS, LUK: BobGoldPickle Chain"),
    "% All Stats|Keychains": ("misfiled", "a tier's rolled keychain bonus: BobGoldPickle Chain in STR, AGI, WIS, LUK"),
    "% All Stats|Strung Tooth of the Divine": ("misfiled", "EtcBonuses('46') in STR, AGI, WIS, LUK"),
    "% All Stats|Slush Skull": ("misfiled", "EtcBonuses('46') in STR, AGI, WIS, LUK"),
    "% All Stats|Dreadnaught Skull": ("misfiled", "EtcBonuses('46') in STR, AGI, WIS, LUK"),
    "% All Stats|Magma Core Wavemaille": ("misfiled", "EtcBonuses('46') in STR, AGI, WIS, LUK"),
    "% All Stats|Magma Core Lavarunners": ("misfiled", "EtcBonuses('46') in STR, AGI, WIS, LUK"),
    "% All Stats|Hyper Pyre Obol": ("keep", NOT_FOUND + ": no item of that name in ItemRepo"),
    "Alchemy EXP Gain|Sharing Some Smarts": ("keep", "TalentCalc(493) is in ExpMulti's branch for skill 5 "
                                             "(Alchemy); the repository reads ExpMulti's branches as one "
                                             "stat, Class EXP, and has no Alchemy EXP stat"),
    "Anvil Production|Infinity Hammer": ("keep", MECHANIC),
    "Anvil Production|Anvil Production Pipeline": ("keep", MECHANIC),
    "Anvil Production|Acme Anvil": ("keep", MECHANIC),
    "Artifact Chance|Ender Captain": ("keep", NOT_FOUND + ": no captain so named; the captain artifact "
                                      "bonus is drawn as Captain Bonus (Artifact Chance)"),
    "Artifact Chance|Skull Shop": ("drawn", "Skull Shop (Artifact Chance)"),
    "Bonuses Multipliers|W6 Merit": ("stat", "Winner Bonus Multi: Merit Shop (Winner Bonus Multi)"),
    "Bonuses Multipliers|Emperor Bonuses": ("stat", "Winner Bonus Multi: Emperor Bonus (Winner Bonus Multi)"),
    "Breedability & Fenceyard Slots|Breedability Pulse": ("drawn", "Breedability Mobs"),
    "Breedability & Fenceyard Slots|Breedabilli": ("drawn", "Breedabilli (Bonus 1)"),
    "Breedability & Fenceyard Slots|Fenceyard Extension": ("stat", "Fenceyard Slots: Fence Extension"),
    "Breedability & Fenceyard Slots|Fenceyard Space": ("stat", "Fenceyard Slots: Fenceyard Space"),
    "Breeding XP|Breeding Upgrade": ("drawn", "No Upgrade Selected"),
    "Bubble Cauldrons|Cranium Cooking": ("keep", MECHANIC),
    "Bubble Cauldrons|Ch-13 (Bob Build Guy)": ("misfiled", "StarSigns['TownSkillSpd'] in Town Skill Production"),
    "Bubble Cauldrons|Ivory Bubble Cauldrons": ("keep", MECHANIC),
    "Bucket Fill Rate|Infinite Resources": ("drawn", "Infinite Resources"),
    "Buildings|Redox Rates": ("keep", NOT_FOUND + ": no talent term in WorkbenchStuff.PlayerBuildSpd"),
    "Buildings|Tower Building Slots": ("keep", MECHANIC),
    "Catching EXP Gain|Yea I Already Know": ("keep", MECHANIC),
    "Choppin AFK Gain and Capacity|Choppin' Bag Stamp": ("keep", MECHANIC),
    "Choppin Prowess, Multi-Log Chance|Log On Logs": ("misfiled", "GetBuffBonuses(460, 2) in Choppin AFK and "
                                                       "ore value, not Multi-Log Chance"),
    "Cogs|Zen Cogs": ("keep", MECHANIC),
    "Cogs|Cog Inventory Space": ("stat", "Cog Inventory Slots: Cog Inventory Space"),
    "Cogs|Fluorescent Flaggies": ("keep", NOT_FOUND + ": no flag rate stat"),
    "Coins|Flurbo Shop Upgrade": ("drawn", "Monster Cash"),
    "Construction EXP Gain|Hy-9 (Sawsaw Salala)": ("drawn", "Sawsaw Salala"),
    "Construction EXP Gain|Geared for Success": ("keep", NOT_FOUND + ": no achievement term in "
                                                 "WorkbenchStuff.PlayerConExp"),
    "Cooking Speed|Cook SPD multi": ("drawn", "Arcade Bonus (Cooking Speed)"),
    "Crafting|Godly Creation": ("stat", "Extra Crafted Stat Chance: Godly Creation"),
    "Crafting|Blacksmith Box (Bonus 3)": ("keep", NOT_FOUND + ": no Post Office term in either crafting rule"),
    "Critter Percentage, Utility|Eagle Eye": ("stat", "Remote Trap Collection: Eagle Eye (Bonus 1)"),
    "Critter Percentage, Utility|Trapper Drone": ("drawn", "Trapper Drone"),
    "Crop EVO|Evolution GMO": ("keep", NOT_FOUND + ": no term in FarmingStuffs.NextCropChance names it"),
    "Crop EVO|Skull Shop": ("drawn", "Skull Shop (Crop Evolution)"),
    "Crop Value|Value GMO": ("keep", NOT_FOUND + ": no term in FarmingStuffs.CropsBonusValue names it"),
    "DNA Gains|Genetic Splicing": ("keep", NOT_FOUND + ": breeding upgrade 1 says it helps unlock the next mob"),
    "DNA Gains|DNA Stamp": ("stat", "DNA Gain: DNA Stamp"),
    "Divinity EXP|Divinity Sparkie": ("drawn", "Divinity Sparkie"),
    "Divinity Gain|Divinity Sparkie": ("drawn", "Divinity Sparkie"),
    "Egg Cap & Incubator Time|Royal Egg Cap": ("stat", "Egg Capacity: Royal Egg Cap"),
    "Egg Cap & Incubator Time|W4 Merit Shop Upgrade": ("stat", "Egg Capacity: Merit Shop (Egg Capacity)"),
    "Egg Cap & Incubator Time|Egg Capacity": ("stat", "Egg Capacity: Egg Capacity"),
    "Farming Speed|Speed GMO": ("keep", NOT_FOUND + ": no term in FarmingStuffs.GrowthRate names it"),
    "Fishing EXP Gain|Whatamelon Chain": ("drawn", "Whatamelon Chain"),
    "Fishing EXP Gain|Keychains": ("drawn", "a tier's rolled keychain bonus: Whatamelon Chain"),
    "Fishing EXP Gain|Fishing EXP": ("drawn", "Arcade Bonus (Fishing EXP)"),
    "Forge Cap and Speed|Forge Upgrades": ("keep", "FurnaceLevels[n] is read; ForgeUpgradeRepo holds no words "
                                           "for an upgrade"),
    "Gallery Bonus Multi|Paragorgia Coral": ("keep", NOT_FOUND + ": no coral term in Gallery.GalleryBonusMulti"),
    "General All Stat|Will Of The Eldest": ("misfiled", "TalentCalc(620) in STR, AGI, WIS, LUK; "
                                            "ArbitraryCode.AllStat does not read it"),
    "Guaranteed Crystal Spawns|Skull Shop": ("keep", MECHANIC),
    "Laboratory Connection Range|Dream_Upgrade_7": ("drawn", "Laboratory Fuse"),
    "Laboratory Line Width|Wild Boar": ("stat", "Laboratory Connection Range: Wild Boar"),
    "Laboratory Line Width|Lab - Conductive Motherboard": ("stat", "Laboratory Connection Range: Conductive "
                                                           "Motherboard"),
    "Laboratory Line Width|Console Jewel Sapphire Rhombol": ("stat", "Laboratory Connection Range: the "
                                                             "jewels"),
    "Laboratory Line Width|Laboratory": ("keep", "the character's Laboratory level (Lv0[12]) is read, a "
                                         "level and no bonus row"),
    "Library|Talent Book Library": ("drawn", "Talent Book Library"),
    "Library|Burning Bad Books": ("stat", "Minimum Book Level: Burning Bad Books"),
    "Library|Burning Bad Books (2)": ("stat", "Minimum Book Level: Burning Bad Books"),
    "Library|Superbit Upgrade": ("drawn", "Library Checkouts"),
    "Library|Skull Shop Purchase": ("keep", MECHANIC),
    "Liquid Cauldrons|Cranium Cooking": ("keep", MECHANIC),
    "Liquid Cauldrons|Salt Lick": ("drawn", "Spontaneity Salts (Liquid Capacity)"),
    "Liquid Cauldrons|Bleach Liquid Cauldrons": ("drawn", "Bleach Liquid Cauldrons"),
    "Meal Bonuses|Summoning_Skill_Icon": ("stat", "Meal Bonus Multi: Winner Bonus (Meal Bonus Multi)"),
    "Mining AFK Gain and Capacity|Lil' Mining Baggy Stamp": ("keep", MECHANIC),
    "Mining EXP Gain|Taco Chain": ("drawn", "Taco Chain"),
    "Mining EXP Gain|Keychains": ("drawn", "a tier's rolled keychain bonus: Taco Chain"),
    "Mining EXP Gain|Mining EXP": ("drawn", "Arcade Bonus (Mining EXP)"),
    "Mining Power & Efficiency|Big Pick": ("keep", MECHANIC),
    "Multi-Fish Chance & Prowess|Sealed Fishheads (Bonus 2)": ("misfiled", "BoxRewards['FishProw'] in Fishing "
                                                               "Prowess"),
    "New Pet Odds|Royal Egg Cap": ("drawn", "Royal Egg Cap"),
    "OverGrowth|Overgrowth": ("keep", MECHANIC),
    "OverGrowth|OG Fertilizer": ("keep", NOT_FOUND + ": no term in FarmingStuffs.NextOGchance names it"),
    "Pet Damage|Curviture of the Paw": ("misfiled", "getbonus2(1, 373, -1) in Breeding.PetQTYonBreed, not "
                                        "Pet Damage"),
    "Printer and Samples|More Sample Spaces": ("keep", MECHANIC),
    "Printer and Samples|Harriep": ("stat", "Printer Output Multi: Harriep (Printer Output Multi)"),
    "Printer and Samples|Printer Go Brrr": ("keep", MECHANIC),
    "Printer and Samples|Skill Mastery": ("drawn", "Skill Mastery: <skill> 750"),
    "Prowess|Prowesessary": ("stat", "the four Prowess stats: Prowesessary"),
    "Prowess|Leek": ("stat", "the four Prowess stats: Leek"),
    "Refinery|Frostbite Merit": ("keep", MECHANIC),
    "Refinery|Consturction Mastery": ("keep", NOT_FOUND + ": no Rift term in Refinery.CycleInitialTime"),
    "Refinery|Skull Shop Purchase": ("keep", MECHANIC),
    "Sample Output|Skill Mastery": ("drawn", "Skill Mastery: <skill> 750"),
    "Sample Size Bonuses|More Sample Spaces": ("keep", MECHANIC),
    "Shiny Chance/Speed|Paint Bucket": ("keep", NOT_FOUND + ": no term in Breeding.ShinySpdMulti names it"),
    "Shiny Chance/Speed|Giant's Eye": ("keep", NOT_FOUND + ": no Sailing term in Breeding.ShinySpdMulti"),
    "Shiny Chance/Speed|Breedabilli": ("drawn", "Breedabilli (Bonus 2)"),
    "Shiny Critters|Shiny Chance": ("keep", NOT_FOUND + ": no Arcade term in TrappingStuffs.TotalRareChance"),
    "Shiny Critters|Shiny Snitch": ("keep", NOT_FOUND + ": no prayer term in TrappingStuffs.TotalRareChance"),
    "Shiny Critters|Come 'ere Critters!": ("keep", "2 * Tasks[1][2][5] is read; a task's level bonus has no "
                                           "words in the game's task data"),
    "Sigil Speed|Sigil Supercharge": ("drawn", "Sigil Supercharge"),
    "Skilling EXP Gain|Crystal Countdown": ("keep", MECHANIC),
    "Skilling EXP Gain|Salt Lick (Bonus 4)": ("drawn", "Explosive Salts (Class EXP)"),
    "Skilling EXP Gain|Salt Lick Bonus": ("drawn", "Explosive Salts (Class EXP)"),
    "Skilling EXP Gain|Flurbo Shop Stats": ("drawn", "Class Exp (Passive Stats)"),
    "Skilling EXP Gain|Double EXP Scheme": ("keep", MECHANIC),
    "Skilling EXP Gain|Black Pearl": ("keep", MECHANIC),
    "Skilling Efficiency|Skill Mastery": ("drawn", "Skill Mastery: <skill> 500"),
    "Skilling Speed (Tool swing speed)|Diamond Honker Chain": ("stat", "Mining, Choppin, Fishing, Catching "
                                                               "Speed: Diamond Honker Chain"),
    "Skilling Speed (Tool swing speed)|Keychains": ("stat", "Mining, Choppin, Fishing, Catching Speed: "
                                                    "Diamond Honker Chain"),
    "Utility|Miniature Soul Apparatus": ("keep", MECHANIC),
    "Utility|Prayer Slots": ("keep", MECHANIC),
    "Utility & Minigame|Fuscismatia": ("keep", NOT_FOUND + ": no pendant term in SkillStats.FishingMinigame"),
    "Worship Tower Defense|Dream_Upgrade_6": ("keep", MECHANIC),
    "Worship Tower Defense|Carbon": ("keep", MECHANIC),
    "Worship Tower Defense|Cannoli": ("keep", "points earned during a run, which no stat formula reads"),
    "Worship Tower Defense|Salt Lick (Bonus 7)": ("keep", "points earned during a run, which no stat formula "
                                                  "reads"),
    "Worship Tower Defense|Fat Souls": ("keep", NOT_FOUND + ": no achievement term in Screen.WorshipStartPoints"),
    "Trapping Power & Efficiency|Arcade Bonus": ("keep", NOT_FOUND + ": no Arcade term in "
                                                 "skillstats2.TrappingEfficiency"),
}


def outcome(x: dict) -> tuple[str, str]:
    k, lst = x["key"], x["list"]
    found = O.get(f"{lst}|{k}")
    if found:
        return found
    if k in ("Yea I Already Know",):
        return "keep", MECHANIC
    if lst.startswith(("General ", "Percentage ")) and ("Chain" in k or k == "Keychains"):
        return "drawn", "a keychain's rolled bonus" if k == "Keychains" else k
    if lst.startswith("Percentage ") or "Obols" in k:
        return "keep", EQUIPMENT
    if lst == "Skill AFK":
        return "keep", ALL_AFK
    if lst == "Forging":
        return "keep", MECHANIC if k in ("Forge Conveyor Belt", "Brimstone Forge Slot") else FORGE
    raise SystemExit(f"no outcome for {lst} | {k}")


rows = []
for x in hand:
    action, detail = outcome(x)
    rows.append({"page": x["page"], "list": x["list"], "row": x["key"], "line": x["line"],
                 "action": action, "detail": detail})
(HERE / "hand_rows.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
kept = [{"page": r["page"], "list": r["list"], "row": r["row"], "reason": r["detail"]}
        for r in rows if r["action"] == "keep"]
(HERE / "hand_rows_kept.json").write_text(json.dumps(kept, indent=1, ensure_ascii=False), encoding="utf-8")
print(collections.Counter(r["action"] for r in rows), len(rows))
print(collections.Counter(r["detail"] for r in rows if r["action"] == "keep").most_common(8))
