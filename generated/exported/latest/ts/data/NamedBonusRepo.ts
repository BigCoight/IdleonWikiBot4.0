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
        })    
]
}
