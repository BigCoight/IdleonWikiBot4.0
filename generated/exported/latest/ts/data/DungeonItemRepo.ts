import { DungeonItemModel } from '../model/dungeonItemModel';

export class DungeonItemBase { constructor(public index: number, public data: DungeonItemModel) { } }



export const initDungeonItemRepo = () => {
    return [    
        new DungeonItemBase(0, <DungeonItemModel>{
            "name": "Helping Heart",
            "bonus": "maxHp",
            "increment": 0.2,
            "rarity": "Common",
            "description": "Increases your max HP by +{",
            "levelText": "Next Lv: +{ Max HP",
            "baseValue": 3,
            "maxLevel": 10
        }),
        new DungeonItemBase(1, <DungeonItemModel>{
            "name": "Rusty Blade",
            "bonus": "baseDmg2",
            "increment": 0.2,
            "rarity": "Common",
            "description": "Increases your base damage by +{",
            "levelText": "Next Lv: +{ Base DMG",
            "baseValue": 3,
            "maxLevel": 10
        }),
        new DungeonItemBase(2, <DungeonItemModel>{
            "name": "Mana Crystal",
            "bonus": "maxMp",
            "increment": 0.2,
            "rarity": "Common",
            "description": "Increases your max MP by +{",
            "levelText": "Next Lv: +{ Max MP",
            "baseValue": 2,
            "maxLevel": 10
        }),
        new DungeonItemBase(3, <DungeonItemModel>{
            "name": "Sandulls",
            "bonus": "MoveSpeed",
            "increment": 0.1,
            "rarity": "Common",
            "description": "Increases your Move Speed by +{%",
            "levelText": "Next Lv: +{% Move speed",
            "baseValue": 2.5,
            "maxLevel": 10
        }),
        new DungeonItemBase(4, <DungeonItemModel>{
            "name": "Pan Lid",
            "bonus": "BlockChance",
            "increment": 0.1,
            "rarity": "Common",
            "description": "Increases your Block Chance by +{%. I Guess pan lids are effective shields!",
            "levelText": "Next Lv: +{% Block chance",
            "baseValue": 3,
            "maxLevel": 10
        }),
        new DungeonItemBase(5, <DungeonItemModel>{
            "name": "Rabbit Paw",
            "bonus": "DropRarity",
            "increment": 0.2,
            "rarity": "Common",
            "description": "Increases your Drop Rate by +{%",
            "levelText": "Next Lv: +{% Drop rate",
            "baseValue": 5,
            "maxLevel": 8
        }),
        new DungeonItemBase(6, <DungeonItemModel>{
            "name": "Tax Ledger",
            "bonus": "monsterCash",
            "increment": 1,
            "rarity": "Common",
            "description": "Monsters drop +{% more Cash to spend at NPC shop.",
            "levelText": "Next Lv: +{% Cash dropped",
            "baseValue": 14,
            "maxLevel": 8
        }),
        new DungeonItemBase(7, <DungeonItemModel>{
            "name": "Big Ol Belly",
            "bonus": "foodEff",
            "increment": 1.5,
            "rarity": "Common",
            "description": "Food heals is +{% more effective, and immediately drops 2 food items!",
            "levelText": "Next Lv: +{% Food effect",
            "baseValue": 20,
            "maxLevel": 10
        }),
        new DungeonItemBase(8, <DungeonItemModel>{
            "name": "Decaf Latte",
            "bonus": "skillSpd",
            "increment": 2,
            "rarity": "Common",
            "description": "Skilling speed is +{% faster. Things like mining, fishing, and other skill actions.",
            "levelText": "Next Lv: +{% Skill speed",
            "baseValue": 25,
            "maxLevel": 8
        }),
        new DungeonItemBase(9, <DungeonItemModel>{
            "name": "Sharp Eye",
            "bonus": "critChance",
            "increment": 0.5,
            "rarity": "Common",
            "description": "Increases critical hit chance by +{%. Critical hits are epic!",
            "levelText": "Next Lv: +{% Crit chance",
            "baseValue": 3,
            "maxLevel": 6
        }),
        new DungeonItemBase(10, <DungeonItemModel>{
            "name": "Unbalanced Scale",
            "bonus": "sellPrice",
            "increment": 2,
            "rarity": "Common",
            "description": "All items you can sell are worth +{% more. Bruh, that's so money!",
            "levelText": "Next Lv: +{% sell price",
            "baseValue": 20,
            "maxLevel": 7
        }),
        new DungeonItemBase(11, <DungeonItemModel>{
            "name": "Sugar Rush",
            "bonus": "attackSpd",
            "increment": 1,
            "rarity": "Common",
            "description": "Increases regular attack speed by +{%. Pow pow pow!",
            "levelText": "Next Lv: +{% attack speed",
            "baseValue": 15,
            "maxLevel": 7
        }),
        new DungeonItemBase(12, <DungeonItemModel>{
            "name": "Handy Icepick",
            "bonus": "multiHit",
            "increment": 2,
            "rarity": "Common",
            "description": "Regular attacks have a +{% chance to hit an additional line of damage.",
            "levelText": "Next Lv: +{% extra hit chance",
            "baseValue": 25,
            "maxLevel": 8
        }),
        new DungeonItemBase(13, <DungeonItemModel>{
            "name": "Stardew Drop",
            "bonus": "fullMpDmg",
            "increment": 2,
            "rarity": "Common",
            "description": "Increase damage by +{% if MP is full. FULL, remember.",
            "levelText": "Next Lv: +{% damage boost",
            "baseValue": 50,
            "maxLevel": 10
        }),
        new DungeonItemBase(14, <DungeonItemModel>{
            "name": "Grey Grumblo",
            "bonus": "allGreyDmg",
            "increment": 2,
            "rarity": "Common",
            "description": "Increases damage by +{% if all RNG items you've selected are Grey Rarity",
            "levelText": "Next Lv: +{% damage boost",
            "baseValue": 40,
            "maxLevel": 10
        }),
        new DungeonItemBase(15, <DungeonItemModel>{
            "name": "Muscle Memory",
            "bonus": "skillingDmg",
            "increment": 0.02,
            "rarity": "Common",
            "description": "Each skilling action you perform increases damage by +{% up to +50%",
            "levelText": "Next Lv: +{% dmg per action",
            "baseValue": 0.5,
            "maxLevel": 10
        }),
        new DungeonItemBase(16, <DungeonItemModel>{
            "name": "Boss Skull",
            "bonus": "bossDmg",
            "increment": 3,
            "rarity": "Common",
            "description": "Increases boss damage by +{%",
            "levelText": "Next Lv: +{% Boss Damage",
            "baseValue": 20,
            "maxLevel": 8
        }),
        new DungeonItemBase(17, <DungeonItemModel>{
            "name": "Golden Dice",
            "bonus": "diceMoney",
            "increment": 5,
            "rarity": "Common",
            "description": "Gives you a chance to get an additional Loot Dice based on how much Cash you have at the end.",
            "levelText": "Next Lv: +{% extra dice chance based on Cash.",
            "baseValue": 10,
            "maxLevel": 5
        }),
        new DungeonItemBase(18, <DungeonItemModel>{
            "name": "Plump Dice",
            "bonus": "diceHP",
            "increment": 5,
            "rarity": "Common",
            "description": "Gives you a chance to get an additional Loot Dice based on how much HP you have at the end.",
            "levelText": "Next Lv: +{% extra dice chance based on HP.",
            "baseValue": 10,
            "maxLevel": 5
        }),
        new DungeonItemBase(19, <DungeonItemModel>{
            "name": "Recycler",
            "bonus": "nothing",
            "increment": 0.5,
            "rarity": "Common",
            "description": "Drops a new RNG item to pick up. {% chance to drop an additional RNG item.",
            "levelText": "Next Lv: +{% chance for extra item",
            "baseValue": 5,
            "maxLevel": 30
        }),
        new DungeonItemBase(20, <DungeonItemModel>{
            "name": "Sucker Punch",
            "bonus": "critDmg",
            "increment": 3,
            "rarity": "Uncommon",
            "description": "Increases Critical Damage by +{%",
            "levelText": "Next Lv: +{% Crit Dmg",
            "baseValue": 30,
            "maxLevel": 5
        }),
        new DungeonItemBase(21, <DungeonItemModel>{
            "name": "Thorny Rose",
            "bonus": "maxHp",
            "increment": 1,
            "rarity": "Uncommon",
            "description": "+{ Max HP, but take 6 damage. This can be lethal, watch out!",
            "levelText": "Next Lv: +{ max HP",
            "baseValue": 13,
            "maxLevel": 5
        }),
        new DungeonItemBase(22, <DungeonItemModel>{
            "name": "Battery",
            "bonus": "abilityCD",
            "increment": 1,
            "rarity": "Uncommon",
            "description": "Attack abilities cooldown +{% faster.",
            "levelText": "Next Lv: +{% cooldown reduction.",
            "baseValue": 25,
            "maxLevel": 5
        }),
        new DungeonItemBase(23, <DungeonItemModel>{
            "name": "Liars Craps",
            "bonus": "DRandHP",
            "increment": 1,
            "rarity": "Uncommon",
            "description": "+{% drop rate, -{% Max HP.",
            "levelText": "Next Lv: +{% DR, -{% Max HP",
            "baseValue": 15,
            "maxLevel": 5
        }),
        new DungeonItemBase(24, <DungeonItemModel>{
            "name": "Blood Vial",
            "bonus": "hpMissingDmg",
            "increment": 2,
            "rarity": "Uncommon",
            "description": "+2% Dmg every 1% HP missing, up to {%. Having more of this item only increases max cap.",
            "levelText": "Next Lv: +{% Max Cap",
            "baseValue": 30,
            "maxLevel": 5
        }),
        new DungeonItemBase(25, <DungeonItemModel>{
            "name": "Fashion Sense",
            "bonus": "rareEquips",
            "increment": 2,
            "rarity": "Uncommon",
            "description": "Equipment drops being of a higher rarity will happen +{% more often.",
            "levelText": "Next Lv: +{% rare equip chance",
            "baseValue": 25,
            "maxLevel": 8
        }),
        new DungeonItemBase(26, <DungeonItemModel>{
            "name": "Can of Varnish",
            "bonus": "baseDmgPLUS",
            "increment": 2,
            "rarity": "Uncommon",
            "description": "Rusty Blades gives +{% more base DMG. Also comes with 1 Rusty Blade, what a deal!",
            "levelText": "Next Lv: +{% higher dmg bonus from Rusty Blades",
            "baseValue": 30,
            "maxLevel": 6
        }),
        new DungeonItemBase(27, <DungeonItemModel>{
            "name": "Spare Change",
            "bonus": "cashFloor",
            "increment": 5,
            "rarity": "Uncommon",
            "description": "Every 30 seconds, if you're standing still, you'll notice some cash on the floor!",
            "levelText": "Next Lv: +{% Cash Found",
            "baseValue": 50,
            "maxLevel": 6
        }),
        new DungeonItemBase(28, <DungeonItemModel>{
            "name": "Sneaky Cap",
            "bonus": "sneakCR",
            "increment": 0.1,
            "rarity": "Uncommon",
            "description": "For every minute you go undamaged, +{% crit chance, up to +30%.",
            "levelText": "Next Lv: +{% crit chance per minute",
            "baseValue": 10,
            "maxLevel": 5
        }),
        new DungeonItemBase(29, <DungeonItemModel>{
            "name": "Ninja Smoke",
            "bonus": "invuln",
            "increment": 0.1,
            "rarity": "Uncommon",
            "description": "+{ sec of invincibility time whenever you get hit.",
            "levelText": "Next Lv: +{ seconds",
            "baseValue": 2,
            "maxLevel": 10
        }),
        new DungeonItemBase(30, <DungeonItemModel>{
            "name": "Tortoise Shell",
            "bonus": "blockStack",
            "increment": 0.2,
            "rarity": "Uncommon",
            "description": "Each time you get hit, +0.3% block chance, up to a max of +{%",
            "levelText": "Next Lv: +{% max cap",
            "baseValue": 6,
            "maxLevel": 5
        }),
        new DungeonItemBase(31, <DungeonItemModel>{
            "name": "Vampire Fangs",
            "bonus": "healKill",
            "increment": 2.5,
            "rarity": "Uncommon",
            "description": "Whenever you kill a monster, {% chance to heal +1 HP.",
            "levelText": "Next Lv: {% chance to heal on kill",
            "baseValue": 50,
            "maxLevel": 8
        }),
        new DungeonItemBase(32, <DungeonItemModel>{
            "name": "Dead Book",
            "bonus": "dmgCritSpdU",
            "increment": 0.05,
            "rarity": "Rare",
            "description": "+{% Dmg and Crit chance for each monster type you defeat, even before getting this.",
            "levelText": "Next Lv: +{% Dmg and Crit chance.",
            "baseValue": 0.6,
            "maxLevel": 5
        }),
        new DungeonItemBase(33, <DungeonItemModel>{
            "name": "Armadillo",
            "bonus": "hpDmgArma",
            "increment": 0.1,
            "rarity": "Rare",
            "description": "+{ base damage for every 10 Max HP you have. Also gives 2 Helping Hearts, because he loves u!",
            "levelText": "Next Lv: +{ Base DMG per 10 Max HP.",
            "baseValue": 3,
            "maxLevel": 5
        }),
        new DungeonItemBase(34, <DungeonItemModel>{
            "name": "Spiky Spine",
            "bonus": "retaliate",
            "increment": 5,
            "rarity": "Rare",
            "description": "Whenever you get hit, deal {% damage to that monster. If you block, deal a critical hit.",
            "levelText": "Next Lv: +{% retaliation dmg",
            "baseValue": 120,
            "maxLevel": 6
        }),
        new DungeonItemBase(35, <DungeonItemModel>{
            "name": "Single Cut",
            "bonus": "dmgTakenU",
            "increment": 0.2,
            "rarity": "Rare",
            "description": "Take 10 dmg, and gain +{% dmg. Also, 90% chance this item will drop on the floor again.",
            "levelText": "Next Lv: +{% damage.",
            "baseValue": 6,
            "maxLevel": 5
        }),
        new DungeonItemBase(36, <DungeonItemModel>{
            "name": "RNG Voucher",
            "bonus": "enhanceSellRNG",
            "increment": 1,
            "rarity": "Rare",
            "description": "Selling any enhancer has a {% chance to drop an RNG item of 1 choice.",
            "levelText": "Next Lv: +{% chance",
            "baseValue": 10,
            "maxLevel": 5
        }),
        new DungeonItemBase(37, <DungeonItemModel>{
            "name": "Prepaid Debit Card",
            "bonus": "_",
            "increment": 0.1,
            "rarity": "Rare",
            "description": "Auto purchases 4 of each equipment, free of charge. Also multiplies current cash by {x",
            "levelText": "Next Lv: {x Money Multiplier",
            "baseValue": 1.5,
            "maxLevel": 4
        }),
        new DungeonItemBase(38, <DungeonItemModel>{
            "name": "Super Soda",
            "bonus": "atkManaRegen",
            "increment": 0.2,
            "rarity": "Rare",
            "description": "Basic attack hits regen {% mana. Also comes with 1 sugar rush, so you can pop pop pop!",
            "levelText": "Next Lv: +{% mana regen.",
            "baseValue": 5,
            "maxLevel": 5
        }),
        new DungeonItemBase(39, <DungeonItemModel>{
            "name": "3 of a Kind",
            "bonus": "_",
            "increment": 0.6,
            "rarity": "Rare",
            "description": "For every RNG item you have 3 or more of, get +1 more of that item!",
            "levelText": "Next Lv: +{% chance for +2 more",
            "baseValue": 5,
            "maxLevel": 5
        }),
        new DungeonItemBase(40, <DungeonItemModel>{
            "name": "Angelite",
            "bonus": "reviveU",
            "increment": 1,
            "rarity": "Epic",
            "description": "If you die, use up this item and revive instantly without losing 2 RNG items. Also +{% drop Rate.",
            "levelText": "Next Lv: +{% drop rate.",
            "baseValue": 20,
            "maxLevel": 5
        }),
        new DungeonItemBase(41, <DungeonItemModel>{
            "name": "Genesis Sphere",
            "bonus": "greyGenesisU",
            "increment": 0.3,
            "rarity": "Epic",
            "description": "Choosing a Grey rarity RNG item has a {% chance to drop a new grey RNG item, up to 60%",
            "levelText": "Next Lv: +{% chance for genesis.",
            "baseValue": 18.5,
            "maxLevel": 5
        }),
        new DungeonItemBase(42, <DungeonItemModel>{
            "name": "Shattered Mirror",
            "bonus": "doubleAbility",
            "increment": 1,
            "rarity": "Epic",
            "description": "Whenever you cast an attack ability, {% chance to cast it again shorty after for no mana cost.",
            "levelText": "Next Lv: +{% recast chance",
            "baseValue": 25,
            "maxLevel": 5
        }),
        new DungeonItemBase(43, <DungeonItemModel>{
            "name": "Transmogrifier Box",
            "bonus": "Nothing",
            "increment": 1,
            "rarity": "Epic",
            "description": "Lose all Grey RNG items that you have just 1 of, and get a new one for each one you lost.",
            "levelText": "Next Lv: +{ more ZAP!",
            "baseValue": 1,
            "maxLevel": 5
        }),
        new DungeonItemBase(44, <DungeonItemModel>{
            "name": "Coin Flip",
            "bonus": "_",
            "increment": 5,
            "rarity": "Epic",
            "description": "Heads you get an Orange RNG item if you have none, tails you get 4 grey RNG items.",
            "levelText": "Next Lv: +{ flippy wippy boo.",
            "baseValue": 10,
            "maxLevel": 5
        }),
        new DungeonItemBase(45, <DungeonItemModel>{
            "name": "Horn of the Foal",
            "bonus": "critGodU",
            "increment": 15,
            "rarity": "Legendary",
            "description": "+15% Crit Chance, +{% Crit Dmg, and -60% max HP. Oh, and Non Crits deal no damage.",
            "levelText": "Next Lv: +{% crit dmg, all else equal.",
            "baseValue": 600,
            "maxLevel": 10
        }),
        new DungeonItemBase(46, <DungeonItemModel>{
            "name": "Stone of the Bulwark",
            "bonus": "defGodU",
            "increment": 10,
            "rarity": "Legendary",
            "description": "-85% attack speed and mana regen. +30% Block chance and +{% damage.",
            "levelText": "Next Lv: +{% damage, all else equal.",
            "baseValue": 500,
            "maxLevel": 10
        }),
        new DungeonItemBase(47, <DungeonItemModel>{
            "name": "Triad of Manafine",
            "bonus": "manaGodU",
            "increment": 0.1,
            "rarity": "Legendary",
            "description": "+100% Max Mana, +120% Atk cooldown spd. +{% Mana regen every hit, but no more passive regen.",
            "levelText": "Next Lv: +{% mana regen per hit.",
            "baseValue": 2,
            "maxLevel": 10
        })    
]
}
