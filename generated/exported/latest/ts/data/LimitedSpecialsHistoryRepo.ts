import { GameText } from '../model/gameText';
import { LimitedSpecialsOfferModel } from '../model/limitedSpecialsOfferModel';
import { LimitedSpecialsPeriodModel } from '../model/limitedSpecialsPeriodModel';

export class LimitedSpecialsPeriodBase { constructor(public index: number, public data: LimitedSpecialsPeriodModel) { } }



export const initLimitedSpecialsHistoryRepo = () => {
    return [    
        new LimitedSpecialsPeriodBase(0, <LimitedSpecialsPeriodModel>{
            "first": "2022-07-12",
            "last": "2022-08-12",
            "started": "2022-07-11",
            "ended": "2022-09-15",
            "builds": [
                "2022-07-12",
                "2022-08-12"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM WING EQUIP"),
                    "description": new GameText("Gives you one of the following: Angel Wings (+11% AFK gains), Easter Eggs (+10% Total Dmg), Amarok Backstabber (+10% Def), Efaunt Tusks (+10% Efficiency), Chizoar Shards (+8% Total Dmg), or Troll Scales (+6% All Stat)"),
                    "cost": 950,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentKeychain20",
                    "name": new GameText("STAR BLOBULTYE KEYCHAIN"),
                    "description": new GameText("Gives you a top tier Star Blobulyte Keychain with +11% Total Damage bonus. Keychains are equipped on the 2nd equipment page!"),
                    "cost": 850,
                    "costIncrement": 250,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC CANDY"),
                    "description": new GameText("Gives 1 Cosmic Time Candy, which can give up to 500 HOURS of AFK time! On average, it will give 24 hrs."),
                    "cost": 300,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(1, <LimitedSpecialsPeriodModel>{
            "first": "2022-09-15",
            "last": "2022-12-27",
            "started": "2022-09-15",
            "ended": "2023-01-10",
            "builds": [
                "2022-09-15",
                "2022-09-21",
                "2022-12-19",
                "2022-12-21",
                "2022-12-21a",
                "2022-12-26",
                "2022-12-27"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP19",
                    "name": new GameText("RANDOM BOSS OBOL"),
                    "description": new GameText("Gives you one of the following obols: Amarok Obol (+4% Defence), Efaunt Obol (+5% Boss Damage), Slush Obol (+3% Skill Effic), Chizoar Obol (+4% Total Damage), or Troll Obol (+3% All Stats)"),
                    "cost": 600,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC LIQUID CAULDRON"),
                    "description": new GameText("Turns your 1st liquid cauldron into a dragonic cauldron, giving it 2x Liquid Capacity. (Note: The cauldron will only change visually if you have the bleach one. The 2x cap will apply regardless)"),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentKeychain26",
                    "name": new GameText("IDLE SKILLING KEYCHAIN"),
                    "description": new GameText("Gives you a random Idle Skilling keychain with up to +12% AFK Gain! Keychains are equipped on the 2nd equipment page!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(2, <LimitedSpecialsPeriodModel>{
            "first": "2023-01-10",
            "last": "2023-01-19",
            "started": "2023-01-10",
            "ended": "2023-01-30",
            "builds": [
                "2023-01-10",
                "2023-01-19"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentRings33",
                    "name": new GameText("WORLD 2 KILLER RING"),
                    "description": new GameText("Helps you reach world 3 faster! When Equipped, gives +30% Kills so you can open portals way faster, but ONLY IN WORLD 2."),
                    "cost": 550,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD 3 KILLER RING"),
                    "description": new GameText("Helps you reach world 4 faster! When Equipped, gives +30% Kills for things like opening portals and Deathnote, but ONLY IN WORLD 3."),
                    "cost": 700,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD 4 KILLER RING"),
                    "description": new GameText("Helps you reach world 5 faster! When Equipped, gives +30% Kills for things like opening portals and Deathnote, but ONLY IN WORLD 4."),
                    "cost": 900,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT MOON EXP PENDANT"),
                    "description": new GameText("Gives +35% EXP gain when killing monsters! Level up more, get more talent points... go harder, get better, go faster, get stronger! Also gives +5% monster respawn cuz why not lol"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC CANDY"),
                    "description": new GameText("Gives 1 Cosmic Time Candy, which can give up to 500 HOURS of AFK time! On average, it will give 24 hrs."),
                    "cost": 300,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(3, <LimitedSpecialsPeriodModel>{
            "first": "2023-01-30",
            "last": "2023-01-30",
            "started": "2023-01-30",
            "ended": "2023-02-10",
            "builds": [
                "2023-01-30"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "ObolHyper0",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM CAPE EQUIP"),
                    "description": new GameText("Gives you a random cape in the game! Can be any of the following: Angel Wings (+11% afk gains), Eggs (+10% dmg), Amarok (+10% Def), Efaunt (+10% Eff), Chizoar (+8% dmg), Troll (+6% all stat), Molten (+30% drop chance)"),
                    "cost": 950,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "Timecandy6",
                    "name": new GameText("72 HOUR CANDY"),
                    "description": new GameText("Thy most coveted of all candies! Gives 72 hours of AFK gains instantly, guaranteed!"),
                    "cost": 580,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(4, <LimitedSpecialsPeriodModel>{
            "first": "2023-02-11",
            "last": "2023-02-14",
            "started": "2023-02-10",
            "ended": "2023-02-23",
            "builds": [
                "2023-02-11",
                "2023-02-11a",
                "2023-02-14"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "ObolHyper0",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Timecandy5",
                    "name": new GameText("FREEBIE CANDY"),
                    "description": new GameText("Hey kid, how bout we get you a nice lil time candy for the road eh? It's on the house... plus a small freebie fee of course."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest40",
                    "name": new GameText("VALENSLIME BOXES"),
                    "description": new GameText("100 Choco Boxes to open! Average rewards are 60 HOURS of Time Candy, over 100 gems, and a 20% chance at a Rose Cape! YOU CAN ONLY GET 3 ROSE CAPES, so maybe don't buy after you get all 3!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 100
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats81",
                    "name": new GameText("SIEGE CAPTAIN CAP"),
                    "description": new GameText("Avast mateys, this here premium hat has got a +10% DROP RATE bonus, so it be extra pricey, yarrgh!"),
                    "cost": 820,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentHats80",
                    "name": new GameText("CORGI TOPPER HAT"),
                    "description": new GameText("It's SO CUTE OMG!!! The little fella is a premium hat that sits atop your head!"),
                    "cost": 400,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats33",
                    "name": new GameText("PAPER BAG HAT"),
                    "description": new GameText("Shame. Guilt. Sadness. Premium Hat. Pain. Degredation."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(5, <LimitedSpecialsPeriodModel>{
            "first": "2023-02-23",
            "last": "2023-02-25",
            "started": "2023-02-23",
            "ended": "2023-03-03",
            "builds": [
                "2023-02-23",
                "2023-02-25"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP26",
                    "name": new GameText("ANCIENT ARTIFACT"),
                    "description": new GameText("Upgrades a random artifact you own to its ANCIENT form! You can now buy these in the World 5 Gemshop section, but I'll offer you one here at a sweet 15% Discount!"),
                    "cost": 670,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "Pearl6",
                    "name": new GameText("PAIR OF PEARLS"),
                    "description": new GameText("You found a pair of what now? Where'd you find those, I don't remember stocking them... well, does it have a price tag? No? Eh lets just call it 1 gem... but the 2nd one is gonna cost ya extra!"),
                    "cost": 1,
                    "costIncrement": 1,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC LIQUID CAULDRON"),
                    "description": new GameText("Turns your 1st Liquid Cauldron into a Dragonic Cauldron, or 2nd Liquid Cauldron if you bought this before. Dragonic Cauldrons give 2x Liquid Capacity, a bonus which stacks with the 1.5x from Bleach Liquid Cauldrons."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Quest40",
                    "name": new GameText("VALENSLIME BOXES"),
                    "description": new GameText("100 Choco Boxes to open! Average rewards are 60 HOURS of Time Candy over 100 gems, and a 20% Chance at a Rose Cape! YOU CAN ONLY GET 3 ROSE CAPES, so maybe don't buy after you get all 3 capes!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 100
                },
                {
                    "slot": 5,
                    "item": "GemP19",
                    "name": new GameText("RANDOM BOSS OBOL"),
                    "description": new GameText("Gives you one of the Following Obols: Amarok Obol (+4% DEF), Efaunt Obol (+5% Boss Damage), Slush Obol (+3% Skill Efficiency), Chizoar Obol (+4% Total Damage), or Troll Obol (+3% ALL STAT)"),
                    "cost": 600,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD 4 KILL RING"),
                    "description": new GameText("All kills in World 4 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster! 30% Faster to be exact!"),
                    "cost": 844,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(6, <LimitedSpecialsPeriodModel>{
            "first": "2023-03-03",
            "last": "2023-03-27",
            "started": "2023-03-03",
            "ended": "2023-03-31",
            "builds": [
                "2023-03-03",
                "2023-03-24",
                "2023-03-25",
                "2023-03-26",
                "2023-03-27"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL SORCERER HAT"),
                    "description": new GameText("You can't be a real sorcerer without a big wizard hat! Comes with a +5% All Stats bonus, so your STR AGI WIS LUK will be in good hands!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentKeychain11",
                    "name": new GameText("DROP RATE KEYCHAIN"),
                    "description": new GameText("This keychain comes with +25% Drop Rate bonus! Currently, the best possible Drop Rate keychain is 16%, so this is the best Drop Rate Keychain in the game yo!"),
                    "cost": 725,
                    "costIncrement": 200,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "CardPack5",
                    "name": new GameText("GALAXY CARD PACK"),
                    "description": new GameText("A freebie card pack! Please check the CARDS section in the Gemshop, it's in the bottom left corner, to see what these card packs have in 'em!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "CardPack6",
                    "name": new GameText("SMOLDERIN CARD PACK"),
                    "description": new GameText("World 5 card packs at a nearly 50% off sale! Please check the CARDS section in the Gemshop, it's in the bottom left corner, to see what these card packs have in 'em!"),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentRingsChat9",
                    "name": new GameText("HONK RING"),
                    "description": new GameText(""),
                    "cost": 275,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(7, <LimitedSpecialsPeriodModel>{
            "first": "2023-04-01",
            "last": "2023-04-20",
            "started": "2023-03-31",
            "ended": "2023-04-28",
            "builds": [
                "2023-04-01",
                "2023-04-01a",
                "2023-04-19",
                "2023-04-20"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Pearl6",
                    "name": new GameText("DIVINITY PEARL"),
                    "description": new GameText("Gives you 5 Divinity Pearls, which give 40% EXP for the skill that's shown in the corner of the screen!"),
                    "cost": 200,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 5
                },
                {
                    "slot": 2,
                    "item": "Pearl5",
                    "name": new GameText("HOLY PEARL"),
                    "description": new GameText("Gives 5 Holy Pearls, which give Class EXP. The amount you gain is based on your Class LV! For example, Lv. 100 would give 37% exp, and Lv. 200 would give 15% Exp"),
                    "cost": 150,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 5
                },
                {
                    "slot": 3,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 463,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest72",
                    "name": new GameText("BOTTLED WIND"),
                    "description": new GameText("The bottles of wind will guide you to the places you need to be, but will never quite get to.."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP16",
                    "name": new GameText("DUNGEON DICE"),
                    "description": new GameText("Gives you 5 rolls of the Dungeon Loot Dice. Credits, Flurbos, and Keychains are all rewards!"),
                    "cost": 212,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 5
                },
                {
                    "slot": 6,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD 4 KILL RING"),
                    "description": new GameText("All kills in World 4 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster! 30% Faster to be exact!"),
                    "cost": 820,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats34",
                    "name": new GameText("PURPLE PARASITE"),
                    "description": new GameText("This little fella's name is Lamar, and it wants to give you a big ol' kiss right on the entirety of your head!"),
                    "cost": 345,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(8, <LimitedSpecialsPeriodModel>{
            "first": "O1.81",
            "last": "O1.85a",
            "started": "2023-04-28",
            "ended": "2023-06-30",
            "builds": [
                "O1.81",
                "O1.81a",
                "O1.81b",
                "O1.81c",
                "O1.81d",
                "O1.81e",
                "O1.81f",
                "O1.82",
                "O1.82a",
                "O1.82b",
                "O1.82c",
                "O1.83",
                "O1.85",
                "O1.85a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT MOON PENDANT"),
                    "description": new GameText("This necklace equipment comes with +35% Class EXP bonus, +5% Mob Respawn bonus, +3 Weapon Power, and +10 all stat!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE CLASS SWAP"),
                    "description": new GameText("Gives 1 Elite Class Swap token. Use this to swap between elite classes of a certain category, like Blood Berserker to Divine Knight"),
                    "cost": 650,
                    "costIncrement": 250,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "ExpBalloon3",
                    "name": new GameText("LARGE EXP BALLOON"),
                    "description": new GameText("Gives you a bundle of 10 large EXP Balloon. These give you some experience points, kinda neat."),
                    "cost": 610,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 10
                },
                {
                    "slot": 4,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemQ17",
                    "name": new GameText("4 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 3 star card to upgrade it to 4 stars! You can use it on any 3 star card you have, and hey, its freakin free, so I will be offended if you don't buy it!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "EquipmentRingsChat3",
                    "name": new GameText("MONEY TALKS CHAT RING"),
                    "description": new GameText(""),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentRingsChat9",
                    "name": new GameText("HONK CHAT RING"),
                    "description": new GameText(""),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(9, <LimitedSpecialsPeriodModel>{
            "first": "O1.86",
            "last": "O1.87a",
            "started": "2023-06-30",
            "ended": "2023-08-06",
            "builds": [
                "O1.86",
                "O1.87",
                "O1.87a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD 4 KILL RING"),
                    "description": new GameText("All kills in World 4 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster! 30% Faster to be exact!"),
                    "cost": 885,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentKeychain22",
                    "name": new GameText("MOB RESPAWN KEYCHAIN"),
                    "description": new GameText("This keychain comes with +20% Mob Respawn bonus! Currently, the best possible Mob Respawn keychain is 12%, so this is the best Mob Respawn Keychain in the game!"),
                    "cost": 725,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 445,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Ht",
                    "name": new GameText("HAT PREMIUMIFIER"),
                    "description": new GameText("Holy heck, a gemshop freebie! Turns any normal hat into a premium hat! This is the same item buyable in the Cosmetics section, but I'm putting it here also since it works great with the Premium Hat Swapper Stone!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 450,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 375,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "CardPack6",
                    "name": new GameText("SMOLDERIN CARD PACK"),
                    "description": new GameText("World 5 card packs at 50% off sale! Please check the CARDS section in the Gemshop, it's in the bottom left corner, to see what these card packs have in 'em!"),
                    "cost": 345,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentHats81",
                    "name": new GameText("SIEGE CAPTAIN CAP"),
                    "description": new GameText("Arr matey, this thar Premium Hat gives +10% Drop Rate, so ye can get back to plunderin' across the 7 seas... er, 5 worlds!"),
                    "cost": 480,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(10, <LimitedSpecialsPeriodModel>{
            "first": "O1.88",
            "last": "O1.89",
            "started": "2023-08-06",
            "ended": "2023-09-16",
            "builds": [
                "O1.88",
                "O1.88a",
                "O1.88b",
                "O1.89"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Island1",
                    "name": new GameText("ISLAND BOTTLES"),
                    "description": new GameText("Instantly gain 10 bottles for buying new Island Expeditions at the Deepwater Docks. These will be directly added to your total."),
                    "cost": 310,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD 3 KILL RING"),
                    "description": new GameText("All kills in World 3 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster! 30% Faster to be exact!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP12",
                    "name": new GameText("DISCOUNT BALLS"),
                    "description": new GameText("100 regular Arcade balls, but at a 33% Discounted Price! Great for getting more gold balls to buy upgrades with!"),
                    "cost": 185,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL SORCERER HAT"),
                    "description": new GameText("You can't be a real sorcerer without a big wizard hat! Comes with a +5% All Stats bonus, so your STR AGI WIS LUK will be in good hands!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT MOON PENDANT"),
                    "description": new GameText("This necklace equipment comes with +35% Class EXP bonus, +5% Mob Respawn bonus, +3 Weapon Power, and +10 all stat!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentRingsChat5",
                    "name": new GameText("BUBBLE CHAT RING"),
                    "description": new GameText(""),
                    "cost": 375,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Pearl5",
                    "name": new GameText("HOLY PEARL"),
                    "description": new GameText("Bro someone just like, dropped these off here. I have NO idea where they've been, if you want them just take them. Well, gimme a gem at the very least and they're yours!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("20% OFF, usually costs 480! Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(11, <LimitedSpecialsPeriodModel>{
            "first": "O1.90",
            "last": "O1.91",
            "started": "2023-09-16",
            "ended": "2023-10-21",
            "builds": [
                "O1.90",
                "O1.90a",
                "O1.90b",
                "O1.91"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Trophie",
                    "name": new GameText("BATTLE TROPHIES"),
                    "description": new GameText("Gives 25 trophies to spend in the Weekly Battle shop on new UI! Find the weekly battle in World 2 town, top right."),
                    "cost": 650,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentHats49",
                    "name": new GameText("THE CLASSIC"),
                    "description": new GameText("Oh this? Why, this is only the PEAK fashion statement in all of IdleOn! Influenced by trends of the late 2000s, its back and hotter than ever!"),
                    "cost": 420,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("10% OFF, usually costs 480! Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 430,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "ExpBalloon3",
                    "name": new GameText("LARGE EXP BALLOON"),
                    "description": new GameText("The classic red balloon has evaded thousands of monkey darts just to get here! Just like they are free of their monkey torment, they are all free in cost!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("25% OFF, usually costs 395! A time candy that gives a random amount of time for a nonrandom cost of gems! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 295,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM CAPE EQUIP"),
                    "description": new GameText("Gives you a random cape equipment, chosen from the ENTIRE pool of capes in the game! There are currently 13 capes, check the wiki if you want exact stats on all of them."),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE CLASS SWAP"),
                    "description": new GameText("Gives 1 Elite Class Swap token. Use this to swap between elite classes of a certain category, like Blood Berserker to Divine Knight"),
                    "cost": 700,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(12, <LimitedSpecialsPeriodModel>{
            "first": "O1.91a",
            "last": "O1.91a",
            "started": "2023-10-21",
            "ended": "2024-02-16",
            "builds": [
                "O1.91a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest79",
                    "name": new GameText("FALLOWEEN TREATS"),
                    "description": new GameText("Gives a bundle of 50 treats to open! There are 3 Falloween masks to collect, as well as the Falloween Nametag once you open 500 in total!"),
                    "cost": 200,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 50
                },
                {
                    "slot": 2,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC CAULDRON"),
                    "description": new GameText("Turns the 1st liquid cauldron DRAGONIC (or 2nd or 3rd if you already own dragonic cauldrons). These give 2x Liquid Capacity, and 1.3x liquid generation."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "GemP13",
                    "name": new GameText("ARCADE BALLZ"),
                    "description": new GameText("20% OFF, usually costs 1250! Gives 500 arcade balls, directly into your arcade to be dropped!"),
                    "cost": 990,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 480,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats89",
                    "name": new GameText("BORZOI TOPPER"),
                    "description": new GameText("He really went and did it for you, what a good boy! He sits atop your head, acting as a nice premium hat."),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "Trophie",
                    "name": new GameText("BATTLE TROPHIES"),
                    "description": new GameText("15% OFF! Gives 25 trophies to spend in the Weekly Battle shop on new UI! Find the weekly battle in World 2 town, top right."),
                    "cost": 550,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "Quest77",
                    "name": new GameText("GOLD POCKETWATCH"),
                    "description": new GameText("Gives you a pocketwatch that fast forwards a day, restocking shops and triggering various daily rewards and systems. One use only, of course."),
                    "cost": 450,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "Quest76",
                    "name": new GameText("SILVER POCKETWATCH"),
                    "description": new GameText("This pocketwatch on the other hand alters your daily reset time forward or backward by 15 mins, your choice. Silver is kinda lame, so have some on the house!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(13, <LimitedSpecialsPeriodModel>{
            "first": "O2.00",
            "last": "O2.01a",
            "started": "2024-02-16",
            "ended": "2024-03-01",
            "builds": [
                "O2.00",
                "O2.01",
                "O2.01a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD 5 KILL RING"),
                    "description": new GameText("All kills in World 5 count for 1.30x for opening portals to the next map. Helps you get to World 6 faster! 30% Faster to be exact!"),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD 4 KILL RING"),
                    "description": new GameText("All kills in World 4 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster! 30% Faster to be exact!"),
                    "cost": 840,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD 3 KILL RING"),
                    "description": new GameText("All kills in World 3 count for 1.30x for opening portals to the next map. Helps you get to World 4 faster! 30% Faster to be exact!"),
                    "cost": 720,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentRings33",
                    "name": new GameText("WORLD 2 KILL RING"),
                    "description": new GameText("All kills in World 2 count for 1.30x for opening portals to the next map. Helps you get to World 3 faster! 30% Faster to be exact!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT MOON PENDANT"),
                    "description": new GameText("This necklace equipment comes with +42% Class EXP bonus, +5% Mob Respawn bonus, +3 Weapon Power, and +10 all stat!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 9,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours, but on average give 24 hrs. @ 20% DISCOUNTED PRICE"),
                    "cost": 319,
                    "costIncrement": 0,
                    "maxPurchases": 30,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(14, <LimitedSpecialsPeriodModel>{
            "first": "O2.02",
            "last": "O2.03",
            "started": "2024-03-01",
            "ended": "2024-03-15",
            "builds": [
                "O2.02",
                "O2.03"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM CAPE"),
                    "description": new GameText("Gives you a random cape, it could be any one of them currently in IdleOn! There are 14 possibilities, including the ones from special bundles!"),
                    "cost": 1400,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING NAMETAG"),
                    "description": new GameText("Instead of telling the world that you dropped 2500 gems with the chat ring, show them with this nametag instead! Comes with a 40% Drop Rate bonus."),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRingsChat3",
                    "name": new GameText("MONEY TALKS CHAT RING"),
                    "description": new GameText(""),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest77",
                    "name": new GameText("GOLD POCKETWATCH"),
                    "description": new GameText("Gives you a pocketwatch that fast forwards a day, restocking shops and triggering various daily rewards and systems. One use only, of course."),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Timecandy6",
                    "name": new GameText("72 HOUR CANDY MAYBE"),
                    "description": new GameText("READ THIS BEFORE YOU BUY. This purchase has a 50% chance for the coveted 72 hr candy, and a 50% chance to just be a lame 12 hour candy. Ok you can stop reading now."),
                    "cost": 435,
                    "costIncrement": 0,
                    "maxPurchases": 16,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("10% OFF NORMAL PRICE! Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded!"),
                    "cost": 437,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP11",
                    "name": new GameText("FREE BALLS"),
                    "description": new GameText("Excuse me sir, but would you be interested in some of my balls? You are?? Great! I have some here just for you, free of charge! 1 gem fee though."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP13",
                    "name": new GameText("BIGGY ARCADE BALLS"),
                    "description": new GameText("23% OFF NORMAL PRICE! 500 arcade balls. Use these at the Arcade, found at the clown in World 2 town!"),
                    "cost": 962,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(15, <LimitedSpecialsPeriodModel>{
            "first": "O2.04",
            "last": "O2.07",
            "started": "2024-03-15",
            "ended": "2024-05-10",
            "builds": [
                "O2.04",
                "O2.04a",
                "O2.04b",
                "O2.04c",
                "O2.04d",
                "O2.04e",
                "O2.05",
                "O2.05a",
                "O2.06",
                "O2.07"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP35",
                    "name": new GameText("SQUARE HYPER OBOL"),
                    "description": new GameText("Gives you a random Square Hyper Obol! The four equal possibilites are +10% DROP RATE, +5% ALL STAT, +12% DAMAGE, and +6% MULTIKILL PER TIER!"),
                    "cost": 575,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentHats80",
                    "name": new GameText("CORGI HAT"),
                    "description": new GameText(""),
                    "cost": 325,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("20% OFF NORMAL PRICE! Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE CLASS SWAP"),
                    "description": new GameText("Gives 1 Elite Class Swap token. Use this to swap between elite classes of a certain category, like Blood Berserker to Divine Knight"),
                    "cost": 650,
                    "costIncrement": 250,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD 5 KILL RING"),
                    "description": new GameText("All kills in World 5 count for 1.30x for opening portals to the next map. Helps you get to World 6 faster! 30% Faster to be exact!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD 3 KILL RING"),
                    "description": new GameText("All kills in World 3 count for 1.30x for opening portals to the next map. Helps you get to World 4 faster! 30% Faster to be exact!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("20% OFF NORMAL PRICE! A time candy that gives a random amount of time! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 325,
                    "costIncrement": 0,
                    "maxPurchases": 18,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemQ17",
                    "name": new GameText("4 STAR CARDIFIER"),
                    "description": new GameText("99.99999% OFF NORMAL PRICE! Use this on a 3 star card to upgrade it to 4 stars instantly! No randomness involved! You'll see where to use these by clicking a card in game."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(16, <LimitedSpecialsPeriodModel>{
            "first": "O2.08",
            "last": "O2.09a",
            "started": "2024-05-10",
            "ended": "2024-06-08",
            "builds": [
                "O2.08",
                "O2.09",
                "O2.09a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM PENDANT"),
                    "description": new GameText("This necklace equipment comes with a 1.30X Damage Multi bonus, and +20% Mob Respawn bonus!"),
                    "cost": 870,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC CAULDRON"),
                    "description": new GameText("Turns the 1st liquid cauldron DRAGONIC (or 2nd or 3rd if you already own dragonic cauldrons). These give 2x Liquid Capacity, and 1.3x liquid generation."),
                    "cost": 940,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentCape0",
                    "name": new GameText("RANDOM CAPE"),
                    "description": new GameText("Gives you a random cape, it could be any one of them currently in IdleOn! There are 14 possibilities, including the ones from special bundles! 10% OFF NORMAL PRICE!"),
                    "cost": 1260,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("These candies give up to 500 hours, but on average give 24 hrs. Click on them in game to see specific odds and possibilities!"),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD 4 KILL RING"),
                    "description": new GameText("All kills in World 4 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster! 30% Faster to be exact!"),
                    "cost": 710,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 9,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("FREEBIE ALERT! Gives you a random Circle Hyper Obol! The possibilities are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(17, <LimitedSpecialsPeriodModel>{
            "first": "O2.1",
            "last": "O2.1",
            "started": "2024-06-08",
            "ended": "2024-06-20",
            "builds": [
                "O2.1"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP36",
                    "name": new GameText("1 HOUR OF FEATHERS"),
                    "description": new GameText("Instantly generate 1 hour of feathers in Orion's Feather Enterprise, a new gameplay feature in World 1! WARNING: Don't buy this until you start generating feathers, of course!"),
                    "cost": 242,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag12",
                    "name": new GameText("MEGAFEATHER NAMETAG"),
                    "description": new GameText("A special Nametag equipment you can put on any character! Comes with a 1.20x Damage bonus! Sure, it won't get you to world 6 by itself, but damage number WILL go up!"),
                    "cost": 1450,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("FREE! OH YEA!!! Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "GemP35",
                    "name": new GameText("SQUARE HYPER OBOL"),
                    "description": new GameText("Gives you a random Square Hyper Obol! The four equal possibilites are +10% DROP RATE, +5% ALL STAT, +12% DAMAGE, and +6% MULTIKILL PER TIER!"),
                    "cost": 575,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD 3 KILL RING"),
                    "description": new GameText("All kills in World 3 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster! 30% Faster to be exact!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("20% OFF! A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 27,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING NAMETAG"),
                    "description": new GameText("A very special Nametag equipment you can put on any character! Comes with +40% Drop Rate, and is the ULTIMATE DRIP."),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentKeychain20",
                    "name": new GameText("DAMAGE NAMETAG"),
                    "description": new GameText("This keychain comes with +25% Total Damage bonus! Damage numbers TO THE MOON! AND STARS... SINCE HE'S HOLDING A STAR!"),
                    "cost": 725,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(18, <LimitedSpecialsPeriodModel>{
            "first": "O2.1a",
            "last": "O2.12a",
            "started": "2024-06-20",
            "ended": "2024-08-10",
            "builds": [
                "O2.1a",
                "O2.11",
                "O2.12",
                "O2.12a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP36",
                    "name": new GameText("1 HOUR OF FEATHERS"),
                    "description": new GameText("Instantly generate 1 hour of fish at Poppy's Fisheroo Pool, a new gameplay feature in World 2! WARNING: Don't buy this until you start catching fish, or you'll get 1 hour of nothing!"),
                    "cost": 272,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "CardPack7",
                    "name": new GameText("MEGAFEATHER NAMETAG"),
                    "description": new GameText("30% OFF NORMAL PRICE! Gives you 1 World 6 cardpack. You can see the drop table in the Cards section of the gemshop."),
                    "cost": 495,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL SORCERER HAT"),
                    "description": new GameText("You can't be a real sorcerer without a big wizard hat! Comes with a +5% All Stats bonus, so your STR AGI WIS LUK will be in good hands!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest77",
                    "name": new GameText("GOLD POCKETWATCH"),
                    "description": new GameText("Gives you a pocketwatch that fast forwards a day, restocking shops and triggering various daily rewards and systems. This wont impact Orion the Owl or Poppy the Kangaroo Mouse, nice try."),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE CLASS SWAP"),
                    "description": new GameText("Gives 1 Elite Class Swap token. Use this to swap between elite classes of a certain category, like Blood Berserker to Divine Knight"),
                    "cost": 650,
                    "costIncrement": 250,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("99.9% OFF! FREEBIE! A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(19, <LimitedSpecialsPeriodModel>{
            "first": "O2.12b",
            "last": "O2.12b",
            "started": "2024-08-10",
            "ended": "2024-11-07",
            "builds": [
                "O2.12b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest88",
                    "name": new GameText("GOLDEN OYSTER"),
                    "description": new GameText("Gives you 1 Golden Oyster, which has a 65% chance to give 1 to 7 Event Points, 25% chance for time candy or balloons, and 10% chance for an equipment item!"),
                    "cost": 225,
                    "costIncrement": 0,
                    "maxPurchases": 42,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest49",
                    "name": new GameText("75 SUMMER COOLERS"),
                    "description": new GameText("Gives you 75 Summer Coolers to open!"),
                    "cost": 510,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 75
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("10% OFF NORMAL PRICE! Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 435,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours, but on average give 24 hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP35",
                    "name": new GameText("SQUARE HYPER OBOL"),
                    "description": new GameText("20% OFF NORMAL PRICE! Gives you a random Square Hyper Obol! The four equal possibilites are +10% DROP RATE, +5% ALL STAT, +12% DAMAGE, and +6% MULTIKILL PER TIER!"),
                    "cost": 450,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "CardPack4",
                    "name": new GameText("DUNGEON CARD PACK"),
                    "description": new GameText("FREEBIE CARD PACK! Gives you a Dungeon card pack to open, for dungeon cards!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemP37",
                    "name": new GameText("2 HOURS OF FEATHERS"),
                    "description": new GameText("Instantly generate 2 hours of feathers at Orion's Feather Enterprise, a new gameplay feature in World 1! WARNING: Don't buy this until you start catching generating feathers, or you'll get nothing!"),
                    "cost": 170,
                    "costIncrement": 0,
                    "maxPurchases": 24,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP36",
                    "name": new GameText("2 HOURS OF FISH"),
                    "description": new GameText("Instantly generate 2 hours of fish at Poppy's Fisheroo Pool, a new gameplay feature in World 2! WARNING: Don't buy this until you start catching fish with Poppy, or you'll get nothing!"),
                    "cost": 185,
                    "costIncrement": 0,
                    "maxPurchases": 24,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(20, <LimitedSpecialsPeriodModel>{
            "first": "O2.20",
            "last": "O2.20b",
            "started": "2024-11-07",
            "ended": "2024-11-14",
            "builds": [
                "O2.20",
                "O2.20a",
                "O2.20b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest90",
                    "name": new GameText("BLINDING LANTERN"),
                    "description": new GameText("I heard about the recent disaster near that hole over in World 5, those poor villagers! Please, take these lanterns and go help them, they're on the house of course!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE CLASS SWAP"),
                    "description": new GameText("Gives 1 Elite Class Swap token. Use this to swap between elite classes of a certain category, like Blood Berserker to Divine Knight"),
                    "cost": 820,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Pearl6",
                    "name": new GameText("DIVINITY PEARL"),
                    "description": new GameText("Gives you 5 Divinity Pearls, which give 40% EXP for the skill that's shown in the corner of the screen! ONLY WORKS FOR SKILLS UNDER LV 50!"),
                    "cost": 245,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 5
                },
                {
                    "slot": 6,
                    "item": "Timecandy6",
                    "name": new GameText("72 HOUR CANDY MAYBE"),
                    "description": new GameText("READ THIS BEFORE YOU BUY. This purchase has a 20% chance for the coveted 72 hr candy, and a 80% chance to just be a lame 12 hour candy. Ok you can stop reading now."),
                    "cost": 195,
                    "costIncrement": 0,
                    "maxPurchases": 30,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM PENDANT"),
                    "description": new GameText("This necklace equipment comes with a 1.30X Damage Multi bonus, and +20% Mob Respawn bonus!  20% OFF NORMAL PRICE!"),
                    "cost": 696,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(21, <LimitedSpecialsPeriodModel>{
            "first": "O2.21",
            "last": "O2.22b",
            "started": "2024-11-14",
            "ended": "2024-11-28",
            "builds": [
                "O2.21",
                "O2.22",
                "O2.22a",
                "O2.22b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP44",
                    "name": new GameText("EQUINOX PINGY"),
                    "description": new GameText("Adds a lil' Equinox Pingy critter to roam around in the Equinox Valley! Each one of them gives you +10% Equinox Bar Fill Rate, permanently!"),
                    "cost": 355,
                    "costIncrement": 25,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC CAULDRON"),
                    "description": new GameText("Turns the 1st liquid cauldron DRAGONIC (or 2nd or 3rd or 4th if you already own dragonic cauldrons). These give 2x Liquid Capacity, and 1.3x liquid generation."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD 5 KILL RING"),
                    "description": new GameText("20% OFF NORMAL PRICE! All kills in World 5 count for 1.30x for opening portals to the next map. Helps you get to World 6 faster! 30% Faster to be exact!"),
                    "cost": 600,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("10% OFF NORMAL PRICE! Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 435,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLER NAMETAG"),
                    "description": new GameText("This nametag comes with a +40% Drop Rate bonus, and +5 All Stat! Oh, and +20 Defence... but it's made of solid gold, so it ain't cheap!"),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentKeychain26",
                    "name": new GameText("FREE CHAINZ"),
                    "description": new GameText("It's exactly like the purchase next to it, but FREE! So go read that one if you want to know what this is!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "EquipmentKeychain26",
                    "name": new GameText("IDLE KEYCHAINS"),
                    "description": new GameText("Gives you a keychain made from keys smuggled from the Steam game Idle Skilling! They give anywhere from +8% to +16% AFK Gains, and come in 3 different styles!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours of AFK time, but on average give 24 hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 9,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(22, <LimitedSpecialsPeriodModel>{
            "first": "O2.23",
            "last": "O2.25",
            "started": "2024-11-28",
            "ended": "2025-01-19",
            "builds": [
                "O2.23",
                "O2.23a",
                "O2.24",
                "O2.24a",
                "O2.25"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL SORCERER HAT"),
                    "description": new GameText("You can't be a real sorcerer without a big wizard hat! Comes with a +5% All Stats bonus, so your STR AGI WIS LUK will be in good hands!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentPendant28",
                    "name": new GameText("CRESCENT MOON PENDANT"),
                    "description": new GameText("This necklace equipment comes with +35% Class EXP bonus, +5% Mob Respawn bonus, +3 Weapon Power, and +10 all stat!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRingsChat9",
                    "name": new GameText("HONK CHAT RING"),
                    "description": new GameText(""),
                    "cost": 275,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("40% OFF SALE! Gives you a Lantern usable item, use it to instantly get 2 hours of ALL Cavern progress! And yes, this includes and 2 hours of Villager EXP gain!"),
                    "cost": 147,
                    "costIncrement": 0,
                    "maxPurchases": 30,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats81",
                    "name": new GameText("SIEGE CAPTAIN HAT"),
                    "description": new GameText("Arr, ye can't consider yerself a REAL pirate without wearin' a hat like this! Comes with a +10% Drop rate bonus!"),
                    "cost": 650,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "CardPack6",
                    "name": new GameText("SMOLDERIN CARD PACK"),
                    "description": new GameText("World 5 card packs at 99.9% OFF SALE! Go check the CARDS section in the Gemshop, it's in the bottom left corner, to see what these card packs have in 'em!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentKeychain11",
                    "name": new GameText("DROP RATE KEYCHAIN"),
                    "description": new GameText("This keychain comes with +25% Drop Rate bonus! Currently, the best possible Drop Rate keychain is 16%, so this is the best Drop Rate Keychain in the game yo!"),
                    "cost": 725,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("20% OFF SALE! A time candy that gives a random amount of time for a nonrandom cost of gems! @ These candies give up to 500 hours of AFK time, but on average give 24 hrs."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 14,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(23, <LimitedSpecialsPeriodModel>{
            "first": "O2.26",
            "last": "O2.28a",
            "started": "2025-01-19",
            "ended": "2025-02-15",
            "builds": [
                "O2.26",
                "O2.26a",
                "O2.26b",
                "O2.26c",
                "O2.26d",
                "O2.26e",
                "O2.26f",
                "O2.27",
                "O2.27a",
                "O2.28",
                "O2.28a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats112",
                    "name": new GameText("DEATHBRINGER HOOD"),
                    "description": new GameText("The hood of the reaper himself! Comes with a 1.25x Extra Bones multiplier, which will help upgrade the GRIMOIRE while playing on your Deathbringer!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM PENDANT"),
                    "description": new GameText("30% OFF SALE!!! This necklace equipment comes with a 1.30X Damage Multi bonus, and +20% Mob Respawn bonus!"),
                    "cost": 609,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD 5 KILL RING"),
                    "description": new GameText("All kills in World 5 count for 1.30x for opening portals to the next map. Helps you get to World 6 faster! 30% Faster to be exact!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "RibbonBig4",
                    "name": new GameText("LOW TIER RIBBON"),
                    "description": new GameText("Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 40% chance for Tier 4, 30% chance for Tier 5, 20% for Tier 6, 7% for Tier 7, and 3% for Tier 8!"),
                    "cost": 330,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "RibbonBig9",
                    "name": new GameText("HIGH TIER RIBBON"),
                    "description": new GameText("Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 40% chance for Tier 7, 30% chance for Tier 8, 20% for Tier 9, 7% for Tier 10, and 3% for Tier 11!"),
                    "cost": 460,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER TIER RIBBON"),
                    "description": new GameText("Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 40% chance for Tier 10, 30% chance for Tier 11, 20% for Tier 12, 7% for Tier 13, and 3% for Tier 15!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP35",
                    "name": new GameText("SQUARE HYPER OBOL"),
                    "description": new GameText("Gives you a random Square Hyper Obol! The four equal possibilites are +10% DROP RATE, +5% ALL STAT, +12% DAMAGE, and +6% MULTIKILL PER TIER!"),
                    "cost": 575,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(24, <LimitedSpecialsPeriodModel>{
            "first": "O2.29",
            "last": "O2.30",
            "started": "2025-02-15",
            "ended": "2025-03-12",
            "builds": [
                "O2.29",
                "O2.29a",
                "O2.30"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentPendant33",
                    "name": new GameText("EMERALD BLING PENDANT"),
                    "description": new GameText("Whoever wears this pendant will get 3.00X more money from monsters! Max out that Upgrade Vault in... well, not no time, but in slightly less time!"),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentCape9",
                    "name": new GameText("GIANT VIOLET CAPE"),
                    "description": new GameText("Put this cape on, and you'll get 10% ALL STAT, 4 Weapon Power, and 10 Defence! Purple flower best flower!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentCape10",
                    "name": new GameText("GIANT STARFLOWER CAPE"),
                    "description": new GameText("Put this cape on, and you'll get +13% AFK GAINS, 6 Weapon Power, and 10 Defence! Don't listen to that purple noob flower, STARFLOWER BEST FLOWER!"),
                    "cost": 1450,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Timecandy6",
                    "name": new GameText("72 HOUR CANDY MAYBE"),
                    "description": new GameText("READ THIS BEFORE YOU BUY. This purchase has a 15% chance for the coveted 72 hr candy, and a 85% chance to just be a lame 1 hour candy. Ok you can stop reading now."),
                    "cost": 135,
                    "costIncrement": 0,
                    "maxPurchases": 50,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE CLASS SWAP"),
                    "description": new GameText("Gives 1 Elite Class Swap token. Use this to swap between elite classes of a certain category, like Blood Berserker to Divine Knight"),
                    "cost": 999,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER TIER RIBBON"),
                    "description": new GameText("Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 40% chance for Tier 10, 30% chance for Tier 11, 20% for Tier 12, 7% for Tier 13, and 3% for Tier 15!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Wait, how can this 5 star cardifier be here, when THAT 5 star cardifier is over THERE..? WAIT, WHY DOES THIS ONLY COST 1 GEM?? What has my shop become, how could I let this happen..."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(25, <LimitedSpecialsPeriodModel>{
            "first": "O2.31",
            "last": "O2.32",
            "started": "2025-03-12",
            "ended": "2025-03-21",
            "builds": [
                "O2.31",
                "O2.31a",
                "O2.32"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("FREE LANTERNS!! GET THEM NOW BEFORE THEYRE GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("FREE LANTERNS!! GET THEM NOW BEFORE THEYRE GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("FREE LANTERNS!! GET THEM NOW BEFORE THEYRE GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("FREE LANTERNS!! GET THEM NOW BEFORE THEYRE GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("FREE LANTERNS!! GET THEM NOW BEFORE THEYRE GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("FREE LANTERNS!! GET THEM NOW BEFORE THEYRE GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("FREE LANTERNS!! GET THEM NOW BEFORE THEYRE GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("FREE LANTERNS!! GET THEM NOW BEFORE THEYRE GONE!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(26, <LimitedSpecialsPeriodModel>{
            "first": "O2.34",
            "last": "O2.34d",
            "started": "2025-03-21",
            "ended": "2025-04-22",
            "builds": [
                "O2.34",
                "O2.34a",
                "O2.34b",
                "O2.34c",
                "O2.34d"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP38",
                    "name": new GameText("RUPIE SLUG"),
                    "description": new GameText("Each one gives you a 1.50x multiplier to all Rupies found in Cavern 10 of the Hole! If you HAVENT reached this, they give a 1.50x EXP Multi for your Explorer Villager!"),
                    "cost": 420,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "GemP44",
                    "name": new GameText("EQUINOX PENGUINS"),
                    "description": new GameText("They waddle around the Equinox Valley in World 3, each one giving a +10% total bonus to Equinox Bar Fill Rate!"),
                    "cost": 275,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM PENDANT"),
                    "description": new GameText("30% OFF NORMAL PRICE!!! This necklace equipment comes with a 1.30X Damage Multi bonus, and +20% Mob Respawn bonus!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC CAULDRON"),
                    "description": new GameText("Turns the 1st liquid cauldron DRAGONIC (or 2nd or 3rd or 4th if you already own dragonic cauldrons). These give 2x Liquid Capacity, and 1.3x liquid generation FOREVER!."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! You'll see where to use them by clicking on any diamond 4 star cards you own in Codex."),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP35",
                    "name": new GameText("SQUARE HYPER OBOL"),
                    "description": new GameText("99.8% OFF NORMAL PRICE!!! Gives you a random Square Hyper Obol! The four equal possibilites are +10% DROP RATE, +5% ALL STAT, +12% DAMAGE, and +6% MULTIKILL PER TIER!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("20% OFF NORMAL PRICE!! These unique Time Candies give up to 500 HOURS of AFK time! Click the item in game to see the chances..."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(27, <LimitedSpecialsPeriodModel>{
            "first": "O2.35",
            "last": "O2.36c",
            "started": "2025-04-22",
            "ended": "2025-05-29",
            "builds": [
                "O2.35",
                "O2.35a",
                "O2.35b",
                "O2.35c",
                "O2.36",
                "O2.36a",
                "O2.36b",
                "O2.36c"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats118",
                    "name": new GameText("WINDWALKER HOOD"),
                    "description": new GameText("Comes with a 1.25x Extra Dust multiplier, which will help upgrade The Compass while playing on your Windwalker!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest96",
                    "name": new GameText("AETHERMOONS"),
                    "description": new GameText("Gives you an Aethermoon, which gives 2 hours of Windwalker Dust when used! These restock every day."),
                    "cost": 160,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP39",
                    "name": new GameText("EXALTED STAMPS"),
                    "description": new GameText("Lets you turn a stamp of your choice into an Exalted Stamp! These gives 2.00x their bonus, or even up to 3.00x and beyond using your Windwalker's Compass!"),
                    "cost": 535,
                    "costIncrement": 0,
                    "maxPurchases": 7,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD 5 KILL RING"),
                    "description": new GameText("All kills in World 5 count for 1.30x for opening portals to the next map. Helps you get to World 6 faster! 30% Faster to be exact!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD 4 KILL RING"),
                    "description": new GameText("All kills in World 4 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster! 30% Faster to be exact!"),
                    "cost": 844,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER TIER RIBBON"),
                    "description": new GameText("Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 40% chance for Tier 10, 30% chance for Tier 11, 20% for Tier 12, 7% for Tier 13, and 3% for Tier 15!"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("25% OFF NORMAL PRICE!! These unique Time Candies give up to 500 HOURS of AFK time! Click the item in game to see the chances..."),
                    "cost": 295,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "Quest96",
                    "name": new GameText("FREEBIE"),
                    "description": new GameText("Did you really think I wouldn't have a freebie here for you? Remember, the new Windwalker class comes from the Beastmaster class, so go to Masterius in world 6 on your Beastmaster!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(28, <LimitedSpecialsPeriodModel>{
            "first": "O2.37",
            "last": "O2.37a",
            "started": "2025-05-29",
            "ended": "2025-06-07",
            "builds": [
                "O2.37",
                "O2.37a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP45",
                    "name": new GameText("LIFETIME TICKETS"),
                    "description": new GameText("Permanently gives you +1 daily entry to fight The Emperor boss in World 6! Also, increases the max number of attempts you can store by +6"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD 6 KILLS RING"),
                    "description": new GameText("All kills in World 6 count 1.30x more for opening portals to the next map. Helps you get to World 7 faster! Not that W7 that's out yet or anything..."),
                    "cost": 810,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemP46",
                    "name": new GameText("SINGLE ENTRY"),
                    "description": new GameText("Gives you 1 entry to fight The emperor boss in World 6!"),
                    "cost": 90,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 485,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "GemP13",
                    "name": new GameText("BIGGY ARCADE BALLS"),
                    "description": new GameText("500 arcade balls. These are 20% OFF normal price, go see for yourself in the Goods and Services section!"),
                    "cost": 990,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "GemP12",
                    "name": new GameText("FREE BALLS"),
                    "description": new GameText("100 arcade balls, for basically nothing! Free balls one might say!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "Timecandy6",
                    "name": new GameText("72 HOUR CANDY MAYBE"),
                    "description": new GameText("READ THIS BEFORE YOU BUY. This purchase has a 10% chance for the coveted 72 hr candy, and a 90% chance to just be a lame 4 hour candy. Ok you can stop reading now."),
                    "cost": 50,
                    "costIncrement": 0,
                    "maxPurchases": 100,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE CLASS SWAP"),
                    "description": new GameText("50% OFF!!! Gives 1 Elite Class Swap token. Use this to swap between elite classes of a certain class type, like swapping from Blood Berserker to Divine Knight."),
                    "cost": 325,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(29, <LimitedSpecialsPeriodModel>{
            "first": "O2.38",
            "last": "O2.38b",
            "started": "2025-06-07",
            "ended": "2025-06-23",
            "builds": [
                "O2.38",
                "O2.38a",
                "O2.38b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "ClassSwapC",
                    "name": new GameText("COMPLETE CLASS REDO"),
                    "description": new GameText("Sets you back to being a Level 1 Beginner. Nothing else resets. You can then redo the Class quests and become whatever you like. You aren't gonna see this again for a while."),
                    "cost": 999,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "GemP38",
                    "name": new GameText("RUPIE SLUG"),
                    "description": new GameText("Each one gives you a 1.50x multiplier to all Rupies found in Cavern 10 of the Hole! If you HAVENT reached this, they give a 1.50x EXP Multi for your Explorer Villager!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("30% OFF NORMAL PRICE! A time candy that gives a random amount of time! @ These candies give up to 500 hours of AFK time, but 24hr on avg, click on them in game to see full odds."),
                    "cost": 276,
                    "costIncrement": 0,
                    "maxPurchases": 40,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentPendant33",
                    "name": new GameText("EMERALD BLING PENDANT"),
                    "description": new GameText("This pendant gives the wearer 3.00X more money from monsters! Max out that Upgrade Vault super fast, like WOW that was fast type speed!"),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC CAULDRON"),
                    "description": new GameText("Turns the 1st liquid cauldron DRAGONIC (or 2nd or 3rd if you already own dragonic cauldrons). These give 2x Liquid Capacity, and 1.3x liquid generation."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentStatues30",
                    "name": new GameText("INSTA ONYX STATUE"),
                    "description": new GameText("Gives you 20000 of a random statue that you haven't gotten to Onyx yet. Buy these 1 at a time, and DROP them at the Statue Man's feet, no NOT deposit, before buying this again!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 20000
                },
                {
                    "slot": 7,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("60% OFF NORMAL PRICE! Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 190,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "CardPack7",
                    "name": new GameText("SPIRIT CARD PACK"),
                    "description": new GameText("50% OFF NORMAL PRICE! This is indeed the Card Pack you buy from the CARDS gemshop section, so go there for details."),
                    "cost": 360,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(30, <LimitedSpecialsPeriodModel>{
            "first": "O2.40",
            "last": "O2.40a",
            "started": "2025-06-23",
            "ended": "2025-07-06",
            "builds": [
                "O2.40",
                "O2.40a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats122",
                    "name": new GameText("ARCANIST CROWN"),
                    "description": new GameText("Comes with a +25% Extra Tachyon multiplier, which will help upgrade the Tesseract while playing on your Arcane Cultist!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest101",
                    "name": new GameText("ARCANE ROCK"),
                    "description": new GameText("Use this on your Arcane Cultist to instantly get 1hr of Tachyons. This item will restock every day."),
                    "cost": 195,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER TIER RIBBON"),
                    "description": new GameText("15% OFF NORMAL PRICE! Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 40% chance for Tier 10, 30% for T11, 20% for T12, 7% for T13, 3% for T15!"),
                    "cost": 495,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("40% OFF NORMAL PRICE! A mythical candy that gives a random amount of time! @ These candies can give up to 500 HOURS of AFK time, with an avg of 24hr."),
                    "cost": 237,
                    "costIncrement": 0,
                    "maxPurchases": 30,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "ClassSwapB",
                    "name": new GameText("ELITE CLASS SWAP"),
                    "description": new GameText("Gives 1 Elite Class Swap token. Use this to swap between elite classes of a certain category, like Blood Berserker to Divine Knight. Does NOT let you swap master class."),
                    "cost": 900,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP35",
                    "name": new GameText("SQUARE HYPER OBOL"),
                    "description": new GameText("Gives you a random Square Hyper Obol! The four equal possibilites are +10% DROP RATE, +5% ALL STAT, +12% DAMAGE, and +6% MULTIKILL PER TIER!"),
                    "cost": 575,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 475,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(31, <LimitedSpecialsPeriodModel>{
            "first": "O2.41",
            "last": "O2.41",
            "started": "2025-07-06",
            "ended": "2025-11-06",
            "builds": [
                "O2.41"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemP47",
                    "name": new GameText("COSMIC BALLS"),
                    "description": new GameText("Gives you 5 Cosmic Balls, which is exactly enough to DOUBLE any of any Maxed Out bonuses you have in the Arcade's Gold Ball Shop!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentPendant33",
                    "name": new GameText("EMERALD BLING PENDANT"),
                    "description": new GameText("Whoever wears this pendant will get 3.00X more money from monsters! Max out that Upgrade Vault in... well, not no time, but in slightly less time!"),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentHats112",
                    "name": new GameText("DEATHBRINGER HOOD"),
                    "description": new GameText("The hood of the reaper himself! Comes with a 1.25x Extra Bones multiplier, which will help upgrade the GRIMOIRE while playing on your Deathbringer!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats118",
                    "name": new GameText("WINDWALKER HOOD"),
                    "description": new GameText("Comes with a 1.25x Extra Dust multiplier, which will help upgrade The Compass while playing on your Windwalker!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("FREE!! FREEEE!!! Use this on a 4 star card to upgrade it to 5 stars! AND ITS FREE!!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentRingsChat3",
                    "name": new GameText("MONEY TALKS CHAT RING"),
                    "description": new GameText(""),
                    "cost": 2500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "GemP18",
                    "name": new GameText("DRAGONIC CAULDRON"),
                    "description": new GameText("Turns the 1st liquid cauldron DRAGONIC (2nd, 3rd, or 4th if you already own previous dragonic cauldrons). These give 2x Liquid Capacity, and 1.3x liquid generation."),
                    "cost": 969,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER TIER RIBBON"),
                    "description": new GameText("FREEEE!!! Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 40% chance for Tier 10, 30% for Tier 11, 20% for T12, 7% for T13, and 3% for Tier 15!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(32, <LimitedSpecialsPeriodModel>{
            "first": "1.00",
            "last": "1.01a",
            "started": "2025-11-06",
            "ended": "2025-11-23",
            "builds": [
                "1.00",
                "1.00a",
                "1.00b",
                "1.00c",
                "1.00d",
                "1.00e",
                "1.00f",
                "1.01",
                "1.01a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest108",
                    "name": new GameText("STAMINA BATTERY"),
                    "description": new GameText("Woah it's basically free! This fully refills the Spelunking Stamina for all your characters instantly! To any new players, this is a World 7 thing... so don't expect to use it soon!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest108",
                    "name": new GameText("STAMINA BATTERY"),
                    "description": new GameText("Woah it's not free this time! You may not believe me, but this refills the Spelunking Stamina for all your characters instantly."),
                    "cost": 125,
                    "costIncrement": 0,
                    "maxPurchases": 15,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentNametag12",
                    "name": new GameText("MEGAFEATHER NAMETAG"),
                    "description": new GameText("Equip this nametag to make your nameplate under your character look cooler! Also comes with a nifty 1.20x Damage Multi!"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING NAMETAG"),
                    "description": new GameText("Equip this nametag to make your nameplate under your character totally blinged out! Also comes with a decent +40% Drop Rate bonus!"),
                    "cost": 680,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Quest77",
                    "name": new GameText("HELPFUL POCKETWATCH"),
                    "description": new GameText("It's Free. You know why this is here..."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(33, <LimitedSpecialsPeriodModel>{
            "first": "1.02",
            "last": "1.02",
            "started": "2025-11-23",
            "ended": "2025-11-29",
            "builds": [
                "1.02"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentPendant6",
                    "name": new GameText("BLUBBERY ICECREAM"),
                    "description": new GameText("This pendant comes with a +8% AFK Gains Multiplier bonus, and strangely enough even has 1 upgrade slot..."),
                    "cost": 900,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("20% OFF NORMAL PRICE! A time candy that gives a super random amount of time! @ In fact, these candies can give up to 500 HOURS of AFK time!! But on average give 24 hrs."),
                    "cost": 315,
                    "costIncrement": 0,
                    "maxPurchases": 15,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "EquipmentStatues30",
                    "name": new GameText("INSTA ONYX STATUE"),
                    "description": new GameText("Gives you 20000 of a random statue that you haven't gotten to Onyx yet. Buy these 1 at a time, and DROP them at the Statue Man's feet, no NOT deposit, before buying this again!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 20000
                },
                {
                    "slot": 5,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER TIER RIBBON"),
                    "description": new GameText("15% OFF NORMAL PRICE! Gives a random ribbon for your Ribbon Shelf in World 4, buy this once to unlock it! 40% chance for Tier 10, 30% for Tier 11, 20% for T12, 7% for T13, 3% for T15"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD 6 KILLS RING"),
                    "description": new GameText("All kills in World 6 count 1.30x more for opening portals to the next map. Helps you get to World 7 faster!"),
                    "cost": 810,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats35",
                    "name": new GameText("DEMON HORNS"),
                    "description": new GameText("It used to be the most expensive item in the gemshop... it still is, but it used to be as well... NOTE:This item has no special stats, it's just cool."),
                    "cost": 3000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "GemP35",
                    "name": new GameText("SQUARE HYPER OBOL"),
                    "description": new GameText("FREEBIE!!! Gives you a random Square Hyper Obol! The four equal possibilites are +10% DROP RATE, +5% ALL STAT, +12% DAMAGE, and +6% MULTIKILL PER TIER!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(34, <LimitedSpecialsPeriodModel>{
            "first": "1.03",
            "last": "1.04c",
            "started": "2025-11-29",
            "ended": "2026-02-20",
            "builds": [
                "1.03",
                "1.03a",
                "1.03b",
                "1.03c",
                "1.04",
                "1.04a",
                "1.04b",
                "1.04c"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats40",
                    "name": new GameText("PARDONED TURKEY HAT"),
                    "description": new GameText("Gobble gobble gobble!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentHats55",
                    "name": new GameText("STEAM CAP"),
                    "description": new GameText("An old reward from 2021's Steam Launch of IdleOn! Comes with a massive +3% additive Class EXP bonus, long live PC gaming!"),
                    "cost": 199,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentHats75",
                    "name": new GameText("APPLE LAUNCH HAT"),
                    "description": new GameText("An old reward from 2022's iOS Launch of IdleOn! Comes with a meager +5% additive Class EXP bonus... but it's not nothin!"),
                    "cost": 199,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats81",
                    "name": new GameText("SIEGE CAPTAIN HAT"),
                    "description": new GameText("30% OFF! Argh, ye ain't no real pirate without no real pirate hat! Comes with a +10% additive Drop Rate bonus, to plunder your enemies with!"),
                    "cost": 550,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats82",
                    "name": new GameText("ELEMENTAL SORCERER HAT"),
                    "description": new GameText("30% OFF! You can't be a real sorcerer without a big wizard hat! Comes with a +5% All Stats bonus, so your STR AGI WIS LUK will be in good hands!"),
                    "cost": 550,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentHats112",
                    "name": new GameText("DEATHBRINGER HOOD"),
                    "description": new GameText("The hood of the reaper himself! Comes with a 1.25x Extra Bones multiplier, which will help upgrade the GRIMOIRE on your Deathbringer"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats118",
                    "name": new GameText("WINDWALKER HOOD"),
                    "description": new GameText("Comes with a 1.25x Extra Dust multiplier, which will help upgrade The Compass while playing on your Windwalker!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentHats122",
                    "name": new GameText("ARCANIST CROWN"),
                    "description": new GameText("Comes with a +25% Extra Tachyon multiplier, which will help upgrade the Tesseract while playing on your Arcane Cultist!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(35, <LimitedSpecialsPeriodModel>{
            "first": "1.05",
            "last": "1.05a",
            "started": "2026-02-20",
            "ended": "2026-02-26",
            "builds": [
                "1.05",
                "1.05a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest115",
                    "name": new GameText("RESEARCH PAPERS"),
                    "description": new GameText("FREEBIES RIGHT HERE! Use this to instantly get 2 hours of Research gains! That's EXP and Minehead currency! Dont forget, Toobus Goobus has new quests, he'll give you these too!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "GemP25",
                    "name": new GameText("RANDOM HYPER OBOL"),
                    "description": new GameText("Gives you a random Circle Hyper Obol! The four equal possibilites are +4% DROP RATE, +2% ALL STAT, +3% DAMAGE, and +2% MULTIKILL PER TIER!"),
                    "cost": 425,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD 6 KILLS RING"),
                    "description": new GameText("All kills in World 6 count 1.30x more for opening portals to the next map. Helps you get to World 7 faster!"),
                    "cost": 710,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM PENDANT"),
                    "description": new GameText("This necklace equipment comes with a 1.30X Damage Multi bonus, and +20% Mob Respawn bonus!"),
                    "cost": 870,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours of AFK time, but on average give 24 hrs."),
                    "cost": 275,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "Quest115",
                    "name": new GameText("RESEARCH PAPERS"),
                    "description": new GameText("Use this to instantly get 2 hours of Research gains! That's EXP and Minehead currency!"),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING NAMETAG"),
                    "description": new GameText("Equip this nametag to make your nameplate under your character totally blinged out! Also comes with a decent +40% Drop Rate bonus!"),
                    "cost": 1500,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(36, <LimitedSpecialsPeriodModel>{
            "first": "1.06",
            "last": "1.08",
            "started": "2026-02-26",
            "ended": "2026-03-17",
            "builds": [
                "1.06",
                "1.06a",
                "1.07",
                "1.08"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest40",
                    "name": new GameText("RESEARCH PAPERS"),
                    "description": new GameText("50 FREE CHOCO BOXES! That's right, this single purchase gives you FIFTY boxes! Good luck getting those new exclusive hats!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 50
                },
                {
                    "slot": 2,
                    "item": "EquipmentCape8",
                    "name": new GameText("GIANT ROSE CAPE"),
                    "description": new GameText("This cape equip gives you +7% AFK Gains when equipped! No, this wouldn't affect the new Research skill."),
                    "cost": 800,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentCape9",
                    "name": new GameText("GIANT VIOLET CAPE"),
                    "description": new GameText("This cape equip gives you +10% All Stats when equipped!"),
                    "cost": 800,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentNametag10",
                    "name": new GameText("3RD ANNI NAMETAG"),
                    "description": new GameText("This nametag gives +3% AFK Gains and +3% Drop Chance. No, this STILL wouldn't affect the new Research skill, quit askin' ya knob!"),
                    "cost": 1000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats46",
                    "name": new GameText("STRAWBERRY HAT"),
                    "description": new GameText("+1 Hat Rack multi, know what I mean?"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentHats103",
                    "name": new GameText("DAINTY BRIM HAT"),
                    "description": new GameText("+1 Hat Rack multi, know what I mean?"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentHats115",
                    "name": new GameText("CELEBRATE MANE HAT"),
                    "description": new GameText("+1 Hat Rack multi, know what I mean?"),
                    "cost": 390,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentNametag11",
                    "name": new GameText("NIGHTSHADE NAMETAG"),
                    "description": new GameText("This nametag gives +4% AFK Gains. Why no, this doesn't affect research, funny you should ask! Ahaha!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(37, <LimitedSpecialsPeriodModel>{
            "first": "1.09",
            "last": "1.09a",
            "started": "2026-03-17",
            "ended": "2026-03-29",
            "builds": [
                "1.09",
                "1.09a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest117",
                    "name": new GameText("EDIBLE COINS"),
                    "description": new GameText("50 FREE EDIBLE COINS! That's right, this single purchase gives you FIFTY coins! Good luck getting those new exclusive hats!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 50
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag12",
                    "name": new GameText("MEGAFEATHER NAMETAG"),
                    "description": new GameText("Equip this nametag to make your nameplate under your character look cooler! Also comes with a nifty 1.20x Damage Multi!"),
                    "cost": 850,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentNametag19",
                    "name": new GameText("AETHERMOON NAMETAG"),
                    "description": new GameText("A bundle exclusive nametag... in the gemshop? Well THATS gonna be expensive... It gives +80% AFK Gains btw."),
                    "cost": 4000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentNametag5",
                    "name": new GameText("SPRING FLOWERS NAMETAG"),
                    "description": new GameText("A nice humble nametag that gives a pitiful +15% Skill EXP, how quaint!"),
                    "cost": 490,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(38, <LimitedSpecialsPeriodModel>{
            "first": "1.10",
            "last": "1.13",
            "started": "2026-03-29",
            "ended": "2026-04-24",
            "builds": [
                "1.10",
                "1.11",
                "1.11a",
                "1.12",
                "1.12a",
                "1.13"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Fuelio",
                    "name": new GameText("SUSHI STATION FUEL"),
                    "description": new GameText("FREEBIE! Instantly gives 1 hour of FUEL for your Sushi Station in World 7! NOTE, this is NOT a usable item!!! You get the fuel immediately!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "Fuelio",
                    "name": new GameText("SUSHI STATION FUEL"),
                    "description": new GameText("Instantly gives 1 hour of FUEL for your Sushi Station in World 7! NOTE, this is NOT a usable item!!! You get the fuel immediately!"),
                    "cost": 75,
                    "costIncrement": 0,
                    "maxPurchases": 75,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "Timecandy6",
                    "name": new GameText("72 HOUR CANDY MAYBE"),
                    "description": new GameText("READ BEFORE YOU BUY. 25% chance for a 72 hr candy, 75% chance for a lame 12 hour candy. So no, 72hr is NOT guaranteed. Ok you can stop reading."),
                    "cost": 170,
                    "costIncrement": 0,
                    "maxPurchases": 40,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "Bucksio",
                    "name": new GameText("SUSHI STATION BUCKS"),
                    "description": new GameText("FREEBIE! Instantly gives 1 hour's worth of BUCKS for your Sushi Station in World 7! NOTE, this is NOT a usable item!!! You get the bucks immediately!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 12,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "Bucksio",
                    "name": new GameText("SUSHI STATION BUCKS"),
                    "description": new GameText("Instantly gives 1 hour's worth of BUCKS for your Sushi Station in World 7! NOTE, this is NOT a usable item!!! You get the buck immediately!"),
                    "cost": 90,
                    "costIncrement": 0,
                    "maxPurchases": 75,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(39, <LimitedSpecialsPeriodModel>{
            "first": "1.14",
            "last": "1.17b",
            "started": "2026-04-24",
            "ended": "2026-06-15",
            "builds": [
                "1.14",
                "1.14a",
                "1.15",
                "1.16",
                "1.17",
                "1.17a",
                "1.17b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("Gives you a Lantern usable item, use it to instantly get 2 hours of ALL cavern progress!!     (Except for skilling caverns, like Motherlode)"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("65% off normal price from the Oddities section! Remember, you can only use 12 of these per day while new caverns are released!"),
                    "cost": 56,
                    "costIncrement": 0,
                    "maxPurchases": 40,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("These are freebies too!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("These aint."),
                    "cost": 95,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(40, <LimitedSpecialsPeriodModel>{
            "first": "1.18",
            "last": "1.18c",
            "started": "2026-06-15",
            "ended": "2026-06-21",
            "builds": [
                "1.18",
                "1.18a",
                "1.18b",
                "1.18c"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemQ19",
                    "name": new GameText("6 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 5 star card to upgrade it to 6 stars! You get to choose which card gets upgraded, no randomness involved! Use these in Codex."),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("20% OFF! Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!"),
                    "cost": 400,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentNametag3",
                    "name": new GameText("BALLING NAMETAG"),
                    "description": new GameText("Equip this nametag to make your nameplate under your character totally blinged out! Also comes with a decent +40% Drop Rate bonus!"),
                    "cost": 750,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "Quest90",
                    "name": new GameText("2 HOUR LANTERN"),
                    "description": new GameText("Ahh fre lanterns yees lanterns here they are right here they're here!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentHats118",
                    "name": new GameText("WINDWALKER HOOD"),
                    "description": new GameText("Comes with a 1.25x Extra Dust multiplier, which will help upgrade The Compass while playing on your Windwalker!"),
                    "cost": 890,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "RibbonBig16",
                    "name": new GameText("LEGEND TIER RIBBON"),
                    "description": new GameText("Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 35% chance for Tier 13, 30% chance for Tier 14, 20% for Tier 15, 10% for Tier 16, and 5% for Tier 17!"),
                    "cost": 990,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "RibbonBig14",
                    "name": new GameText("SUPER TIER RIBBON"),
                    "description": new GameText("Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 40% chance for Tier 10, 30% chance for Tier 11, 20% for Tier 12, 7% for Tier 13, and 3% for Tier 15!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "Quest115",
                    "name": new GameText("RESEARCH PAPERS"),
                    "description": new GameText("50% OFF NORMAL PRICE! Use this to instantly get 2 hours of Research gains! Research EXP, Minehead currency, and Sushi currency!"),
                    "cost": 195,
                    "costIncrement": 0,
                    "maxPurchases": 50,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(41, <LimitedSpecialsPeriodModel>{
            "first": "1.19",
            "last": "1.19b",
            "started": "2026-06-21",
            "ended": "2026-08-25",
            "builds": [
                "1.19",
                "1.19a",
                "1.19b"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "InvStorageZ",
                    "name": new GameText("STORAGE CHEST"),
                    "description": new GameText("IMPORTANT: This is from a previous event, don't buy this if you already got it years ago! This gives 16 Storage Chest slots when used for the first time!"),
                    "cost": 2000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag8",
                    "name": new GameText("SUMMER SHOVEL NAMETAG"),
                    "description": new GameText("This nifty nametag gives 15% EXP from Mobs and +4% ALL STAT bonuses. It's humble in it's greatness!"),
                    "cost": 900,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Quest49",
                    "name": new GameText("SUMMER COOLER"),
                    "description": new GameText("FREEBIE! This will help you get that new Sun Hat... hopefully..."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 50
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats35",
                    "name": new GameText("DEMON HORNS"),
                    "description": new GameText("It used to be the most expensive item in the gemshop... well, it still is, but it used to be as well. Don't buy this for stats or you gon be big angy."),
                    "cost": 3000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemQ19",
                    "name": new GameText("6 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 5 star card to upgrade it to 6 stars! You get to choose which card gets upgraded, no randomness involved! Use these in Codex."),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentHats122",
                    "name": new GameText("ARCANIST CROWN"),
                    "description": new GameText("Comes with a +25% Extra Tachyon multiplier, which will help upgrade the Tesseract while playing on your Arcane Cultist!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentPendant31",
                    "name": new GameText("DEATHBLOSSOM PENDANT"),
                    "description": new GameText("This necklace equipment comes with a 1.30X Damage Multi bonus, and +20% Mob Respawn bonus!"),
                    "cost": 870,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(42, <LimitedSpecialsPeriodModel>{
            "first": "1.20",
            "last": "1.21",
            "started": "2026-08-25",
            "ended": "2026-09-18",
            "builds": [
                "1.20",
                "1.20a",
                "1.20b",
                "1.20c",
                "1.20d",
                "1.21"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "EquipmentHats140",
                    "name": new GameText("LEGION COMMANDER HAT"),
                    "description": new GameText("Comes with a small +3% Marble Drop Rate bonus, which will help your Royal Guardian!"),
                    "cost": 790,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "Timecandy9",
                    "name": new GameText("COSMIC TIME CANDY"),
                    "description": new GameText("A time candy that gives a random amount of time for a nonrandom cost of gems? How inexplicable! @ These candies give up to 500 hours of AFK time, but on average give 24 hrs."),
                    "cost": 395,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD 6 KILLS RING"),
                    "description": new GameText("All kills in World 6 count 1.30x more for opening portals to the next map. Helps you get to World 7 faster!"),
                    "cost": 810,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "RibbonBig16",
                    "name": new GameText("LEGEND TIER RIBBON"),
                    "description": new GameText("Gives you a random ribbon for your Ribbon Shelf, found at the Meals Menu in World 4! 35% chance for Tier 13, 30% chance for Tier 14, 20% for Tier 15, 10% for Tier 16, and 5% for Tier 17!"),
                    "cost": 990,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 5,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("TWO FREEBIES?!?! Use these on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "GemQ19",
                    "name": new GameText("6 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 5 star card to upgrade it to 6 stars! It works like 5 star cardifiers do, you get to choose which card gets upgraded, no randomness involved."),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP39",
                    "name": new GameText("EXALTED STAMPS"),
                    "description": new GameText("Lets you turn a stamp of your choice into an Exalted Stamp! These gives 2.00x their bonus, or even up to 3.00x and beyond using your Windwalker's Compass!"),
                    "cost": 1100,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(43, <LimitedSpecialsPeriodModel>{
            "first": "1.22",
            "last": "1.22",
            "started": "2026-09-18",
            "ended": "2026-10-16",
            "builds": [
                "1.22"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "GemQ20",
                    "name": new GameText("INSTA OPERATION"),
                    "description": new GameText("FREEBIE! Instantly gives you +1 operation attempt at the Jelly Operator minigame! Free surgery, what could go wrong?"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "GemQ20",
                    "name": new GameText("INSTA OPERATION"),
                    "description": new GameText("Instantly gives you +1 operation attempt at the Jelly Operator minigame! This one is priced more realistically for a healthcare themed purchase."),
                    "cost": 200,
                    "costIncrement": 20,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 3,
                    "item": "EquipmentPendant33",
                    "name": new GameText("EMERALD BLING PENDANT"),
                    "description": new GameText("Whoever wears this pendant will get 3.00X more money from monsters! Max out that Upgrade Vault in... well, not no time, but in slightly less time!"),
                    "cost": 1150,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats122",
                    "name": new GameText("ARCANIST CROWN"),
                    "description": new GameText("Comes with a +25% Extra Tachyon multiplier, which will help upgrade the Tesseract while playing on your Arcane Cultist!"),
                    "cost": 1250,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "GemQ18",
                    "name": new GameText("5 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 4 star card to upgrade it to 5 stars! It works like 4 star cardifiers do, you get to choose which card gets upgraded, no randomness involved!! Yippie!!!"),
                    "cost": 486,
                    "costIncrement": 0,
                    "maxPurchases": 10,
                    "quantity": 0
                },
                {
                    "slot": 6,
                    "item": "EquipmentKeychain11",
                    "name": new GameText("DROP RATE KEYCHAIN"),
                    "description": new GameText("This keychain comes with +25% Drop Rate bonus! This is the highest Drop Rate keychain possible!"),
                    "cost": 895,
                    "costIncrement": 0,
                    "maxPurchases": 4,
                    "quantity": 0
                },
                {
                    "slot": 7,
                    "item": "GemP44",
                    "name": new GameText("EQUINOX PENGUINS"),
                    "description": new GameText("They waddle around the Equinox Valley in World 3, each one giving a +10% total bonus to Equinox Bar Fill Rate!"),
                    "cost": 765,
                    "costIncrement": 0,
                    "maxPurchases": 3,
                    "quantity": 0
                },
                {
                    "slot": 8,
                    "item": "GemP35",
                    "name": new GameText("SQUARE HYPER OBOL"),
                    "description": new GameText("Gives you a random Square Hyper Obol! The four equal possibilites are +10% DROP RATE, +5% ALL STAT, +12% DAMAGE, and +6% MULTIKILL PER TIER!"),
                    "cost": 625,
                    "costIncrement": 0,
                    "maxPurchases": 8,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(44, <LimitedSpecialsPeriodModel>{
            "first": "1.23",
            "last": "1.23a",
            "started": "2026-10-16",
            "ended": "2026-10-21",
            "builds": [
                "1.23",
                "1.23b",
                "1.23a"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "Quest108",
                    "name": new GameText("STAMINA BATTERY"),
                    "description": new GameText("FREEBIES! GET YOUR FREEBIES HERE! I think they're AA, more maybe AAA, but who cares they're basically freeeeeee!!!!!"),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 2,
                    "quantity": 1
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag13",
                    "name": new GameText("TIMELESS NAMETAG"),
                    "description": new GameText("40% Damage Multi nametag! Great for the gallery and oh so very rare, good luck finding these elsewhere!"),
                    "cost": 2950,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "Quest115",
                    "name": new GameText("RESEARCH PAPERS"),
                    "description": new GameText("30% OFF NORMAL PRICE! Use these to instantly get 2 hours of Research gains! That includes research EXP, Minehead currency, and even Sushi Bucks!"),
                    "cost": 270,
                    "costIncrement": 0,
                    "maxPurchases": 50,
                    "quantity": 1
                },
                {
                    "slot": 4,
                    "item": "EquipmentHats35",
                    "name": new GameText("DIAMOND HORNS"),
                    "description": new GameText("It used to be the most expensive item in the gemshop... it still is, but it used to be as well... NOTE:This item has no special stats, it's just for looks."),
                    "cost": 3000,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 5,
                    "item": "EquipmentRings31",
                    "name": new GameText("WORLD 3 KILL RING"),
                    "description": new GameText("All kills in World 3 count for 1.30x for opening portals to the next map. Helps you get to World 4 faster!"),
                    "cost": 590,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 6,
                    "item": "EquipmentRings32",
                    "name": new GameText("WORLD 4 KILL RING"),
                    "description": new GameText("All kills in World 4 count for 1.30x for opening portals to the next map. Helps you get to World 5 faster!"),
                    "cost": 685,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 7,
                    "item": "EquipmentRings34",
                    "name": new GameText("WORLD 5 KILL RING"),
                    "description": new GameText("All kills in World 5 count for 1.30x for opening portals to the next map. Helps you get to World 6 faster!"),
                    "cost": 810,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                },
                {
                    "slot": 8,
                    "item": "EquipmentRings37",
                    "name": new GameText("WORLD 6 KILLS RING"),
                    "description": new GameText("All kills in World 6 count 1.30x more for opening portals to the next map. Helps you get to World 7 faster!"),
                    "cost": 925,
                    "costIncrement": 0,
                    "maxPurchases": 6,
                    "quantity": 1
                }
            ]
        }),
        new LimitedSpecialsPeriodBase(45, <LimitedSpecialsPeriodModel>{
            "first": "1.24",
            "last": "1.26",
            "started": "2026-10-21",
            "ended": undefined,
            "builds": [
                "1.24",
                "1.25",
                "1.26"
            ],
            "offers": [
                {
                    "slot": 1,
                    "item": "RibbonBig16",
                    "name": new GameText("LEGEND TIER RIBBON"),
                    "description": new GameText("30% OFF!!! Gives you a random ribbon for your Ribbon Shelf in World 4! 35% chance for Tier 13, 30% for Tier 14, 20% for Tier 15, 10% for Tier 16, and 5% for Tier 17!"),
                    "cost": 690,
                    "costIncrement": 0,
                    "maxPurchases": 20,
                    "quantity": 0
                },
                {
                    "slot": 2,
                    "item": "EquipmentNametag12",
                    "name": new GameText("MEGAFEATHER NAMETAG"),
                    "description": new GameText("Equip this nametag to make your nameplate under your character look cooler! Also comes with a nifty 1.20x Damage Multi!"),
                    "cost": 1900,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 1
                },
                {
                    "slot": 3,
                    "item": "GemQ19",
                    "name": new GameText("6 STAR CARDIFIER"),
                    "description": new GameText("FREEBIE!! Use this on a 5 star card to upgrade it to 6 stars! You get to choose which card gets upgraded, use in the Codex."),
                    "cost": 1,
                    "costIncrement": 0,
                    "maxPurchases": 1,
                    "quantity": 0
                },
                {
                    "slot": 4,
                    "item": "GemQ19",
                    "name": new GameText("6 STAR CARDIFIER"),
                    "description": new GameText("Use this on a 5 star card to upgrade it to 6 stars! You get to choose which card gets upgraded, no randomness involved! Use these in Codex."),
                    "cost": 880,
                    "costIncrement": 0,
                    "maxPurchases": 5,
                    "quantity": 0
                }
            ]
        })    
]
}
