import { NamedBonusModel } from '../model/namedBonusModel';

export class NamedBonusBase { constructor(public index: number, public data: NamedBonusModel) { } }



export const initNamedBonusRepo = () => {
    return [    
        new NamedBonusBase(0, <NamedBonusModel>{
            "key": "Have_ban_k",
            "name": "Alpha Omega Pack",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "2x Lumi/hr"
        }),
        new NamedBonusBase(1, <NamedBonusModel>{
            "key": "Have_ban_l",
            "name": "Imperial Power Pack",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "3x Lumi/hr"
        }),
        new NamedBonusBase(2, <NamedBonusModel>{
            "key": "Have_ban_m",
            "name": "Pack of Magnificence",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "3x Lumi/hr, +4 Black Stars, +1 Research Grid Shape and +1 World Class Gallery Slot"
        }),
        new NamedBonusBase(3, <NamedBonusModel>{
            "key": "PinkJellyBonus",
            "name": "Pink Jelly",
            "system": "Luminous Menagerie",
            "page": "Luminous Menagerie",
            "family": "World 7",
            "text": "+1% Lumi gains for each Pink Jelly bought with coins"
        }),
        new NamedBonusBase(4, <NamedBonusModel>{
            "key": "ConstBuildBONUSES:3",
            "name": "Menagerie Build 4",
            "system": "Luminous Menagerie",
            "page": "Luminous Menagerie",
            "family": "World 7",
            "text": "+3% Lumi gains for each level of the Menagerie's fourth build"
        }),
        new NamedBonusBase(5, <NamedBonusModel>{
            "key": "bun_v",
            "name": "Deathbringer Pack",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "+5 Ribbons every day"
        }),
        new NamedBonusBase(6, <NamedBonusModel>{
            "key": "ban_f",
            "name": "Paradise Pack",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "+5 Ribbons every day"
        }),
        new NamedBonusBase(7, <NamedBonusModel>{
            "key": "ban_a",
            "name": "5th Birthday Bundle",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "All daily ribbons earned are +1 rank higher"
        }),
        new NamedBonusBase(8, <NamedBonusModel>{
            "key": "ArcMultBon",
            "name": "Arcane Crystal Bonus",
            "system": "Arcane Cultist",
            "page": "Arcane Cultist",
            "family": "Account",
            "text": "The current map's Arcane Crystal multiplier, which grows with the kills on that map"
        }),
        new NamedBonusBase(9, <NamedBonusModel>{
            "key": "CelestialSkullBonus:0",
            "name": "Celestial Skulls (Class EXP)",
            "system": "Deathnote",
            "page": "Deathnote",
            "family": "World 3",
            "text": "+5% Class EXP multiplier for each Celestial Skull"
        }),
        new NamedBonusBase(10, <NamedBonusModel>{
            "key": "CelestialSkullBonus:1",
            "name": "Celestial Skulls (Drop Rarity)",
            "system": "Deathnote",
            "page": "Deathnote",
            "family": "World 3",
            "text": "+1% Drop Rarity multiplier for each Celestial Skull past 19"
        }),
        new NamedBonusBase(11, <NamedBonusModel>{
            "key": "CelestialSkullBonus:2",
            "name": "Celestial Skulls (Research EXP)",
            "system": "Deathnote",
            "page": "Deathnote",
            "family": "World 3",
            "text": "+3% Research EXP multiplier for each Celestial Skull past 39"
        }),
        new NamedBonusBase(12, <NamedBonusModel>{
            "key": "CelestialSkulls:670",
            "name": "Celestial Skulls (Multikill Tier)",
            "system": "Deathnote",
            "page": "Deathnote",
            "family": "World 3",
            "text": "+1 max Multikill damage tier for each Celestial Skull"
        }),
        new NamedBonusBase(13, <NamedBonusModel>{
            "key": "bun_p",
            "name": "Island Explorer Pack",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "+30 Bottles on Bottle Island and 1.2x Drop Rate"
        }),
        new NamedBonusBase(14, <NamedBonusModel>{
            "key": "bun_u",
            "name": "Ancient Echoes Pack",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "+30% AFK Gains and 1.5x Villager EXP"
        }),
        new NamedBonusBase(15, <NamedBonusModel>{
            "key": "Omar_Da_Ogar1",
            "name": "Helping Omar",
            "system": "Quests",
            "page": "Omar Da Ogar",
            "family": "World 2",
            "text": "+10 Bottle Island bottles"
        }),
        new NamedBonusBase(16, <NamedBonusModel>{
            "key": "Omar_Da_Ogar2",
            "name": "Helping Omar Again",
            "system": "Quests",
            "page": "Omar Da Ogar",
            "family": "World 2",
            "text": "+10 Bottle Island bottles"
        }),
        new NamedBonusBase(17, <NamedBonusModel>{
            "key": "Omar_Da_Ogar3",
            "name": "Helping Omar A 3rd Time",
            "system": "Quests",
            "page": "Omar Da Ogar",
            "family": "World 2",
            "text": "+10 Bottle Island bottles"
        }),
        new NamedBonusBase(18, <NamedBonusModel>{
            "key": "Omar_Da_Ogar4",
            "name": "Helping Omar Some More",
            "system": "Quests",
            "page": "Omar Da Ogar",
            "family": "World 2",
            "text": "+10 Bottle Island bottles"
        }),
        new NamedBonusBase(19, <NamedBonusModel>{
            "key": "Omar_Da_Ogar5",
            "name": "Helping Omar Yet Again Deja Vu",
            "system": "Quests",
            "page": "Omar Da Ogar",
            "family": "World 2",
            "text": "+10 Bottle Island bottles"
        }),
        new NamedBonusBase(20, <NamedBonusModel>{
            "key": "Omar_Da_Ogar6",
            "name": "Helping Omar For the Final Time",
            "system": "Quests",
            "page": "Omar Da Ogar",
            "family": "World 2",
            "text": "+10 Bottle Island bottles"
        }),
        new NamedBonusBase(21, <NamedBonusModel>{
            "key": "Have_bon_f",
            "name": "Eternal Hunter Pack",
            "system": "Gem Shop",
            "page": "Gem Shop",
            "family": "Account",
            "text": "+8 Inventory Slots and +32 Filter Slots"
        })    
]
}
