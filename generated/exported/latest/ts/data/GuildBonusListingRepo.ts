import { GuildBonusListingModel } from '../model/guildBonusListingModel';
import { ScalingModel } from '../model/scalingModel';

export class GuildBonusListingBase { constructor(public index: number, public data: GuildBonusListingModel) { } }



export const initGuildBonusListingRepo = () => {
    return [    
        new GuildBonusListingBase(0, <GuildBonusListingModel>{
            "name": "Guild Gifts",
            "text": "+{% chance for an extra Guild Gift to be added to your...",
            "maxLevel": 100,
            "needs": undefined,
            "needsLevel": 0,
            "gpBaseCost": 10,
            "gpIncrease": 40,
            "requiredLevel": undefined,
            "scaling": {
                "func": "decay",
                "x1": 700,
                "x2": 100
            },
            "continued": "...Storage Chest every week.",
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(1, <GuildBonusListingModel>{
            "name": "Stat Runes",
            "text": "+{ Total All Stats",
            "maxLevel": 50,
            "needs": "Guild Gifts",
            "needsLevel": 2,
            "gpBaseCost": 20,
            "gpIncrease": 60,
            "requiredLevel": 2,
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(2, <GuildBonusListingModel>{
            "name": "Rucksack",
            "text": "+{% Total Carry Cap",
            "maxLevel": 50,
            "needs": "Stat Runes",
            "needsLevel": 4,
            "gpBaseCost": 20,
            "gpIncrease": 70,
            "requiredLevel": 4,
            "scaling": {
                "func": "decay",
                "x1": 70,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(3, <GuildBonusListingModel>{
            "name": "Power of Pow",
            "text": "+{ Weapon Power",
            "maxLevel": 50,
            "needs": "Rucksack",
            "needsLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "requiredLevel": 5,
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(4, <GuildBonusListingModel>{
            "name": "REM Fighting",
            "text": "+{% Fight AFK gain rate",
            "maxLevel": 50,
            "needs": "Power of Pow",
            "needsLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90,
            "requiredLevel": 8,
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(5, <GuildBonusListingModel>{
            "name": "Make or Break",
            "text": "+{% Production Rate in Town Skills",
            "maxLevel": 50,
            "needs": "REM Fighting",
            "needsLevel": 10,
            "gpBaseCost": 30,
            "gpIncrease": 100,
            "requiredLevel": 10,
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(6, <GuildBonusListingModel>{
            "name": "Multi Tool",
            "text": "+{% Total Skill Efficiency",
            "maxLevel": 50,
            "needs": "Rucksack",
            "needsLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "requiredLevel": 5,
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(7, <GuildBonusListingModel>{
            "name": "Sleepy Skiller",
            "text": "+{% Skill AFK gain rate",
            "maxLevel": 50,
            "needs": "Multi Tool",
            "needsLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90,
            "requiredLevel": 8,
            "scaling": {
                "func": "decay",
                "x1": 10,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(8, <GuildBonusListingModel>{
            "name": "Coin Supercharger",
            "text": "+{% Cash for each world you've reached",
            "maxLevel": 100,
            "needs": "Sleepy Skiller",
            "needsLevel": 5,
            "gpBaseCost": 30,
            "gpIncrease": 120,
            "requiredLevel": 5,
            "scaling": {
                "func": "decay",
                "x1": 20,
                "x2": 20
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(9, <GuildBonusListingModel>{
            "name": "Bonus GP for small guilds",
            "text": "+}% GP earned if your guild has ] members or less...",
            "maxLevel": 50,
            "needs": "Guild Gifts",
            "needsLevel": 2,
            "gpBaseCost": 10,
            "gpIncrease": 10,
            "requiredLevel": 2,
            "scaling": {
                "func": "decay",
                "x1": 200,
                "x2": 50
            },
            "continued": "...Upgrading this DECREASES the bonus % GP, but raises the Cap",
            "inverseOf": 100,
            "membersFrom": 10
        }),
        new GuildBonusListingBase(10, <GuildBonusListingModel>{
            "name": "Gold Charm",
            "text": "+{% Total Drop Rate",
            "maxLevel": 50,
            "needs": "Guild Gifts",
            "needsLevel": 2,
            "gpBaseCost": 20,
            "gpIncrease": 60,
            "requiredLevel": 2,
            "scaling": {
                "func": "decay",
                "x1": 40,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(11, <GuildBonusListingModel>{
            "name": "Star Dazzle",
            "text": "+{ Star Talent Points",
            "maxLevel": 50,
            "needs": "Gold Charm",
            "needsLevel": 4,
            "gpBaseCost": 20,
            "gpIncrease": 70,
            "requiredLevel": 4,
            "scaling": {
                "func": "decay",
                "x1": 120,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(12, <GuildBonusListingModel>{
            "name": "C2 Card Spotter",
            "text": "+{% Card Drop Rate",
            "maxLevel": 50,
            "needs": "Star Dazzle",
            "needsLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "requiredLevel": 5,
            "scaling": {
                "func": "decay",
                "x1": 60,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(13, <GuildBonusListingModel>{
            "name": "Bestone",
            "text": "+{% Stone Upgrade Success chance",
            "maxLevel": 50,
            "needs": "C2 Card Spotter",
            "needsLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90,
            "requiredLevel": 8,
            "scaling": {
                "func": "decay",
                "x1": 16,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(14, <GuildBonusListingModel>{
            "name": "Skilley Skillet",
            "text": "+{% Skill EXP for all skills",
            "maxLevel": 200,
            "needs": "Bestone",
            "needsLevel": 5,
            "gpBaseCost": 40,
            "gpIncrease": 150,
            "requiredLevel": 5,
            "scaling": {
                "func": "decay",
                "x1": 30,
                "x2": 120
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(15, <GuildBonusListingModel>{
            "name": "Craps",
            "text": "+{% chance to get an AFK Reroll",
            "maxLevel": 50,
            "needs": "Star Dazzle",
            "needsLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "requiredLevel": 5,
            "scaling": {
                "func": "decay",
                "x1": 28,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(16, <GuildBonusListingModel>{
            "name": "Anotha One",
            "text": "+{% chance for 2x EXP when claiming AFK",
            "maxLevel": 50,
            "needs": "Craps",
            "needsLevel": 8,
            "gpBaseCost": 30,
            "gpIncrease": 90,
            "requiredLevel": 8,
            "scaling": {
                "func": "decay",
                "x1": 26,
                "x2": 50
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusListingBase(17, <GuildBonusListingModel>{
            "name": "Wait A Minute",
            "text": "+{% Nothing Yet",
            "maxLevel": 0,
            "needs": "Anotha One",
            "needsLevel": 5,
            "gpBaseCost": 20,
            "gpIncrease": 80,
            "requiredLevel": 5,
            "scaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        })    
]
}
