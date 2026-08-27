import { SkillModel } from '../model/skillModel';

export class SkillBase { constructor(public index: number, public data: SkillModel) { } }



export const initSkillRepo = () => {
    return [    
        new SkillBase(0, <SkillModel>{
            "index": 0,
            "name": "Mining",
            "statistics": [
                "Mining Efficiency:",
                "Mining Speed:",
                "Multi-Ore Drop Chance:",
                "Ore Value Per Drop:",
                "EXP Multiplier:",
                "Minigame Reward Multi:",
                "Chance@To Mine Current@Rock:"
            ]
        }),
        new SkillBase(1, <SkillModel>{
            "index": 1,
            "name": "Smithing",
            "statistics": [
                "Special Craft Chance:",
                "Production Speed:",
                "Speed Multi from AGI:",
                "EXP Multiplier:"
            ]
        }),
        new SkillBase(2, <SkillModel>{
            "index": 2,
            "name": "Chopping",
            "statistics": [
                "Choppin Efficiency:",
                "Choppin Speed:",
                "Multi-Log Drop Chance:",
                "Log Value Per Drop:",
                "EXP Multiplier:",
                "Minigame Reward Multi:",
                "Chance@To Chop Current@Tree:"
            ]
        }),
        new SkillBase(3, <SkillModel>{
            "index": 3,
            "name": "Fishing",
            "statistics": [
                "Fishing Efficiency:",
                "Average Catch Time:",
                "Multi-Fish Chance:",
                "Fish Value Per Drop:",
                "EXP Multiplier:",
                "Minigame Reward Multi:"
            ]
        }),
        new SkillBase(4, <SkillModel>{
            "index": 4,
            "name": "Alchemy",
            "statistics": [
                "Your Cauldron:",
                "Total Brew Speed:",
                "Speed Multi from WIS:",
                "EXP Multiplier:"
            ]
        }),
        new SkillBase(5, <SkillModel>{
            "index": 5,
            "name": "Catching",
            "statistics": [
                "Catching Efficiency:",
                "Catching Speed:",
                "Multi-Bug Chance:",
                "Bug Value Per Drop:",
                "EXP Multiplier:",
                "Minigame Reward Multi:"
            ]
        }),
        new SkillBase(6, <SkillModel>{
            "index": 6,
            "name": "Trapping",
            "statistics": [
                "Trapping Efficiency:",
                "Bonus Capture for Critters",
                "on Current Map:",
                "EXP Multiplier:",
                "Minigame Reward Multi:",
                "Current Active Traps:"
            ]
        }),
        new SkillBase(7, <SkillModel>{
            "index": 7,
            "name": "Construction",
            "statistics": [
                "Build Rate:",
                "Speed Multi from STR:",
                "EXP Multiplier:",
                "Trimmed Slot Speed:",
                "Printer Sample Rate:"
            ]
        }),
        new SkillBase(8, <SkillModel>{
            "index": 8,
            "name": "Worship",
            "statistics": [
                "Worship Efficiency:",
                "Bonus Souls on This Map:",
                "Charge Speed:",
                "EXP Multiplier:",
                "Minigame Reward Multi:",
                "Current Charge:"
            ]
        }),
        new SkillBase(9, <SkillModel>{
            "index": 9,
            "name": "Cooking",
            "statistics": [
                "Cooking Efficiency:",
                "EXP Multiplier:",
                "Bonus Ladles from Efficiency:"
            ]
        }),
        new SkillBase(10, <SkillModel>{
            "index": 10,
            "name": "Breeding",
            "statistics": [
                "EXP Multiplier:",
                "杆Breeding Lv and EXP are shared",
                "between all characters"
            ]
        }),
        new SkillBase(11, <SkillModel>{
            "index": 11,
            "name": "Laboratory",
            "statistics": [
                "Lab Efficiency:",
                "EXP Multiplier:",
                "Total Line Width:",
                "EXP from Lab Efficiency:"
            ]
        }),
        new SkillBase(12, <SkillModel>{
            "index": 12,
            "name": "Sailing",
            "statistics": [
                "Boat Speed Multi:",
                "EXP Multi:",
                "Sailing Time to claim:",
                "Artifact Find Chance:",
                "杆Sailing Lv and EXP are shared",
                "between all characters"
            ]
        }),
        new SkillBase(13, <SkillModel>{
            "index": 13,
            "name": "Divinity",
            "statistics": [
                "Div Pts per hr:",
                "EXP Multi:",
                "Current Link:",
                "Current Style:"
            ]
        }),
        new SkillBase(14, <SkillModel>{
            "index": 14,
            "name": "Gaming",
            "statistics": [
                "Sprouts to harvest:",
                "Total Bit Multi:",
                "EXP Multi:",
                "杆Gaming Lv and EXP are shared",
                "between all characters"
            ]
        }),
        new SkillBase(15, <SkillModel>{
            "index": 15,
            "name": "Farming",
            "statistics": [
                "Crop Value Multi:",
                "Farming Speed Multi:",
                "Crop Evolution Multi:",
                "EXP Multi:",
                "Magic Bean Bonus:",
                "Land Rank EXP Multi:",
                "杆Farming Lv and EXP are shared",
                "between all characters"
            ]
        }),
        new SkillBase(16, <SkillModel>{
            "index": 16,
            "name": "Sneaking",
            "statistics": [
                "Ninja Twin Stealth:",
                "EXP Multi:"
            ]
        }),
        new SkillBase(17, <SkillModel>{
            "index": 17,
            "name": "Summoning",
            "statistics": [
                "(W) Essence Gain:",
                "(G) Essence Gain:",
                "(Y) Essence Gain:",
                "(B) Essence Gain:",
                "(P) Essence Gain:",
                "(R) Essence Gain:",
                "(C) Essence Gain:",
                "(T) Essence Gain:",
                "EXP Multi:",
                "杆Summoning Lv and EXP are shared",
                "between all characters"
            ]
        }),
        new SkillBase(18, <SkillModel>{
            "index": 18,
            "name": "Spelunking",
            "statistics": [
                "Spelunking Efficiency:",
                "Spelunking Speed:",
                "Multi-Page Drop Chance:",
                "Page Value Per Drop:",
                "EXP Multi:",
                "(Cave Delving Info)",
                "Total POW Multi:",
                "Total Amber gain Multi:"
            ]
        }),
        new SkillBase(19, <SkillModel>{
            "index": 19,
            "name": "Research",
            "statistics": [
                "Current EXP gain:",
                "EXP Multi:",
                "AFK Gains rate:",
                "杆Research Lv and EXP are shared",
                "between all characters"
            ]
        }),
        new SkillBase(20, <SkillModel>{
            "index": 20,
            "name": "21",
            "statistics": [
                "5"
            ]
        }),
        new SkillBase(21, <SkillModel>{
            "index": 21,
            "name": "22",
            "statistics": [
                "5"
            ]
        }),
        new SkillBase(22, <SkillModel>{
            "index": 22,
            "name": "23",
            "statistics": [
                "5"
            ]
        }),
        new SkillBase(23, <SkillModel>{
            "index": 23,
            "name": "24",
            "statistics": [
                "5"
            ]
        })    
]
}
