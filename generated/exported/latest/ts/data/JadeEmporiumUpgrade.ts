import { GameText } from '../model/gameText';
import { JadeEmporiumUpgradeRowModel } from '../model/jadeEmporiumUpgradeRowModel';

export class JadeEmporiumUpgradeRowBase { constructor(public index: number, public data: JadeEmporiumUpgradeRowModel) { } }



export const initJadeEmporiumUpgrade = () => {
    return [    
        new JadeEmporiumUpgradeRowBase(0, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Quick Ref Access"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 0,
            "bonus": new GameText("Adds the Sneaking skill to your QuickRef menu! Manage your Ninja Twins from anywhere!"),
            "position": 0,
            "price": 300
        }),
        new JadeEmporiumUpgradeRowBase(1, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Gold Food Beanstalk"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 1,
            "bonus": new GameText("Grows a giant beanstalk behind the ninja castle! Drop a stack of 10,000 Gold Food to add it with the beanstalk and permanently gain its bonus!"),
            "position": 7,
            "price": 2673737.2017572057
        }),
        new JadeEmporiumUpgradeRowBase(2, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Supersized Gold Beanstacking"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 2,
            "bonus": new GameText("You can now drop a stack of 100,000 Gold Food to supersize it! This will obviously give a bigger bonus, and will even enlargen the food on the stalk!"),
            "position": 21,
            "price": 5392174451133.548
        }),
        new JadeEmporiumUpgradeRowBase(3, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Charmed, I'm Sure"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 3,
            "bonus": new GameText("All your Ninja Twins can now equip two of the same charm at once!"),
            "position": 22,
            "price": 14866435423496.701
        }),
        new JadeEmporiumUpgradeRowBase(4, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Mob Cosplay Craze"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 4,
            "bonus": new GameText("Certain monsters in World 6 will now have a rare chance to drop Ninja Hats, but only the ones you've found already from the Ninja Castle!"),
            "position": 35,
            "price": 1.7458114628156054e+22
        }),
        new JadeEmporiumUpgradeRowBase(5, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Level Exemption"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 5,
            "bonus": new GameText("Completely and utterly removes the UNDER-LEVELED bonus reduction of all stamps in your collection, now and forever. Amen."),
            "position": 2,
            "price": 8306.3232
        }),
        new JadeEmporiumUpgradeRowBase(6, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Gaming to the MAX"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 6,
            "bonus": new GameText("All plant types in Gaming have +1 Max Evolution, but this one is 50,000x rarer than normal and will make you wonder if evolution is even real (it is)"),
            "position": 26,
            "price": 843402905041792
        }),
        new JadeEmporiumUpgradeRowBase(7, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Revenge of the Pickle"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 7,
            "bonus": new GameText("Adds a new boss page to the left of World 1 in Deathnote. Each BoneJoePickle in your inventory counts as +1 Boss Deathnote Kill!"),
            "position": 15,
            "price": 11728855708.922926
        }),
        new JadeEmporiumUpgradeRowBase(8, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The Artifact Matrix"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 8,
            "bonus": new GameText("Extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to Artifact Find Chance!"),
            "position": 3,
            "price": 29237.495616000004
        }),
        new JadeEmporiumUpgradeRowBase(9, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The Slab Matrix"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 9,
            "bonus": new GameText("Further extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to all bonuses from the Slab!"),
            "position": 16,
            "price": 32786134794.351467
        }),
        new JadeEmporiumUpgradeRowBase(10, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The Spirit Matrix"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 10,
            "bonus": new GameText("Even further extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to W6 Skill exp gain!"),
            "position": 24,
            "price": 112370588116246.05
        }),
        new JadeEmporiumUpgradeRowBase(11, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The Crop Matrix"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 11,
            "bonus": new GameText("Yet again even further extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to Crop Depot!"),
            "position": 25,
            "price": 308115816772118.4
        }),
        new JadeEmporiumUpgradeRowBase(12, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("MSA Expander I"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 12,
            "bonus": new GameText("Adds a new bonus type to the Miniature Soul Apparatus in World 3, specifically Farming EXP!"),
            "position": 1,
            "price": 2018.52
        }),
        new JadeEmporiumUpgradeRowBase(13, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("MSA Expander II"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 13,
            "bonus": new GameText("Adds a new bonus type to the Miniature Soul Apparatus in World 3, specifically Jade Coin Gain!"),
            "position": 12,
            "price": 526518764.08774996
        }),
        new JadeEmporiumUpgradeRowBase(14, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("MSA Expander III"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 14,
            "bonus": new GameText("Adds a new bonus type to the Miniature Soul Apparatus in World 3, specifically All Essence Gain!"),
            "position": 18,
            "price": 254159335694.03723
        }),
        new JadeEmporiumUpgradeRowBase(15, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Deal Sweetening"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 15,
            "bonus": new GameText("Earn +25% more Magic Beans from the mysterious Legumulyte bean merchant found in the Troll Broodnest map."),
            "position": 23,
            "price": 40909682961694.125
        }),
        new JadeEmporiumUpgradeRowBase(16, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("No Meal Left Behind"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 16,
            "bonus": new GameText("Every 24 hours, your lowest level Meal gets +1 Lv. This only works on Meals Lv 2 or higher, and doesn't trigger on days you don't play."),
            "position": 13,
            "price": 1486978710.470063
        }),
        new JadeEmporiumUpgradeRowBase(17, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Jade Coin Magnetism"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 17,
            "bonus": new GameText("Adds a new bonus of +5% Jade Coin Gain per 10 items found after 1000 items, as shown at The Slab in World 5."),
            "position": 8,
            "price": 7825821.628152618
        }),
        new JadeEmporiumUpgradeRowBase(18, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Essence Confetti"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 18,
            "bonus": new GameText("Adds a new bonus of +3% All Essence Gain per 10 items found after 1000 items, as shown at The Slab in World 5."),
            "position": 6,
            "price": 900434.4679089931
        }),
        new JadeEmporiumUpgradeRowBase(19, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Shrine Collective Bargaining Agreement"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 19,
            "bonus": new GameText("Shrines no longer lose EXP when moved around, so you can finally bring those baddies out of retirement!"),
            "position": 10,
            "price": 65064778.74163517
        }),
        new JadeEmporiumUpgradeRowBase(20, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Papa Blob's Quality Guarantee"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 20,
            "bonus": new GameText("Increases the Max Level of all cooking meals by +10. Better meals, better levels, Papa Blob's."),
            "position": 19,
            "price": 705113781442.2388
        }),
        new JadeEmporiumUpgradeRowBase(21, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Chef Geustloaf's Cutting Edge Philosophy"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 21,
            "bonus": new GameText("Increases the Max Level of all cooking meals by +10 again! But oh hoho, you sir are no Chef Geustloaf! Good luck cooking to these LVs!"),
            "position": 27,
            "price": 2304830349241355
        }),
        new JadeEmporiumUpgradeRowBase(22, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Crop Depot Scientist"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 22,
            "bonus": new GameText("Employs a friendly scientist blobulyte to keep a Data Sheet of all the crops you've ever found!"),
            "position": 4,
            "price": 95334.39949824
        }),
        new JadeEmporiumUpgradeRowBase(23, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Environmentally Sourced Pencil"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 23,
            "bonus": new GameText("Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+15% Cash from Mobs' per crop found!"),
            "position": 17,
            "price": 91399047387.54865
        }),
        new JadeEmporiumUpgradeRowBase(24, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Pen"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 24,
            "bonus": new GameText("Adds a new bonus type to your crop scientist's Data Sheet! Specifically '1.02x Plant Evolution Chance in Gaming (multiplicative)' per Crop!"),
            "position": 9,
            "price": 22659559.187610283
        }),
        new JadeEmporiumUpgradeRowBase(25, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Marker"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 25,
            "bonus": new GameText("Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+8% Jade Coin Gain' per Crop!"),
            "position": 11,
            "price": 185590774.88264015
        }),
        new JadeEmporiumUpgradeRowBase(26, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Featherpen"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 26,
            "bonus": new GameText("Adds a new bonus type to your crop scientist's Data Sheet! Specifically '1.10x Cooking Speed (multiplicative)' per Crop!"),
            "position": 14,
            "price": 4183254385.157553
        }),
        new JadeEmporiumUpgradeRowBase(27, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Reinforced Science Pencil"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 27,
            "bonus": new GameText("Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+20% Total Damage' per Crop!"),
            "position": 5,
            "price": 297254.59335936
        }),
        new JadeEmporiumUpgradeRowBase(28, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Crayon"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 28,
            "bonus": new GameText("Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+7% Shiny Mob Lv Up Rate and Mob Breeding Rate' per Crop!"),
            "position": 20,
            "price": 1951919511674.787
        }),
        new JadeEmporiumUpgradeRowBase(29, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Paintbrush"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 29,
            "bonus": new GameText("Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+0.1 Base Critter caught in Trapping' per Crop!"),
            "position": 32,
            "price": 3.0490824168117137e+19
        }),
        new JadeEmporiumUpgradeRowBase(30, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("New Critter"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 30,
            "bonus": new GameText("Unlocks a new critter type to capture! These have their own very special vial in Alchemy."),
            "position": 29,
            "price": 5.259182476889438e+16
        }),
        new JadeEmporiumUpgradeRowBase(31, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Ionized Sigils"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 31,
            "bonus": new GameText("Sigils can now be upgraded a 3rd time. Push past lame ol' yellow, and further increasing those sigil boosts!"),
            "position": 33,
            "price": 2.5352754092714095e+20
        }),
        new JadeEmporiumUpgradeRowBase(32, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The Endercaptain"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 32,
            "bonus": new GameText("Adds the Endercaptain to Recruitment pool. They're very rare, and have a hidden account-wide +25% Loot Multi and Artifact Find."),
            "position": 34,
            "price": 2.1052116356572583e+21
        }),
        new JadeEmporiumUpgradeRowBase(33, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("True Godly Blessings"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 33,
            "bonus": new GameText("All Divinity Gods give 1.05x higher Blessing bonus per God Rank. Whats a Blessing bonus? Select a god, it's the one on the bottom, go look."),
            "position": 37,
            "price": 1.1960694503439421e+24
        }),
        new JadeEmporiumUpgradeRowBase(34, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Brighter Lighthouse Bulb"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 34,
            "bonus": new GameText("You can now find 3 additional Artifacts from The Edge island."),
            "position": 30,
            "price": 4.391706838630675e+17
        }),
        new JadeEmporiumUpgradeRowBase(35, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Sovereign Artifacts"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 35,
            "bonus": new GameText("You can now find Sovereign Artifacts from sailing, but only if you've found the Eldritch form first."),
            "position": 28,
            "price": 6288500694327210
        }),
        new JadeEmporiumUpgradeRowBase(36, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("New Bribes"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 36,
            "bonus": new GameText("Mr. Pigibank is up to no good once again, and he's looking to get some funding from his favorite patron... you. Well, your wallet specifically."),
            "position": 36,
            "price": 1.4459249279686715e+23
        }),
        new JadeEmporiumUpgradeRowBase(37, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Laboratory Bling"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 37,
            "bonus": new GameText("Adds 3 new Jewels to unlock at the Jewel Spinner in W4 Town. Or, get one for free every 700 total Lab LV as shown in Rift Skill Mastery."),
            "position": 31,
            "price": 3.661938184047181e+18
        }),
        new JadeEmporiumUpgradeRowBase(38, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Highlighter"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 38,
            "bonus": new GameText("Adds a new bonus type to your crop scientist! Specifically '+1% Drop Rate' per Crop after 100! So having 105 crops would only give +5%"),
            "position": 38,
            "price": 9.881987361367759e+24
        }),
        new JadeEmporiumUpgradeRowBase(39, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Emperor Season Pass"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 39,
            "bonus": new GameText("There is now a 50% chance to get +2 visits to the Emperor every day, and your maximum visits goes up from 6 to 11"),
            "position": 39,
            "price": 1.304800134738075e+28
        }),
        new JadeEmporiumUpgradeRowBase(40, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Fancy Pen"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 40,
            "bonus": new GameText("Adds the 'Spelunky' bonus to your scientist, which boosts both POW and Amber gain by 5% per Crop after 200! So having 210 crops only gives +50%"),
            "position": 40,
            "price": 1.7208763928144255e+31
        }),
        new JadeEmporiumUpgradeRowBase(41, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Palette Slot"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 41,
            "bonus": new GameText("Unlocks +1 Palette Slot in Gaming! This would be kinda pointless on it's own... so it comes with +100% Palette Luck!"),
            "position": 41,
            "price": 2.267123124073602e+34
        }),
        new JadeEmporiumUpgradeRowBase(42, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Another Gallery Podium"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 42,
            "bonus": new GameText("Pardon my interruption sir, but I must urge you to buy this upgrade... another podium slot for your Gallery would be most becoming indeed!"),
            "position": 42,
            "price": 2.983552217387991e+37
        }),
        new JadeEmporiumUpgradeRowBase(43, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Coral Conservationism"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 43,
            "bonus": new GameText("Boosts daily coral gain at the Coral Reef in World 7 in Shimmerfin Deep Town in the game IdleOn on the Left side of the map by +20%"),
            "position": 43,
            "price": 3.9222769329821743e+40
        }),
        new JadeEmporiumUpgradeRowBase(44, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science Chalk"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 44,
            "bonus": new GameText("Adds a new bonus type to your crop scientist! Specifically '+1% Research EXP' per 10 Crops after 200! So 240 crops would only give +4%"),
            "position": 44,
            "price": 5.151118232007698e+43
        }),
        new JadeEmporiumUpgradeRowBase(45, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Depth Charge Disposal"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 45,
            "bonus": new GameText("All Minehead opponents in Mr. Minehead's Depth Charge game have 1 less Depth Charge to deploy! Less mines means less booms!"),
            "position": 45,
            "price": 2.0274814473328748e+49
        }),
        new JadeEmporiumUpgradeRowBase(46, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Optimal Optometry"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 46,
            "bonus": new GameText("Your Optical Monocles give 1.35x more Insight EXP/hr, and your Kaleidoscopes have a 1.06x larger boost to adjacent magnifiers!"),
            "position": 46,
            "price": 7.972507451525067e+54
        }),
        new JadeEmporiumUpgradeRowBase(47, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Menagerie Maxxing"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 47,
            "bonus": new GameText("You get +1 extra mission in the Luminous Menagerie, as well as a small but noble 1.10x hourly Lumi gains multiplier!"),
            "position": 47,
            "price": 3.132038616904392e+60
        }),
        new JadeEmporiumUpgradeRowBase(48, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("UNDER CONSTRUCTION"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 48,
            "bonus": new GameText("This bonus isn't out yet, so you cant buy it! Please come back in a few updates, I made myself clear before!"),
            "position": undefined,
            "price": undefined
        }),
        new JadeEmporiumUpgradeRowBase(49, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("UNDER CONSTRUCTION"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 49,
            "bonus": new GameText("This bonus isn't out yet. 'nuff said."),
            "position": undefined,
            "price": undefined
        }),
        new JadeEmporiumUpgradeRowBase(50, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("UNDER CONSTRUCTION"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 49,
            "bonus": new GameText("This bonus isn't out yet. 'nuff said."),
            "position": undefined,
            "price": undefined
        }),
        new JadeEmporiumUpgradeRowBase(51, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("UNDER CONSTRUCTION"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 49,
            "bonus": new GameText("This bonus isn't out yet. 'nuff said."),
            "position": undefined,
            "price": undefined
        })    
]
}
