"""Each wiki list, by page and heading, to the stats it corresponds to."""
SKILLS = {"Mining": "Mining", "Choppin": "Choppin", "Fishing": "Fishing", "Catching": "Catching"}
STATS: dict[tuple[str, str], list[str]] = {
    ("3D Printer", "Sample Size Bonuses"): ["Printer Sample Size"],
    ("3D Printer", "Sample Output"): ["Printer Output"],
    ("Coins", ""): ["Coins"], ("Coral Reef", "Daily Coral"): ["Daily Coral"],
    ("Crystal Monster", "Crystal Spawn Chance"): ["Crystal Spawn Chance"],
    ("Crystal Monster", "Guaranteed Crystal Spawns"): ["Guaranteed Crystal Spawns"],
    ("Drop Rate", ""): ["Drop Rate"], ("Glimbo's Swap Meet", "Glimbo Bonuses"): ["Glimbo Drop Rate"],
    ("SB/Agility", "General AGI"): ["AGI"], ("SB/Agility", "Percentage AGI"): ["AGI"],
    ("SB/Strength", "General STR"): ["STR"], ("SB/Strength", "Percentage STR"): ["STR"],
    ("SB/Wisdom", "General WIS"): ["WIS"], ("SB/Wisdom", "Percentage WIS"): ["WIS"],
    ("SB/All", "% All Stats"): ["Percentage All Stats"], ("SB/All", "General All Stat"): ["All Stats"],
    ("SB/Alchemy", "Bubble Cauldrons"): ["Bubble Cauldron Speed"],
    ("SB/Alchemy", "Liquid Cauldrons"): ["Liquid Rate", "Liquid Capacity"],
    ("SB/Alchemy", "Sigil Speed"): ["Sigil Speed"],
    ("SB/Breeding", "Breeding XP"): ["Breeding EXP"], ("SB/Breeding", "New Pet Odds"): ["New Pet Odds"],
    ("SB/Breeding", "Pet Damage"): ["Pet Damage"], ("SB/Breeding", "Shiny Chance/Speed"): ["Shiny Speed"],
    ("SB/Breeding", "Egg Cap & Incubator Time"): ["Egg Incubation Time"],
    ("SB/Breeding", "Breedability & Fenceyard Slots"): ["Breedability Speed"],
    ("SB/Construction", "Buildings"): ["Build Speed"], ("SB/Construction", "Cogs"): ["Cog Build Speed"],
    ("SB/Construction", "Construction EXP Gain"): ["Construction EXP"],
    ("SB/Construction", "Library"): ["Library Checkout Speed", "Max Book Level"],
    ("SB/Construction", "Printer and Samples"): ["Printer Sample Size", "Printer Output"],
    ("SB/Construction", "Refinery"): ["Refinery Cycle Time"], ("SB/Construction", "Shrines"): ["Shrine EXP"],
    ("SB/Cooking", "Cooking Efficiency"): ["Cooking Efficiency"], ("SB/Cooking", "Cooking Exp"): ["Cooking EXP"],
    ("SB/Cooking", "Cooking Speed"): ["Cooking Speed"],
    ("SB/Divinity", "Divinity EXP"): ["Divinity EXP"], ("SB/Divinity", "Divinity Gain"): ["Divinity Gain"],
    ("SB/Farming", "Crop EVO"): ["Crop Evolution"], ("SB/Farming", "Crop Value"): ["Crop Value"],
    ("SB/Farming", "Farming Speed"): ["Farming Speed"], ("SB/Farming", "OverGrowth"): ["Overgrowth Chance"],
    ("SB/Farming", "Magic Bean Bonus"): ["Magic Bean Trade"],
    ("SB/Forging", "Forge Cap and Speed"): ["Forge Capacity"],
    ("SB/GalleryMulti", "Gallery Bonus Multi"): ["Gallery Bonus Multi"],
    ("SB/Gaming", "Gaming Bits"): ["Gaming Bits"], ("SB/Gaming", "Gaming EXP"): ["Gaming EXP"],
    ("SB/General", "Skilling EXP Gain"): ["Skill EXP"],
    ("SB/General", "Skilling Efficiency"): ["All Skill Efficiency", "Base Skill Efficiency"],
    ("SB/Laboratory", "Laboratory EXP"): ["Laboratory EXP"],
    ("SB/Laboratory", "Laboratory Efficiency"): ["Laboratory Efficiency"],
    ("SB/Laboratory", "Laboratory Connection Range"): ["Laboratory Connection Range"],
    ("SB/Sailing", "Artifact Chance"): ["Artifact Chance"], ("SB/Sailing", "Sailing Speed"): ["Sailing Speed"],
    ("SB/Sailing", "Minimum Sailing Time"): ["Minimum Sailing Time"],
    ("SB/Smithing", "Smithing EXP"): ["Smithing EXP"], ("SB/Smithing", "Anvil Production"): ["Anvil Production Speed"],
    ("SB/Sneaking", "Stealth"): ["Stealth"], ("SB/Summoning", "Summoning EXP"): ["Summoning EXP"],
    ("SB/Trapping", "Trapping EXP Gain"): ["Trapping EXP"],
    ("SB/Trapping", "Trapping Power & Efficiency"): ["Trapping Efficiency", "Trapping Power"],
    ("SB/Trapping", "Shiny Critters"): ["Shiny Critter Chance"],
    ("SB/Trapping", "Critter Percentage, Utility"): ["Critter Quantity"],
    ("SB/Worship", "Worship EXP Gain"): ["Worship EXP"],
    ("SB/Worship", "Worship Power & Efficiency"): ["Worship Efficiency", "Worship Power"],
    ("SB/Worship", "Worship Charge"): ["Worship Charge Rate", "Worship Charge Capacity"],
    ("Template:Skillingbonus\\The Caverns", "Bucket Fill Rate"): ["Bucket Fill Rate"],
}
for skill in SKILLS:
    page = f"SB/{skill}"
    STATS[(page, f"{skill} Power & Efficiency")] = [f"{skill} Efficiency", f"{skill} Power"]
    STATS[(page, f"{skill} Speed")] = [f"{skill} Speed"]
    STATS[(page, f"{skill} EXP Gain")] = [f"{skill} EXP"]
    STATS[(page, f"{skill} AFK Gain and Capacity")] = [f"{skill} AFK Gains"]
STATS[("SB/Fishing", "Fishing AFK Gain & Capacity")] = ["Fishing AFK Gains"]
STATS[("SB/Mining", "Mining Prowess, Multi-Ore Chance")] = ["Multi-Ore Chance"]
STATS[("SB/Choppin", "Choppin Prowess, Multi-Log Chance")] = ["Multi-Log Chance"]
STATS[("SB/Catching", "Catching Prowess, Multi-Bug Chance")] = ["Multi-Bug Chance"]
STATS[("SB/Fishing", "Multi-Fish Chance & Prowess")] = ["Multi-Fish Chance"]
STATS[("SB/Fishing", "Utility & Minigame")] = ["Fishing Minigame"]
STATS[("SB/Mining", "Health Sources for Hearty Diggy Bubble")] = ["Max HP"]
STATS[("SB/Choppin", "Mana Sources for Hocus Choppus")] = ["Max MP"]
