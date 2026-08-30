import { CosmoUpgradeModel } from '../model/cosmoUpgradeModel';

export class CosmoUpgradeBase { constructor(public index: number, public data: CosmoUpgradeModel) { } }



export const initCosmoUpgradeRepo = () => {
    return [    
        new CosmoUpgradeBase(0, <CosmoUpgradeModel>{
            "group": 0,
            "index": 0,
            "bonusPerLevel": 25,
            "name": "Monumental Vibes",
            "description": "All of your Monument Bonuses are }x higher! 9 out of 10 monument enjoyers recommend this bonus!"
        }),
        new CosmoUpgradeBase(1, <CosmoUpgradeModel>{
            "group": 0,
            "index": 1,
            "bonusPerLevel": 1,
            "name": "String is Strung",
            "description": "Adds { more string to your harp, cluck it with pride! Err, pluck it. I'm not a chicken that was just a typo!!"
        }),
        new CosmoUpgradeBase(2, <CosmoUpgradeModel>{
            "group": 0,
            "index": 2,
            "bonusPerLevel": 30,
            "name": "Wishy Washy",
            "description": "+{% chance to get an additional Wish every day at the Lamp!"
        }),
        new CosmoUpgradeBase(3, <CosmoUpgradeModel>{
            "group": 0,
            "index": 3,
            "bonusPerLevel": 35,
            "name": "Rupies Everywhere",
            "description": "Increases the chance for jars to have multiple rupies by +{%"
        }),
        new CosmoUpgradeBase(4, <CosmoUpgradeModel>{
            "group": 0,
            "index": 4,
            "bonusPerLevel": 1,
            "name": "Profoun-tain",
            "description": "Each level gives +1 Max Coin Stack size, 1.25x all coins value, and 1.10x Marble rate for The Fountain cave!"
        }),
        new CosmoUpgradeBase(5, <CosmoUpgradeModel>{
            "group": 0,
            "index": 5,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(6, <CosmoUpgradeModel>{
            "group": 0,
            "index": 6,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(7, <CosmoUpgradeModel>{
            "group": 0,
            "index": 7,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(8, <CosmoUpgradeModel>{
            "group": 0,
            "index": 8,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(9, <CosmoUpgradeModel>{
            "group": 1,
            "index": 0,
            "bonusPerLevel": 30,
            "name": "Opal Enthusiasm",
            "description": "Every 10th opal invested in a villager boosts their own exp gain by +{%"
        }),
        new CosmoUpgradeBase(10, <CosmoUpgradeModel>{
            "group": 1,
            "index": 1,
            "bonusPerLevel": 1,
            "name": "Contented Creator",
            "description": "+{% villager exp gain per schematic created. @ Total Bonus: + %"
        }),
        new CosmoUpgradeBase(11, <CosmoUpgradeModel>{
            "group": 1,
            "index": 2,
            "bonusPerLevel": 10,
            "name": "Cosmo, Enhance!",
            "description": "You can now enhance conjuror bonuses! Also, uh, +{% villager exp gain, why not?"
        }),
        new CosmoUpgradeBase(12, <CosmoUpgradeModel>{
            "group": 1,
            "index": 3,
            "bonusPerLevel": 25,
            "name": "Lengthmeister",
            "description": "All measurement bonuses are }x higher! Inchredible! Meterrific! Footastic! Yards!!!!"
        }),
        new CosmoUpgradeBase(13, <CosmoUpgradeModel>{
            "group": 1,
            "index": 4,
            "bonusPerLevel": 20,
            "name": "Study All Nighter",
            "description": "+{% Study Rate for Bolaia!"
        }),
        new CosmoUpgradeBase(14, <CosmoUpgradeModel>{
            "group": 1,
            "index": 5,
            "bonusPerLevel": 2,
            "name": "Equal Spread",
            "description": "+{% villager exp per 5 opals invested in the villager with the LEAST opals! @ Total Bonus: +$%"
        }),
        new CosmoUpgradeBase(15, <CosmoUpgradeModel>{
            "group": 1,
            "index": 6,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Don't conjure this... it does nothing yet! Wait for future updates, where this bonus and more will be added!"
        }),
        new CosmoUpgradeBase(16, <CosmoUpgradeModel>{
            "group": 1,
            "index": 7,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(17, <CosmoUpgradeModel>{
            "group": 1,
            "index": 8,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(18, <CosmoUpgradeModel>{
            "group": 1,
            "index": 9,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(19, <CosmoUpgradeModel>{
            "group": 1,
            "index": 10,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(20, <CosmoUpgradeModel>{
            "group": 1,
            "index": 11,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(21, <CosmoUpgradeModel>{
            "group": 2,
            "index": 0,
            "bonusPerLevel": 1,
            "name": "Pocket Divinity",
            "description": "Get the link bonuses from this god: @ Y @ Z"
        }),
        new CosmoUpgradeBase(22, <CosmoUpgradeModel>{
            "group": 2,
            "index": 1,
            "bonusPerLevel": 2,
            "name": "Beeg Beeg Forge",
            "description": "Increase the forge capacity by {x"
        }),
        new CosmoUpgradeBase(23, <CosmoUpgradeModel>{
            "group": 2,
            "index": 2,
            "bonusPerLevel": 100,
            "name": "Resource Bursting",
            "description": "Increase the max Multi-Ore by {% but not just for ore... for ALL resources! Multi-fish, Multi-everything!"
        }),
        new CosmoUpgradeBase(24, <CosmoUpgradeModel>{
            "group": 2,
            "index": 3,
            "bonusPerLevel": 6,
            "name": "Voter Integrity",
            "description": "Get +{% Ballot Box bonus multiplier! This way you can be even MORE emotionally invested in the vote outcome!"
        }),
        new CosmoUpgradeBase(25, <CosmoUpgradeModel>{
            "group": 2,
            "index": 4,
            "bonusPerLevel": 75,
            "name": "Weapon Relevancy",
            "description": "The effect Weapon Power has on DMG is {% higher."
        }),
        new CosmoUpgradeBase(26, <CosmoUpgradeModel>{
            "group": 2,
            "index": 5,
            "bonusPerLevel": 12,
            "name": "Equinox Maxim",
            "description": "Increases the Equinox Bar Fill Rate by a multiplicative +{%"
        }),
        new CosmoUpgradeBase(27, <CosmoUpgradeModel>{
            "group": 2,
            "index": 6,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Don't conjure this... it does nothing yet! Wait for future updates, where this bonus and more will be added!"
        }),
        new CosmoUpgradeBase(28, <CosmoUpgradeModel>{
            "group": 2,
            "index": 7,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(29, <CosmoUpgradeModel>{
            "group": 2,
            "index": 8,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(30, <CosmoUpgradeModel>{
            "group": 2,
            "index": 9,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(31, <CosmoUpgradeModel>{
            "group": 2,
            "index": 10,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        }),
        new CosmoUpgradeBase(32, <CosmoUpgradeModel>{
            "group": 2,
            "index": 11,
            "bonusPerLevel": 10,
            "name": "Confused Bonus",
            "description": "Who am I to tell you what bonus I give?"
        })    
]
}
