import { HoleBuildingModel } from '../model/holeBuildingModel';

export class HoleBuildingBase { constructor(public index: number, public data: HoleBuildingModel) { } }



export const initHoleBuildingRepo = () => {
    return [    
        new HoleBuildingBase(0, <HoleBuildingModel>{
            "name": "Opal Dividends",
            "x1": 0,
            "x2": 0,
            "maxLevel": 6,
            "x3": 1,
            "description": "Each opal invested in a villager now gives them 125 EXP/hr, instead of 100 EXP/hr @ Also worry not, you can reset your opals later at Cavern 7",
            "displayOrder": 0
        }),
        new HoleBuildingBase(1, <HoleBuildingModel>{
            "name": "Better Buckets",
            "x1": 1,
            "x2": 0,
            "maxLevel": 8,
            "x3": 1,
            "description": "Increases the base fill rate of all Well Buckets from 10/hr to 15/hr. IMPORTANT:You can click on the buckets for more info!",
            "displayOrder": 1
        }),
        new HoleBuildingBase(2, <HoleBuildingModel>{
            "name": "Cavern 'Porting",
            "x1": 0,
            "x2": 0,
            "maxLevel": 60,
            "x3": 1,
            "description": "All teleports to this map are free! Also, did you know you can double-click a map instead of pressing the Teleport button?",
            "displayOrder": 58
        }),
        new HoleBuildingBase(3, <HoleBuildingModel>{
            "name": "2nd Bucket!",
            "x1": 1,
            "x2": 0,
            "maxLevel": 130,
            "x3": 1,
            "description": "Adds another bucket at the Well! You'll need to expand your Gravel bar to hold the 130 needed to create this!",
            "displayOrder": 59
        }),
        new HoleBuildingBase(4, <HoleBuildingModel>{
            "name": "3rd Bucket!",
            "x1": 1,
            "x2": 1,
            "maxLevel": 850,
            "x3": 1,
            "description": "Adds another bucket at the Well! Remember, click a bucket to change what sediment it collects! That's how you get this gold resource!",
            "displayOrder": 2
        }),
        new HoleBuildingBase(5, <HoleBuildingModel>{
            "name": "4th Bucket!",
            "x1": 1,
            "x2": 2,
            "maxLevel": 3000,
            "x3": undefined,
            "description": "Adds yet another bucket at the Well!",
            "displayOrder": 12
        }),
        new HoleBuildingBase(6, <HoleBuildingModel>{
            "name": "Five Nights at Bucket",
            "x1": 1,
            "x2": 2,
            "maxLevel": 12500,
            "x3": undefined,
            "description": "Adds one more bucket at the Well! Five buckets!!! WOW! That's worth writing home about!",
            "displayOrder": 3
        }),
        new HoleBuildingBase(7, <HoleBuildingModel>{
            "name": "6th Bucket!",
            "x1": 1,
            "x2": 3,
            "maxLevel": 75000,
            "x3": undefined,
            "description": "Adds another bucket at the Well! I guess 5 wasn't enough for a go getter like yourself!",
            "displayOrder": 52
        }),
        new HoleBuildingBase(8, <HoleBuildingModel>{
            "name": "7rth Barckot?!",
            "x1": 1,
            "x2": 4,
            "maxLevel": 1,
            "x3": undefined,
            "description": "Adds another bucket at the Well! You DO want more buckets, right?",
            "displayOrder": 15
        }),
        new HoleBuildingBase(9, <HoleBuildingModel>{
            "name": "Last Bucket!",
            "x1": 1,
            "x2": 5,
            "maxLevel": 1,
            "x3": undefined,
            "description": "Adds another bucket at the Well! And it's the last one too, I hope your bucket lust is satiated!",
            "displayOrder": 16
        }),
        new HoleBuildingBase(10, <HoleBuildingModel>{
            "name": "9th Bucket!",
            "x1": 1,
            "x2": 6,
            "maxLevel": 1,
            "x3": undefined,
            "description": "Adds another bucket at the Well! Yea apparently there were a few more of these left!",
            "displayOrder": 14
        }),
        new HoleBuildingBase(11, <HoleBuildingModel>{
            "name": "Bucket Finale!",
            "x1": 1,
            "x2": 7,
            "maxLevel": 1,
            "x3": undefined,
            "description": "Adds another bucket at the Well! And yea this one is actually the last one, I don't think an 11th would fit on screen!",
            "displayOrder": 26
        }),
        new HoleBuildingBase(12, <HoleBuildingModel>{
            "name": "Bar Expand-o-rama",
            "x1": 1,
            "x2": 0,
            "maxLevel": 100,
            "x3": 1,
            "description": "Adds the 'Expand Full Bars' toggle to the Well! Let me explain... when a bar is full of sediment, you lose half of the sediment, but permanently increase the max by 1.50x!",
            "displayOrder": 24
        }),
        new HoleBuildingBase(13, <HoleBuildingModel>{
            "name": "UBER Bar Expand-o-rama-hala",
            "x1": 1,
            "x2": 0,
            "maxLevel": 28000,
            "x3": 1,
            "description": "Allow for UBER Full Bar Expansion, which means you can expand Well Bars beyond the previous limit of 14 times.",
            "displayOrder": 4
        }),
        new HoleBuildingBase(14, <HoleBuildingModel>{
            "name": "Expander Extravaganza",
            "x1": 1,
            "x2": 1,
            "maxLevel": 350,
            "x3": 1,
            "description": "Gives all your buckets +20% Fill Rate per bar expansion across all sediment types! This includes Uber expansions later! @ Total Bonus: +{%",
            "displayOrder": 57
        }),
        new HoleBuildingBase(15, <HoleBuildingModel>{
            "name": "Motherlode ~ Bucket Synergy",
            "x1": 1,
            "x2": 0,
            "maxLevel": 180,
            "x3": 1,
            "description": "Gives all your buckets 1.10x fill rate per Motherlode Layer you've destroyed! @ Total Bonus: {x",
            "displayOrder": 42
        }),
        new HoleBuildingBase(16, <HoleBuildingModel>{
            "name": "Green Amplifier",
            "x1": 1,
            "x2": 1,
            "maxLevel": 250,
            "x3": 1,
            "description": "Adds a new Amplifier stone to interact with at the Dawg Den!",
            "displayOrder": 17
        }),
        new HoleBuildingBase(17, <HoleBuildingModel>{
            "name": "Pink Amplifier",
            "x1": 1,
            "x2": 2,
            "maxLevel": 3250,
            "x3": 1,
            "description": "Adds a new Amplifier stone to interact with at the Dawg Den!",
            "displayOrder": 56
        }),
        new HoleBuildingBase(18, <HoleBuildingModel>{
            "name": "Yellow Amplifier",
            "x1": 1,
            "x2": 0,
            "maxLevel": 10000,
            "x3": undefined,
            "description": "Adds a new Amplifier stone to interact with at the Dawg Den!",
            "displayOrder": 49
        }),
        new HoleBuildingBase(19, <HoleBuildingModel>{
            "name": "Cyan Amplifier",
            "x1": 1,
            "x2": 3,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds a new Amplifier stone to interact with at the Dawg Den!",
            "displayOrder": 32
        }),
        new HoleBuildingBase(20, <HoleBuildingModel>{
            "name": "Purple Amplifier",
            "x1": 1,
            "x2": 13,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds a new Amplifier stone to interact with at the Dawg Den!",
            "displayOrder": 27
        }),
        new HoleBuildingBase(21, <HoleBuildingModel>{
            "name": "White Amplifier",
            "x1": 1,
            "x2": 6,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds a new Amplifier stone to interact with at the Dawg Den!",
            "displayOrder": 13
        }),
        new HoleBuildingBase(22, <HoleBuildingModel>{
            "name": "Dark Amplifier",
            "x1": 1,
            "x2": 18,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds a new Amplifier stone to interact with at the Dawg Den!",
            "displayOrder": 5
        }),
        new HoleBuildingBase(23, <HoleBuildingModel>{
            "name": "Amplifier Stackin'",
            "x1": 1,
            "x2": 2,
            "maxLevel": 10,
            "x3": undefined,
            "description": "You now get an additional +0.50x Multiplier at the Dawg Den for every 10 total charge across all amplifiers!",
            "displayOrder": 18
        }),
        new HoleBuildingBase(24, <HoleBuildingModel>{
            "name": "The Story Changes Over Time...",
            "x1": 1,
            "x2": 1,
            "maxLevel": 600,
            "x3": 1,
            "description": "Bravery Swords get +1 minimum DMG and +10 maximum DMG per 6 HR of AFK time at the Bravery Monument!",
            "displayOrder": 55
        }),
        new HoleBuildingBase(25, <HoleBuildingModel>{
            "name": "First Try, I swear!",
            "x1": 1,
            "x2": 0,
            "maxLevel": 10,
            "x3": undefined,
            "description": "If you throw the LAST bravery sword first, and it kills the monster, you get a +10% Sword Max DMG bonus for the rest of the story. If it doesn't kill, this bonus resets back to 0%",
            "displayOrder": 45
        }),
        new HoleBuildingBase(26, <HoleBuildingModel>{
            "name": "Even Better Buckets",
            "x1": 1,
            "x2": 1,
            "maxLevel": 25,
            "x3": undefined,
            "description": "Increases the base fill rate of all Well Buckets from 15/hr to 20/hr. Try changing your bucket to remove the rocks, once you remove that layer you can collect gold dust!",
            "displayOrder": 43
        }),
        new HoleBuildingBase(27, <HoleBuildingModel>{
            "name": "Eee String",
            "x1": 2,
            "x2": 10,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Permanently unlocks a new String Type for the Harp! You can level it up by plucking it, getting +1 EXP per 100% Harp Power!",
            "displayOrder": 39
        }),
        new HoleBuildingBase(28, <HoleBuildingModel>{
            "name": "Eff String",
            "x1": 2,
            "x2": 12,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Permanently unlocks a new String Type for the Harp! You can level it up by plucking it, getting +1 EXP per 100% Harp Power!",
            "displayOrder": 33
        }),
        new HoleBuildingBase(29, <HoleBuildingModel>{
            "name": "Geez String",
            "x1": 2,
            "x2": 14,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Permanently unlocks a new String Type for the Harp! You can level it up just like any other string, getting +1 EXP per 100% Harp Power!",
            "displayOrder": 37
        }),
        new HoleBuildingBase(30, <HoleBuildingModel>{
            "name": "Aye String",
            "x1": 2,
            "x2": 16,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Permanently unlocks a new String Type for the Harp! You can level it up just like any other string!",
            "displayOrder": 41
        }),
        new HoleBuildingBase(31, <HoleBuildingModel>{
            "name": "Bee String",
            "x1": 2,
            "x2": 18,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Permanently unlocks a new String Type for the Harp! You can level it up just like any other string!",
            "displayOrder": 6
        }),
        new HoleBuildingBase(32, <HoleBuildingModel>{
            "name": "Loaded Harp",
            "x1": 2,
            "x2": 10,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds +1 more string to the Harp, ready to be strummed until the end of (the) time (signature)!",
            "displayOrder": 28
        }),
        new HoleBuildingBase(33, <HoleBuildingModel>{
            "name": "Packed Harp",
            "x1": 2,
            "x2": 11,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds +1 more string to the Harp, you'll find it right next to all your other strings!",
            "displayOrder": 19
        }),
        new HoleBuildingBase(34, <HoleBuildingModel>{
            "name": "Hefty Harp",
            "x1": 2,
            "x2": 13,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds +1 more string to the Harp, it even makes sound when strummed! The other ones do too, but like, this one does too! Just incase you were worried it wouldn't.",
            "displayOrder": 60
        }),
        new HoleBuildingBase(35, <HoleBuildingModel>{
            "name": "Multitudinal Harp",
            "x1": 2,
            "x2": 15,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds +9999 more strings to the Harp! Haha nah just +1 string, figured I'd keep you on your toes! If I tricked you, you must go pluck the F string.",
            "displayOrder": 25
        }),
        new HoleBuildingBase(36, <HoleBuildingModel>{
            "name": "Sumptuous Harp",
            "x1": 2,
            "x2": 17,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Adds +1 more string to the Harp... all these strings really remind me of string cheese, I used to love it!",
            "displayOrder": 23
        }),
        new HoleBuildingBase(37, <HoleBuildingModel>{
            "name": "Domino Effect",
            "x1": 2,
            "x2": 4,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Strings give +20% more per string plucked during a strum... let me explain. Imagine you have 5 strings, this would mean the final string you pluck would be worth DOUBLE!",
            "displayOrder": 29
        }),
        new HoleBuildingBase(38, <HoleBuildingModel>{
            "name": "Variety Effect",
            "x1": 2,
            "x2": 6,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Strings give +30% more for each unique string type on your harp... I see you currently have $ different strings on your harp, so your strings are all worth #% more!",
            "displayOrder": 53
        }),
        new HoleBuildingBase(39, <HoleBuildingModel>{
            "name": "Stringy Effect",
            "x1": 2,
            "x2": 3,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Strings give +15% more. @ More what, you ask? More everything! They give more String EXP, more notes, higher chance for opal... so yea, MORE!",
            "displayOrder": 50
        }),
        new HoleBuildingBase(40, <HoleBuildingModel>{
            "name": "Reroll Keeper",
            "x1": 1,
            "x2": 5,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Each unused reroll you have in a Bravery Story gives +10% Sword Max DMG. So don't be all loosey goosey with those rerolls!",
            "displayOrder": 34
        }),
        new HoleBuildingBase(41, <HoleBuildingModel>{
            "name": "Fractalfly ~ Harp Synergy",
            "x1": 2,
            "x2": 13,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Boosts your Harp Note production by 1.10x per Undying Hive Layer you've destroyed! @ Total Bonus: {x",
            "displayOrder": 40
        }),
        new HoleBuildingBase(42, <HoleBuildingModel>{
            "name": "Double Dinger Ringer",
            "x1": 1,
            "x2": 3,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Ringing the Bell now has a +30% chance of giving +2 LV to a bonus, instead of just +1 LV",
            "displayOrder": 7
        }),
        new HoleBuildingBase(43, <HoleBuildingModel>{
            "name": "RNG Oxidizing Layer",
            "x1": 1,
            "x2": 4,
            "maxLevel": 10,
            "x3": undefined,
            "description": "When you Clean the Bell and FAIL to get a new Improvement Method, the success chance for next time goes up by 1.25x. This happens every fail, and resets when you finally succeed!",
            "displayOrder": 20
        }),
        new HoleBuildingBase(44, <HoleBuildingModel>{
            "name": "Gloomie Mulch",
            "x1": 0,
            "x2": 14,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gloomie mushrooms respawn +10% faster! In fact, ALL monsters across all the worlds of IdleOn respawn +10% faster!",
            "displayOrder": 46
        }),
        new HoleBuildingBase(45, <HoleBuildingModel>{
            "name": "Improvement Stackin'",
            "x1": 1,
            "x2": 12,
            "maxLevel": 10,
            "x3": undefined,
            "description": "For every 25 LVs across all Improvement Methods upgrades at the Bell, all your Improvement Method bonuses are 1.10x higher! @ Total bonus: }x",
            "displayOrder": 38
        }),
        new HoleBuildingBase(46, <HoleBuildingModel>{
            "name": "Gloomie Lootie",
            "x1": 0,
            "x2": 6,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+5% Drop Rate for each Colony of Gloomie Mushrooms defeated! Drop rate here as in like, the one for stuff outside of the Caverns. @ Total Bonus: +{%",
            "displayOrder": 47
        }),
        new HoleBuildingBase(47, <HoleBuildingModel>{
            "name": "Gloomie Expie",
            "x1": 0,
            "x2": 15,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+25% Class EXP gain for each Colony of Gloomie Mushrooms defeated! @ Total Bonus: +{%",
            "displayOrder": 48
        }),
        new HoleBuildingBase(48, <HoleBuildingModel>{
            "name": "Gloomie Opie",
            "x1": 0,
            "x2": 16,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+10% Villager EXP gain for each Colony of Gloomie Mushrooms successfully romanced... or defeated, whichever is higher. @ Total Bonus: +{%",
            "displayOrder": 54
        }),
        new HoleBuildingBase(49, <HoleBuildingModel>{
            "name": "Motherlode Trickledown",
            "x1": 0,
            "x2": 3,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Motherlode Layer you've destroyed!",
            "displayOrder": 44
        }),
        new HoleBuildingBase(50, <HoleBuildingModel>{
            "name": "Fractalfly Trickledown",
            "x1": 0,
            "x2": 15,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Undying Hive Layer you've destroyed!",
            "displayOrder": 61
        }),
        new HoleBuildingBase(51, <HoleBuildingModel>{
            "name": "Rift Guy",
            "x1": 4,
            "x2": 0,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Hey bet you weren't expecting to see me here, huh? Well, that's just how it goes with me, it's in my blood. It's how I roll. Go ahead, create me. Or don't, I'll keep being me.",
            "displayOrder": 35
        }),
        new HoleBuildingBase(52, <HoleBuildingModel>{
            "name": "DNA Rock Tumbler",
            "x1": 0,
            "x2": 0,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gives you a +60% chance to get an additional Grey Gene when trashing a Mob for every Power of 10 Gravel you have. @ Total Bonus: +{% Chance for extra Gene",
            "displayOrder": 8
        }),
        new HoleBuildingBase(53, <HoleBuildingModel>{
            "name": "Final Ballad of the Snail",
            "x1": 0,
            "x2": 13,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gives you a 1.04x higher success chance when leveling up Snail for every Power of 10 Trebel Notes you have. @ Total Bonus: {x Snail success chance",
            "displayOrder": 21
        }),
        new HoleBuildingBase(54, <HoleBuildingModel>{
            "name": "Noise Reduction Therapy",
            "x1": 0,
            "x2": 15,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gives you a multiplicative 1.20x Stealth bonus for all ninjas for every Power of 10 Quaver Notes you have. @ Total Bonus: {x Stealth",
            "displayOrder": 30
        }),
        new HoleBuildingBase(55, <HoleBuildingModel>{
            "name": "Tune of Artifaction",
            "x1": 0,
            "x2": 11,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gives you +10% Artifact Find Chance for every Power of 10 Natural Notes you have. @ Total Bonus: +{% Artifact Find Chance",
            "displayOrder": 9
        }),
        new HoleBuildingBase(56, <HoleBuildingModel>{
            "name": "Heavy Redstone Seasoning",
            "x1": 0,
            "x2": 2,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gives you a multiplicative 1.30x Cooking Speed bonus for every Power of 10 Redstone you have. @ Total Bonus: {x Cooking Speed",
            "displayOrder": 62
        }),
        new HoleBuildingBase(57, <HoleBuildingModel>{
            "name": "True Golden Edge",
            "x1": 0,
            "x2": 1,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gives all your players +20% Damage for every Power of 10 Golddust you have. @ Total Bonus: +{% Damage",
            "displayOrder": 71
        }),
        new HoleBuildingBase(58, <HoleBuildingModel>{
            "name": "Loadin' some 'Lode",
            "x1": 1,
            "x2": 0,
            "maxLevel": 12,
            "x3": 1,
            "description": "Gives +5 Bucket Fill Rate per Power of 10 Motherlode Ore mined. You have mined # so far! @ Total Bonus: +{/hr Bucket Fill Rate",
            "displayOrder": 80
        }),
        new HoleBuildingBase(59, <HoleBuildingModel>{
            "name": "Hiring the Hounds from Beyond",
            "x1": 1,
            "x2": 0,
            "maxLevel": 30,
            "x3": 1,
            "description": "Gives +10 B.F.R. per 100 hounds defeated in best runs of each class. 尬  Beginner:!, Warrior:#, Archer:$, Mage:% @ Total Bonus: +{/hr Bucket Fill Rate (B.F.R.)",
            "displayOrder": 69
        }),
        new HoleBuildingBase(60, <HoleBuildingModel>{
            "name": "Triple Tap Tinkle",
            "x1": 1,
            "x2": 6,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Ringing the Bell now has another +30% chance of giving +2 LV to a bonus instead of just +1 LV. Also, there's a new +20% chance of giving +3 LV instead of +2 or +1!",
            "displayOrder": 79
        }),
        new HoleBuildingBase(61, <HoleBuildingModel>{
            "name": "Compound Interest",
            "x1": 2,
            "x2": 12,
            "maxLevel": 600,
            "x3": undefined,
            "description": "You start with +1 more Court Coins every Power of 2 HRs of AFK time at the Justice Monument! So 2Hrs you get +1 coin, 4Hrs you get +2 coins, 8Hrs you get +3 coins, and so on!",
            "displayOrder": 63
        }),
        new HoleBuildingBase(62, <HoleBuildingModel>{
            "name": "Big Jar Mach II",
            "x1": 3,
            "x2": 20,
            "maxLevel": 10,
            "x3": 1,
            "description": "Upgrades the main jar, doubling the base value of every rupie you find. So if you see 2 red rupies, you actually got 4!",
            "displayOrder": 85
        }),
        new HoleBuildingBase(63, <HoleBuildingModel>{
            "name": "Big Jar Mach III",
            "x1": 3,
            "x2": 21,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Upgrades the main jar, allowing you to produce 2 jar types at once!",
            "displayOrder": 74
        }),
        new HoleBuildingBase(64, <HoleBuildingModel>{
            "name": "Big Jar Mach IV",
            "x1": 3,
            "x2": 22,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Upgrades the main jar, increasing the chance for multiple rupies in a jar by +50%",
            "displayOrder": 81
        }),
        new HoleBuildingBase(65, <HoleBuildingModel>{
            "name": "Big Jar Mach V",
            "x1": 3,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Upgrades the main jar, doubling the base value of every rupie you find AGAIN! If 2 red rupies gave you 4 before, now it's 8!!!",
            "displayOrder": 36
        }),
        new HoleBuildingBase(66, <HoleBuildingModel>{
            "name": "Big Jar Mach VI",
            "x1": 3,
            "x2": 25,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Upgrades the main jar, allowing you to produce 3 jar types at once!",
            "displayOrder": 89
        }),
        new HoleBuildingBase(67, <HoleBuildingModel>{
            "name": "Big Jar Mach VII",
            "x1": 3,
            "x2": 27,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Upgrades the main jar, reducing the production amount required to make jars by 30% so you can make them faster!",
            "displayOrder": 64
        }),
        new HoleBuildingBase(68, <HoleBuildingModel>{
            "name": "Big Jar Mach VIII",
            "x1": 3,
            "x2": 29,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Upgrades the main jar, doubling the base value of every rupie you find! This does not stack with the other ones... just kidding it totally does! ANOTHER 2x RUPIES!!!",
            "displayOrder": 90
        }),
        new HoleBuildingBase(69, <HoleBuildingModel>{
            "name": "Break All Button",
            "x1": 3,
            "x2": 21,
            "maxLevel": 200,
            "x3": 1,
            "description": "Adds a new button to the top left of the Jar, allowing you to break all jars at once!",
            "displayOrder": 76
        }),
        new HoleBuildingBase(70, <HoleBuildingModel>{
            "name": "Max Monument Rewards",
            "x1": 1,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Monument Reward Multi now increases at the normal rate of +100% daily for 4 full days! Before this upgrade, it was only 2 days...",
            "displayOrder": 70
        }),
        new HoleBuildingBase(71, <HoleBuildingModel>{
            "name": "Supergiant Jars",
            "x1": 3,
            "x2": 20,
            "maxLevel": 25,
            "x3": 1,
            "description": "Jars now COMBINE to save space! 10 Jars becomes 1 large jar, which gives 10x rewards. 10 large jars become 1 giant jar, which gives 100x rewards. This continues forever!",
            "displayOrder": 87
        }),
        new HoleBuildingBase(72, <HoleBuildingModel>{
            "name": "Light Speed",
            "x1": 3,
            "x2": 25,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Every POW 10 white rupies you own increases the production rate of jars by +10% @ Total Bonus: +{% Jar Producton Rate",
            "displayOrder": 91
        }),
        new HoleBuildingBase(73, <HoleBuildingModel>{
            "name": "Dark Luck",
            "x1": 3,
            "x2": 27,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Every POW 10 dark rupies you own increases the chance of enchanting collectibles from the Enchanted Jar by 1.10x @ Total Bonus: {x Enchantment",
            "displayOrder": 65
        }),
        new HoleBuildingBase(74, <HoleBuildingModel>{
            "name": "Jar Production Line",
            "x1": 3,
            "x2": 22,
            "maxLevel": 10,
            "x3": undefined,
            "description": "The requirement to make a jar is 5% lower per POW 10 jars made of the previous type. For example, making 100 Simple Jars would mean Tall jars are 10% quicker to make!",
            "displayOrder": 78
        }),
        new HoleBuildingBase(75, <HoleBuildingModel>{
            "name": "Advanced Collection",
            "x1": 3,
            "x2": 28,
            "maxLevel": 10,
            "x3": undefined,
            "description": "You can now find new collectible types from jars, found in the new 2nd page of your collection! Go collect 'em all!",
            "displayOrder": 72
        }),
        new HoleBuildingBase(76, <HoleBuildingModel>{
            "name": "Collect 'Em All",
            "x1": 3,
            "x2": 23,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gives a 1.02x chance to find a new collectible for every digit of all the rupies you own. @ Total Bonus: {x Collectible Chance",
            "displayOrder": 86
        }),
        new HoleBuildingBase(77, <HoleBuildingModel>{
            "name": "Roaring Flame",
            "x1": 3,
            "x2": 26,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+25% chance to get DOUBLE the Torches from Ancient Golems when picking them up!",
            "displayOrder": 66
        }),
        new HoleBuildingBase(78, <HoleBuildingModel>{
            "name": "The Sicilian",
            "x1": 3,
            "x2": 25,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+10% Total Gambit Score",
            "displayOrder": 92
        }),
        new HoleBuildingBase(79, <HoleBuildingModel>{
            "name": "Evertree Trickledown",
            "x1": 3,
            "x2": 20,
            "maxLevel": 400,
            "x3": 1,
            "description": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Evertree Trunk you've whittled!",
            "displayOrder": 22
        }),
        new HoleBuildingBase(80, <HoleBuildingModel>{
            "name": "Evertree ~ Rupie Synergy",
            "x1": 3,
            "x2": 20,
            "maxLevel": 100,
            "x3": 1,
            "description": "Boosts overall Rupie value by 1.10x per Evertree Trunk you've whittled! @ Total Bonus: {x",
            "displayOrder": 73
        }),
        new HoleBuildingBase(81, <HoleBuildingModel>{
            "name": "Rock Smart",
            "x1": 3,
            "x2": 23,
            "maxLevel": 10,
            "x3": undefined,
            "description": "After much thought, this schematic has decided to give +20% Monument AFK gain, and +2 Starting Attempts for the Wisdom Story per POW 10 Wisdom Monument Hours.",
            "displayOrder": 82
        }),
        new HoleBuildingBase(82, <HoleBuildingModel>{
            "name": "Sanctum of LOOT",
            "x1": 3,
            "x2": 27,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+20% Drop Rate for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{%",
            "displayOrder": 67
        }),
        new HoleBuildingBase(83, <HoleBuildingModel>{
            "name": "Sanctum of EXP",
            "x1": 3,
            "x2": 28,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+40% Class EXP for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{%",
            "displayOrder": 10
        }),
        new HoleBuildingBase(84, <HoleBuildingModel>{
            "name": "Sanctum of DMG",
            "x1": 3,
            "x2": 29,
            "maxLevel": 10,
            "x3": undefined,
            "description": "+100% Total Damage for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{%",
            "displayOrder": 75
        }),
        new HoleBuildingBase(85, <HoleBuildingModel>{
            "name": "Peer Reviewed Books",
            "x1": 3,
            "x2": 21,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Bolaia now get +7% Study Rate per LV, instead of the previous +5% per LV!",
            "displayOrder": 77
        }),
        new HoleBuildingBase(86, <HoleBuildingModel>{
            "name": "All This Ringing in my Ears",
            "x1": 3,
            "x2": 25,
            "maxLevel": 10,
            "x3": undefined,
            "description": "When Ringing the Bell, there is now a 25% chance to get 2x more LVs than you otherwise would have gotten!",
            "displayOrder": 83
        }),
        new HoleBuildingBase(87, <HoleBuildingModel>{
            "name": "Cutting Edge Research",
            "x1": 3,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Bolaia now get a massive +10% Study Rate per LV, instead of the previous +7% per LV!",
            "displayOrder": 93
        }),
        new HoleBuildingBase(88, <HoleBuildingModel>{
            "name": "Billion Dollar Grant",
            "x1": 3,
            "x2": 29,
            "maxLevel": 1000000000,
            "x3": 1,
            "description": "Bolaia now get a sumptuous +15% Study Rate per LV, instead of the previous +10% per LV!",
            "displayOrder": 11
        }),
        new HoleBuildingBase(89, <HoleBuildingModel>{
            "name": "Horsey Gambit",
            "x1": 3,
            "x2": 22,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Unlocks the Horsey challenge in the Gambit cavern.",
            "displayOrder": 68
        }),
        new HoleBuildingBase(90, <HoleBuildingModel>{
            "name": "Bishop Gambit",
            "x1": 3,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Unlocks the Bishop challenge in the Gambit cavern.",
            "displayOrder": 88
        }),
        new HoleBuildingBase(91, <HoleBuildingModel>{
            "name": "Queen Gambit",
            "x1": 3,
            "x2": 20,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Unlocks the Queen challenge in the Gambit cavern.",
            "displayOrder": 84
        }),
        new HoleBuildingBase(92, <HoleBuildingModel>{
            "name": "Castle Gambit",
            "x1": 3,
            "x2": 21,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Unlocks the Castle challenge in the Gambit cavern.",
            "displayOrder": 97
        }),
        new HoleBuildingBase(93, <HoleBuildingModel>{
            "name": "Noob Gambit",
            "x1": 3,
            "x2": 27,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Unlocks the Noob challenge in the Gambit cavern.",
            "displayOrder": 94
        }),
        new HoleBuildingBase(94, <HoleBuildingModel>{
            "name": "Trench ~ Coin Synergy",
            "x1": 4,
            "x2": 31,
            "maxLevel": 500,
            "x3": 1,
            "description": "Boosts the value of all coin types, also called Currencies, by 1.10x per Trench Depth you've cast! @ Total Bonus: {x",
            "displayOrder": 98
        }),
        new HoleBuildingBase(95, <HoleBuildingModel>{
            "name": "Size DOES Matter",
            "x1": 4,
            "x2": 32,
            "maxLevel": 7500,
            "x3": 1,
            "description": "When collecting a coinstack at The Fountain, you get +10% MULTI per stack height. Example:If a stack was 5 coins high, they'd all be worth 1.50x more!!!",
            "displayOrder": 95
        }),
        new HoleBuildingBase(96, <HoleBuildingModel>{
            "name": "Monument Mogmaxing",
            "x1": 1,
            "x2": 34,
            "maxLevel": 25000,
            "x3": 1,
            "description": "Monument Reward Multi now increases at the normal rate of +100% daily for 6 full days! Before this upgrade, it was only 4 days...",
            "displayOrder": 96
        }),
        new HoleBuildingBase(97, <HoleBuildingModel>{
            "name": "Triple Decker Extender",
            "x1": 4,
            "x2": 30,
            "maxLevel": 150,
            "x3": 1,
            "description": "All coinstacks at The Fountain can stack +3 coins higher than before!",
            "displayOrder": 99
        }),
        new HoleBuildingBase(98, <HoleBuildingModel>{
            "name": "Trench Trickledown",
            "x1": 4,
            "x2": 31,
            "maxLevel": 2500,
            "x3": 1,
            "description": "+15% All Skill Efficiency, and +10% All Skill EXP gain per Bottomless Trench Depth you've cast down to!",
            "displayOrder": 100
        }),
        new HoleBuildingBase(99, <HoleBuildingModel>{
            "name": "2nd Billion Dollar Grant",
            "x1": 3,
            "x2": 33,
            "maxLevel": 1000000000,
            "x3": 1,
            "description": "Bolaia now get a brilliant +20% Study Rate per LV, instead of the previous +15% per LV!",
            "displayOrder": 101
        }),
        new HoleBuildingBase(100, <HoleBuildingModel>{
            "name": "Glunko Conglomeration",
            "x1": 4,
            "x2": 34,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Crystal Glunko monsters in Cavern 18 now respawn 25% faster!",
            "displayOrder": 102
        }),
        new HoleBuildingBase(101, <HoleBuildingModel>{
            "name": "More Goo",
            "x1": 4,
            "x2": 35,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Whenever you pick up shapes dropped by Crystal Glunko monsters, there's a 10% chance to get DOUBLE the amount!",
            "displayOrder": 103
        }),
        new HoleBuildingBase(102, <HoleBuildingModel>{
            "name": "Justin Opal",
            "x1": 0,
            "x2": 36,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Its 'just an' Opal. A single opal.",
            "displayOrder": 104
        }),
        new HoleBuildingBase(103, <HoleBuildingModel>{
            "name": "Even More Goo",
            "x1": 4,
            "x2": 36,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Boosts your Double Shape chance from 10% up to 20%",
            "displayOrder": 105
        }),
        new HoleBuildingBase(104, <HoleBuildingModel>{
            "name": "Anotha One",
            "x1": 1,
            "x2": 37,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Gives you a 2nd Golden Bucket, which fills faster as described by the 'Golden Bucket Boost' upgrade at Cavern 16's Fountain",
            "displayOrder": 51
        }),
        new HoleBuildingBase(105, <HoleBuildingModel>{
            "name": "Increasingly More Goo",
            "x1": 4,
            "x2": 37,
            "maxLevel": 10,
            "x3": undefined,
            "description": "Boosts your Double Shape chance from 20% up to 30%",
            "displayOrder": 31
        }),
        new HoleBuildingBase(106, <HoleBuildingModel>{
            "name": "NameNameName",
            "x1": 3,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": "desc",
            "displayOrder": -1
        })    
]
}
