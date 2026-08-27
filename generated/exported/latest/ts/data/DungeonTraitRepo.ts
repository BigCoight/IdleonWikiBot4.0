import { DungeonTraitSetModel } from '../model/dungeonTraitSetModel';

export class DungeonTraitSetBase { constructor(public index: number, public data: DungeonTraitSetModel) { } }



export const initDungeonTraitRepo = () => {
    return [    
        new DungeonTraitSetBase(0, <DungeonTraitSetModel>{
            "name": "Beginner Traits",
            "rank": 5,
            "traits": [
                "+5 Max HP",
                "+3 Base Damage",
                "+5 Max MP"
            ]
        }),
        new DungeonTraitSetBase(1, <DungeonTraitSetModel>{
            "name": "Kinda Cool Traits",
            "rank": 10,
            "traits": [
                "Start each dungeon run with 2 grey RNG items",
                "Start each dungeon run with 1 green RNG item",
                "50% to start each dungeon run with 1 blue RNG item"
            ]
        }),
        new DungeonTraitSetBase(2, <DungeonTraitSetModel>{
            "name": "Strategery Traits",
            "rank": 15,
            "traits": [
                "Each grey RNG item also gives +1% drop chance",
                "Each green RNG items also gives +1 base dmg",
                "Each Blue RNG item also gives +3 base mana",
                "Each purple RNG item also gives +5 base dmg"
            ]
        }),
        new DungeonTraitSetBase(3, <DungeonTraitSetModel>{
            "name": "Da Cred Traits",
            "rank": 20,
            "traits": [
                "Dungeon Credits drop +30% more often from mobs and bosses",
                "Dungeon Flurbos, the pink ones, drop +30% more often from mobs and bosses"
            ]
        }),
        new DungeonTraitSetBase(4, <DungeonTraitSetModel>{
            "name": "Drop Drip Traits",
            "rank": 25,
            "traits": [
                "Enhancers drop from mobs instead of equipment 25% more often",
                "Equipment drop from mobs instead of enhancers 25% more often",
                "Weapons drop instead of armor ~ jewelry 25% more often",
                "Armor ~ jewelry drop instead of weapons 25% more often"
            ]
        }),
        new DungeonTraitSetBase(5, <DungeonTraitSetModel>{
            "name": "Cash Money Traits",
            "rank": 30,
            "traits": [
                "Shop prices of Equipment scales up 30% slower",
                "Shop prices of enhancers scales up 40% slower",
                "Shop prices of RNG items scale up 15% slower"
            ]
        }),
        new DungeonTraitSetBase(6, <DungeonTraitSetModel>{
            "name": "ChOiIiCe Traits",
            "rank": 35,
            "traits": [
                "RNG items from shops sometimes have +1 choices",
                "RNG items from anywhere but shops sometimes have +1 choices",
                "Higher rarity RNG items, aka green or better, are 25% more likely"
            ]
        }),
        new DungeonTraitSetBase(7, <DungeonTraitSetModel>{
            "name": "Royale Traits",
            "rank": 40,
            "traits": [
                "100% chance to start each dungeon with 1 purple RNG item of 4 choices.",
                "Start each dungeon with 2 green, 2 grey, and 2 blue RNG item"
            ]
        }),
        new DungeonTraitSetBase(8, <DungeonTraitSetModel>{
            "name": "Endothelium Traits",
            "rank": 50,
            "traits": [
                "Max HP is 2, mobs deal 1 dmg, but you start with 5 Blue RNG items.",
                "Buying RNG items from shop gives 2 instead of 1, but only 40% of the time.",
                "Max MP is 1. Also +150% basic attack spd and start with 1 purple RNG item of 4 choices",
                "Each RNG item gives +1% Dungeon Credits (Other Endothelium Traits give this bonus too!)"
            ]
        })    
]
}
