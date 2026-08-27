import { JadeUpgradeModel } from '../model/jadeUpgradeModel';

export class JadeUpgradeBase { constructor(public index: number, public data: JadeUpgradeModel) { } }



export const initJadeUpgradeRepo = () => {
    return [    
        new JadeUpgradeBase(0, <JadeUpgradeModel>{
            "name": "Quick Ref Access",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 0,
            "bonus": "Adds the Sneaking skill to your QuickRef menu! Manage your Ninja Twins from anywhere!"
        }),
        new JadeUpgradeBase(1, <JadeUpgradeModel>{
            "name": "Gold Food Beanstalk",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 1,
            "bonus": "Grows a giant beanstalk behind the ninja castle! Drop a stack of 10,000 Gold Food to add it with the beanstalk and permanently gain its bonus!"
        }),
        new JadeUpgradeBase(2, <JadeUpgradeModel>{
            "name": "Supersized Gold Beanstacking",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 2,
            "bonus": "You can now drop a stack of 100,000 Gold Food to supersize it! This will obviously give a bigger bonus, and will even enlargen the food on the stalk!"
        }),
        new JadeUpgradeBase(3, <JadeUpgradeModel>{
            "name": "Charmed, I'm Sure",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 3,
            "bonus": "All your Ninja Twins can now equip two of the same charm at once!"
        }),
        new JadeUpgradeBase(4, <JadeUpgradeModel>{
            "name": "Mob Cosplay Craze",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 4,
            "bonus": "Certain monsters in World 6 will now have a rare chance to drop Ninja Hats, but only the ones you've found already from the Ninja Castle!"
        }),
        new JadeUpgradeBase(5, <JadeUpgradeModel>{
            "name": "Level Exemption",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 5,
            "bonus": "Completely and utterly removes the UNDER-LEVELED bonus reduction of all stamps in your collection, now and forever. Amen."
        }),
        new JadeUpgradeBase(6, <JadeUpgradeModel>{
            "name": "Gaming to the MAX",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 6,
            "bonus": "All plant types in Gaming have +1 Max Evolution, but this one is 50,000x rarer than normal and will make you wonder if evolution is even real (it is)"
        }),
        new JadeUpgradeBase(7, <JadeUpgradeModel>{
            "name": "Revenge of the Pickle",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 7,
            "bonus": "Adds a new boss page to the left of World 1 in Deathnote. Each BoneJoePickle in your inventory counts as +1 Boss Deathnote Kill!"
        }),
        new JadeUpgradeBase(8, <JadeUpgradeModel>{
            "name": "The Artifact Matrix",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 8,
            "bonus": "Extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to Artifact Find Chance!"
        }),
        new JadeUpgradeBase(9, <JadeUpgradeModel>{
            "name": "The Slab Matrix",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 9,
            "bonus": "Further extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to all bonuses from the Slab!"
        }),
        new JadeUpgradeBase(10, <JadeUpgradeModel>{
            "name": "The Spirit Matrix",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 10,
            "bonus": "Even further extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to W6 Skill exp gain!"
        }),
        new JadeUpgradeBase(11, <JadeUpgradeModel>{
            "name": "The Crop Matrix",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 11,
            "bonus": "Yet again even further extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to Crop Depot!"
        }),
        new JadeUpgradeBase(12, <JadeUpgradeModel>{
            "name": "MSA Expander I",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 12,
            "bonus": "Adds a new bonus type to the Miniature Soul Apparatus in World 3, specifically Farming EXP!"
        }),
        new JadeUpgradeBase(13, <JadeUpgradeModel>{
            "name": "MSA Expander II",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 13,
            "bonus": "Adds a new bonus type to the Miniature Soul Apparatus in World 3, specifically Jade Coin Gain!"
        }),
        new JadeUpgradeBase(14, <JadeUpgradeModel>{
            "name": "MSA Expander III",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 14,
            "bonus": "Adds a new bonus type to the Miniature Soul Apparatus in World 3, specifically All Essence Gain!"
        }),
        new JadeUpgradeBase(15, <JadeUpgradeModel>{
            "name": "Deal Sweetening",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 15,
            "bonus": "Earn +25% more Magic Beans from the mysterious Legumulyte bean merchant found in the Troll Broodnest map."
        }),
        new JadeUpgradeBase(16, <JadeUpgradeModel>{
            "name": "No Meal Left Behind",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 16,
            "bonus": "Every 24 hours, your lowest level Meal gets +1 Lv. This only works on Meals Lv 2 or higher, and doesn't trigger on days you don't play."
        }),
        new JadeUpgradeBase(17, <JadeUpgradeModel>{
            "name": "Jade Coin Magnetism",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 17,
            "bonus": "Adds a new bonus of +5% Jade Coin Gain per 10 items found after 1000 items, as shown at The Slab in World 5."
        }),
        new JadeUpgradeBase(18, <JadeUpgradeModel>{
            "name": "Essence Confetti",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 18,
            "bonus": "Adds a new bonus of +3% All Essence Gain per 10 items found after 1000 items, as shown at The Slab in World 5."
        }),
        new JadeUpgradeBase(19, <JadeUpgradeModel>{
            "name": "Shrine Collective Bargaining Agreement",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 19,
            "bonus": "Shrines no longer lose EXP when moved around, so you can finally bring those baddies out of retirement!"
        }),
        new JadeUpgradeBase(20, <JadeUpgradeModel>{
            "name": "Papa Blob's Quality Guarantee",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 20,
            "bonus": "Increases the Max Level of all cooking meals by +10. Better meals, better levels, Papa Blob's."
        }),
        new JadeUpgradeBase(21, <JadeUpgradeModel>{
            "name": "Chef Geustloaf's Cutting Edge Philosophy",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 21,
            "bonus": "Increases the Max Level of all cooking meals by +10 again! But oh hoho, you sir are no Chef Geustloaf! Good luck cooking to these LVs!"
        }),
        new JadeUpgradeBase(22, <JadeUpgradeModel>{
            "name": "Crop Depot Scientist",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 22,
            "bonus": "Employs a friendly scientist blobulyte to keep a Data Sheet of all the crops you've ever found!"
        }),
        new JadeUpgradeBase(23, <JadeUpgradeModel>{
            "name": "Science Environmentally Sourced Pencil",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 23,
            "bonus": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+15% Cash from Mobs' per crop found!"
        }),
        new JadeUpgradeBase(24, <JadeUpgradeModel>{
            "name": "Science Pen",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 24,
            "bonus": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '1.02x Plant Evolution Chance in Gaming (multiplicative)' per Crop!"
        }),
        new JadeUpgradeBase(25, <JadeUpgradeModel>{
            "name": "Science Marker",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 25,
            "bonus": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+8% Jade Coin Gain' per Crop!"
        }),
        new JadeUpgradeBase(26, <JadeUpgradeModel>{
            "name": "Science Featherpen",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 26,
            "bonus": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '1.10x Cooking Speed (multiplicative)' per Crop!"
        }),
        new JadeUpgradeBase(27, <JadeUpgradeModel>{
            "name": "Reinforced Science Pencil",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 27,
            "bonus": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+20% Total Damage' per Crop!"
        }),
        new JadeUpgradeBase(28, <JadeUpgradeModel>{
            "name": "Science Crayon",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 28,
            "bonus": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+7% Shiny Mob Lv Up Rate and Mob Breeding Rate' per Crop!"
        }),
        new JadeUpgradeBase(29, <JadeUpgradeModel>{
            "name": "Science Paintbrush",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 29,
            "bonus": "Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+0.1 Base Critter caught in Trapping' per Crop!"
        }),
        new JadeUpgradeBase(30, <JadeUpgradeModel>{
            "name": "New Critter",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 30,
            "bonus": "Unlocks a new critter type to capture! These have their own very special vial in Alchemy."
        }),
        new JadeUpgradeBase(31, <JadeUpgradeModel>{
            "name": "Ionized Sigils",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 31,
            "bonus": "Sigils can now be upgraded a 3rd time. Push past lame ol' yellow, and further increasing those sigil boosts!"
        }),
        new JadeUpgradeBase(32, <JadeUpgradeModel>{
            "name": "The Endercaptain",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 32,
            "bonus": "Adds the Endercaptain to Recruitment pool. They're very rare, and have a hidden account-wide +25% Loot Multi and Artifact Find."
        }),
        new JadeUpgradeBase(33, <JadeUpgradeModel>{
            "name": "True Godly Blessings",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 33,
            "bonus": "All Divinity Gods give 1.05x higher Blessing bonus per God Rank. Whats a Blessing bonus? Select a god, it's the one on the bottom, go look."
        }),
        new JadeUpgradeBase(34, <JadeUpgradeModel>{
            "name": "Brighter Lighthouse Bulb",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 34,
            "bonus": "You can now find 3 additional Artifacts from The Edge island."
        }),
        new JadeUpgradeBase(35, <JadeUpgradeModel>{
            "name": "Sovereign Artifacts",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 35,
            "bonus": "You can now find Sovereign Artifacts from sailing, but only if you've found the Eldritch form first."
        }),
        new JadeUpgradeBase(36, <JadeUpgradeModel>{
            "name": "New Bribes",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 36,
            "bonus": "Mr. Pigibank is up to no good once again, and he's looking to get some funding from his favorite patron... you. Well, your wallet specifically."
        }),
        new JadeUpgradeBase(37, <JadeUpgradeModel>{
            "name": "Laboratory Bling",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 37,
            "bonus": "Adds 3 new Jewels to unlock at the Jewel Spinner in W4 Town. Or, get one for free every 700 total Lab LV as shown in Rift Skill Mastery."
        }),
        new JadeUpgradeBase(38, <JadeUpgradeModel>{
            "name": "Science Highlighter",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 38,
            "bonus": "Adds a new bonus type to your crop scientist! Specifically '+1% Drop Rate' per Crop after 100! So having 105 crops would only give +5%"
        }),
        new JadeUpgradeBase(39, <JadeUpgradeModel>{
            "name": "Emperor Season Pass",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 39,
            "bonus": "There is now a 50% chance to get +2 visits to the Emperor every day, and your maximum visits goes up from 6 to 11"
        }),
        new JadeUpgradeBase(40, <JadeUpgradeModel>{
            "name": "Science Fancy Pen",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 40,
            "bonus": "Adds the 'Spelunky' bonus to your scientist, which boosts both POW and Amber gain by 5% per Crop after 200! So having 210 crops only gives +50%"
        }),
        new JadeUpgradeBase(41, <JadeUpgradeModel>{
            "name": "Palette Slot",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 41,
            "bonus": "Unlocks +1 Palette Slot in Gaming! This would be kinda pointless on it's own... so it comes with +100% Palette Luck!"
        }),
        new JadeUpgradeBase(42, <JadeUpgradeModel>{
            "name": "Another Gallery Podium",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 42,
            "bonus": "Pardon my interruption sir, but I must urge you to buy this upgrade... another podium slot for your Gallery would be most becoming indeed!"
        }),
        new JadeUpgradeBase(43, <JadeUpgradeModel>{
            "name": "Coral Conservationism",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 43,
            "bonus": "Boosts daily coral gain at the Coral Reef in World 7 in Shimmerfin Deep Town in the game IdleOn on the Left side of the map by +20%"
        }),
        new JadeUpgradeBase(44, <JadeUpgradeModel>{
            "name": "Science Chalk",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 44,
            "bonus": "Adds a new bonus type to your crop scientist! Specifically '+1% Research EXP' per 10 Crops after 200! So 240 crops would only give +4%"
        }),
        new JadeUpgradeBase(45, <JadeUpgradeModel>{
            "name": "Depth Charge Disposal",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 45,
            "bonus": "All Minehead opponents in Mr. Minehead's Depth Charge game have 1 less Depth Charge to deploy! Less mines means less booms!"
        }),
        new JadeUpgradeBase(46, <JadeUpgradeModel>{
            "name": "Optimal Optometry",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 46,
            "bonus": "Your Optical Monocles give 1.35x more Insight EXP/hr, and your Kaleidoscopes have a 1.06x larger boost to adjacent magnifiers!"
        }),
        new JadeUpgradeBase(47, <JadeUpgradeModel>{
            "name": "UNDER CONSTRUCTION",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 47,
            "bonus": "This bonus isn't out yet, so you cant buy it! Please come back in a few updates, since this isn't out yet!"
        }),
        new JadeUpgradeBase(48, <JadeUpgradeModel>{
            "name": "UNDER CONSTRUCTION",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 48,
            "bonus": "This bonus isn't out yet, so you cant buy it! Please come back in a few updates, I made myself clear before!"
        }),
        new JadeUpgradeBase(49, <JadeUpgradeModel>{
            "name": "UNDER CONSTRUCTION",
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 49,
            "bonus": "This bonus isn't out yet. 'nuff said."
        })    
]
}
