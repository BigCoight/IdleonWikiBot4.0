import { EnemyNavModel } from '../model/enemyNavModel';

export class EnemyNavBase { constructor(public id: string, public data: EnemyNavModel) { } }



export const initEnemyNavRepo = () => {
    return [    
        new EnemyNavBase("mushG", <EnemyNavModel>{
            "internalName": "mushG",
            "prev": undefined,
            "next": "mushR",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Green Mushroom"
        }),
        new EnemyNavBase("mushR", <EnemyNavModel>{
            "internalName": "mushR",
            "prev": "mushG",
            "next": "frogG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Red Mushroom"
        }),
        new EnemyNavBase("frogG", <EnemyNavModel>{
            "internalName": "frogG",
            "prev": "mushR",
            "next": "beanG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Frog"
        }),
        new EnemyNavBase("beanG", <EnemyNavModel>{
            "internalName": "beanG",
            "prev": "frogG",
            "next": "slimeG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Bored Bean"
        }),
        new EnemyNavBase("slimeG", <EnemyNavModel>{
            "internalName": "slimeG",
            "prev": "beanG",
            "next": "snakeG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Slime"
        }),
        new EnemyNavBase("snakeG", <EnemyNavModel>{
            "internalName": "snakeG",
            "prev": "slimeG",
            "next": "carrotO",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Baby Boa"
        }),
        new EnemyNavBase("carrotO", <EnemyNavModel>{
            "internalName": "carrotO",
            "prev": "snakeG",
            "next": "goblinG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Carrotman"
        }),
        new EnemyNavBase("goblinG", <EnemyNavModel>{
            "internalName": "goblinG",
            "prev": "carrotO",
            "next": "plank",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Glublin"
        }),
        new EnemyNavBase("plank", <EnemyNavModel>{
            "internalName": "plank",
            "prev": "goblinG",
            "next": "frogBIG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Wode Board"
        }),
        new EnemyNavBase("frogBIG", <EnemyNavModel>{
            "internalName": "frogBIG",
            "prev": "plank",
            "next": "poopSmall",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Gigafrog"
        }),
        new EnemyNavBase("poopSmall", <EnemyNavModel>{
            "internalName": "poopSmall",
            "prev": "frogBIG",
            "next": "ratB",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Poop"
        }),
        new EnemyNavBase("ratB", <EnemyNavModel>{
            "internalName": "ratB",
            "prev": "poopSmall",
            "next": "branch",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Rat"
        }),
        new EnemyNavBase("branch", <EnemyNavModel>{
            "internalName": "branch",
            "prev": "ratB",
            "next": "acorn",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Walking Stick"
        }),
        new EnemyNavBase("acorn", <EnemyNavModel>{
            "internalName": "acorn",
            "prev": "branch",
            "next": "Crystal0",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Nutto"
        }),
        new EnemyNavBase("Crystal0", <EnemyNavModel>{
            "internalName": "Crystal0",
            "prev": "acorn",
            "next": "mushW",
            "hasCrystal": false,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Crystal Carrot"
        }),
        new EnemyNavBase("mushW", <EnemyNavModel>{
            "internalName": "mushW",
            "prev": "Crystal0",
            "next": undefined,
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": "Wood Mushroom"
        }),
        new EnemyNavBase("jarSand", <EnemyNavModel>{
            "internalName": "jarSand",
            "prev": undefined,
            "next": "mimicA",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Sandy Pot"
        }),
        new EnemyNavBase("mimicA", <EnemyNavModel>{
            "internalName": "mimicA",
            "prev": "jarSand",
            "next": "crabcake",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Mimic"
        }),
        new EnemyNavBase("crabcake", <EnemyNavModel>{
            "internalName": "crabcake",
            "prev": "mimicA",
            "next": "coconut",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Crabcake"
        }),
        new EnemyNavBase("coconut", <EnemyNavModel>{
            "internalName": "coconut",
            "prev": "crabcake",
            "next": "sandcastle",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Mafioso"
        }),
        new EnemyNavBase("sandcastle", <EnemyNavModel>{
            "internalName": "sandcastle",
            "prev": "coconut",
            "next": "pincermin",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Sand Castle"
        }),
        new EnemyNavBase("pincermin", <EnemyNavModel>{
            "internalName": "pincermin",
            "prev": "sandcastle",
            "next": "potato",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Pincermin"
        }),
        new EnemyNavBase("potato", <EnemyNavModel>{
            "internalName": "potato",
            "prev": "pincermin",
            "next": "steak",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Mashed Potato"
        }),
        new EnemyNavBase("steak", <EnemyNavModel>{
            "internalName": "steak",
            "prev": "potato",
            "next": "moonman",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Tyson"
        }),
        new EnemyNavBase("moonman", <EnemyNavModel>{
            "internalName": "moonman",
            "prev": "steak",
            "next": "sandgiant",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Moonmoon"
        }),
        new EnemyNavBase("sandgiant", <EnemyNavModel>{
            "internalName": "sandgiant",
            "prev": "moonman",
            "next": "snailZ",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Sand Giant"
        }),
        new EnemyNavBase("snailZ", <EnemyNavModel>{
            "internalName": "snailZ",
            "prev": "sandgiant",
            "next": "shovelR",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Snelbie"
        }),
        new EnemyNavBase("shovelR", <EnemyNavModel>{
            "internalName": "shovelR",
            "prev": "snailZ",
            "next": "Crystal1",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Dig Doug"
        }),
        new EnemyNavBase("Crystal1", <EnemyNavModel>{
            "internalName": "Crystal1",
            "prev": "shovelR",
            "next": "Bandit_Bob",
            "hasCrystal": false,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Crystal Crabal"
        }),
        new EnemyNavBase("Bandit_Bob", <EnemyNavModel>{
            "internalName": "Bandit_Bob",
            "prev": "Crystal1",
            "next": undefined,
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": "Bandit Bob"
        }),
        new EnemyNavBase("sheep", <EnemyNavModel>{
            "internalName": "sheep",
            "prev": undefined,
            "next": "flake",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Sheepie"
        }),
        new EnemyNavBase("flake", <EnemyNavModel>{
            "internalName": "flake",
            "prev": "sheep",
            "next": "stache",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Frost Flake"
        }),
        new EnemyNavBase("stache", <EnemyNavModel>{
            "internalName": "stache",
            "prev": "flake",
            "next": "bloque",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Sir Stache"
        }),
        new EnemyNavBase("bloque", <EnemyNavModel>{
            "internalName": "bloque",
            "prev": "stache",
            "next": "mamoth",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Bloque"
        }),
        new EnemyNavBase("mamoth", <EnemyNavModel>{
            "internalName": "mamoth",
            "prev": "bloque",
            "next": "snowball",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Mamooth"
        }),
        new EnemyNavBase("snowball", <EnemyNavModel>{
            "internalName": "snowball",
            "prev": "mamoth",
            "next": "penguin",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Snowman"
        }),
        new EnemyNavBase("penguin", <EnemyNavModel>{
            "internalName": "penguin",
            "prev": "snowball",
            "next": "thermostat",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Penguin"
        }),
        new EnemyNavBase("thermostat", <EnemyNavModel>{
            "internalName": "thermostat",
            "prev": "penguin",
            "next": "glass",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Thermister"
        }),
        new EnemyNavBase("glass", <EnemyNavModel>{
            "internalName": "glass",
            "prev": "thermostat",
            "next": "snakeB",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Quenchie"
        }),
        new EnemyNavBase("snakeB", <EnemyNavModel>{
            "internalName": "snakeB",
            "prev": "glass",
            "next": "speaker",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Cryosnake"
        }),
        new EnemyNavBase("speaker", <EnemyNavModel>{
            "internalName": "speaker",
            "prev": "snakeB",
            "next": "eye",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Bop Box"
        }),
        new EnemyNavBase("eye", <EnemyNavModel>{
            "internalName": "eye",
            "prev": "speaker",
            "next": "ram",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Neyeptune"
        }),
        new EnemyNavBase("ram", <EnemyNavModel>{
            "internalName": "ram",
            "prev": "eye",
            "next": "skele",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Dedotated Ram"
        }),
        new EnemyNavBase("skele", <EnemyNavModel>{
            "internalName": "skele",
            "prev": "ram",
            "next": "skele2",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Xylobone"
        }),
        new EnemyNavBase("skele2", <EnemyNavModel>{
            "internalName": "skele2",
            "prev": "skele",
            "next": "Crystal2",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Bloodbone"
        }),
        new EnemyNavBase("Crystal2", <EnemyNavModel>{
            "internalName": "Crystal2",
            "prev": "skele2",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": "Crystal Cattle"
        }),
        new EnemyNavBase("mushP", <EnemyNavModel>{
            "internalName": "mushP",
            "prev": undefined,
            "next": "w4a2",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Purp Mushroom"
        }),
        new EnemyNavBase("w4a2", <EnemyNavModel>{
            "internalName": "w4a2",
            "prev": "mushP",
            "next": "w4a3",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "TV"
        }),
        new EnemyNavBase("w4a3", <EnemyNavModel>{
            "internalName": "w4a3",
            "prev": "w4a2",
            "next": "demonP",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Donut"
        }),
        new EnemyNavBase("demonP", <EnemyNavModel>{
            "internalName": "demonP",
            "prev": "w4a3",
            "next": "w4b2",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Demon Genie"
        }),
        new EnemyNavBase("w4b2", <EnemyNavModel>{
            "internalName": "w4b2",
            "prev": "demonP",
            "next": "w4b1",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Soda Can"
        }),
        new EnemyNavBase("w4b1", <EnemyNavModel>{
            "internalName": "w4b1",
            "prev": "w4b2",
            "next": "w4b3",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Flying Worm"
        }),
        new EnemyNavBase("w4b3", <EnemyNavModel>{
            "internalName": "w4b3",
            "prev": "w4b1",
            "next": "w4b4",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Gelatinous Cuboid"
        }),
        new EnemyNavBase("w4b4", <EnemyNavModel>{
            "internalName": "w4b4",
            "prev": "w4b3",
            "next": "w4b5",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Choccie"
        }),
        new EnemyNavBase("w4b5", <EnemyNavModel>{
            "internalName": "w4b5",
            "prev": "w4b4",
            "next": "w4c1",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Biggole Wurm"
        }),
        new EnemyNavBase("w4c1", <EnemyNavModel>{
            "internalName": "w4c1",
            "prev": "w4b5",
            "next": "w4c2",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Clammie"
        }),
        new EnemyNavBase("w4c2", <EnemyNavModel>{
            "internalName": "w4c2",
            "prev": "w4c1",
            "next": "w4c3",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Octodar"
        }),
        new EnemyNavBase("w4c3", <EnemyNavModel>{
            "internalName": "w4c3",
            "prev": "w4c2",
            "next": "w4c4",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Flombeige"
        }),
        new EnemyNavBase("w4c4", <EnemyNavModel>{
            "internalName": "w4c4",
            "prev": "w4c3",
            "next": "Crystal3",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Stilted Seeker"
        }),
        new EnemyNavBase("Crystal3", <EnemyNavModel>{
            "internalName": "Crystal3",
            "prev": "w4c4",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": "Crystal Custard"
        }),
        new EnemyNavBase("w5a1", <EnemyNavModel>{
            "internalName": "w5a1",
            "prev": undefined,
            "next": "w5a2",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Suggma"
        }),
        new EnemyNavBase("w5a2", <EnemyNavModel>{
            "internalName": "w5a2",
            "prev": "w5a1",
            "next": "w5a3",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Maccie"
        }),
        new EnemyNavBase("w5a3", <EnemyNavModel>{
            "internalName": "w5a3",
            "prev": "w5a2",
            "next": "w5a4",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Mister Brightside"
        }),
        new EnemyNavBase("w5a4", <EnemyNavModel>{
            "internalName": "w5a4",
            "prev": "w5a3",
            "next": "w5a5",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Cheese Nub"
        }),
        new EnemyNavBase("w5a5", <EnemyNavModel>{
            "internalName": "w5a5",
            "prev": "w5a4",
            "next": "w5b1",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Stiltmole"
        }),
        new EnemyNavBase("w5b1", <EnemyNavModel>{
            "internalName": "w5b1",
            "prev": "w5a5",
            "next": "w5b2",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Molti"
        }),
        new EnemyNavBase("w5b2", <EnemyNavModel>{
            "internalName": "w5b2",
            "prev": "w5b1",
            "next": "w5b3",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Purgatory Stalker"
        }),
        new EnemyNavBase("w5b3", <EnemyNavModel>{
            "internalName": "w5b3",
            "prev": "w5b2",
            "next": "w5b4",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Citringe"
        }),
        new EnemyNavBase("w5b4", <EnemyNavModel>{
            "internalName": "w5b4",
            "prev": "w5b3",
            "next": "w5b5",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Lampar"
        }),
        new EnemyNavBase("w5b5", <EnemyNavModel>{
            "internalName": "w5b5",
            "prev": "w5b4",
            "next": "w5b6",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Fire Spirit"
        }),
        new EnemyNavBase("w5b6", <EnemyNavModel>{
            "internalName": "w5b6",
            "prev": "w5b5",
            "next": "w5c1",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Biggole Mole"
        }),
        new EnemyNavBase("w5c1", <EnemyNavModel>{
            "internalName": "w5c1",
            "prev": "w5b6",
            "next": "w5c2",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Crawler"
        }),
        new EnemyNavBase("w5c2", <EnemyNavModel>{
            "internalName": "w5c2",
            "prev": "w5c1",
            "next": "caveB",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Tremor Wurm"
        }),
        new EnemyNavBase("caveB", <EnemyNavModel>{
            "internalName": "caveB",
            "prev": "w5c2",
            "next": "caveC",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Gloomie Mushroom"
        }),
        new EnemyNavBase("caveC", <EnemyNavModel>{
            "internalName": "caveC",
            "prev": "caveB",
            "next": "caveD",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Ancient Golem"
        }),
        new EnemyNavBase("caveD", <EnemyNavModel>{
            "internalName": "caveD",
            "prev": "caveC",
            "next": "Crystal4",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Crystal Glunko"
        }),
        new EnemyNavBase("Crystal4", <EnemyNavModel>{
            "internalName": "Crystal4",
            "prev": "caveD",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": "Crystal Capybara"
        }),
        new EnemyNavBase("w6a1", <EnemyNavModel>{
            "internalName": "w6a1",
            "prev": undefined,
            "next": "w6a2",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Sprout Spirit"
        }),
        new EnemyNavBase("w6a2", <EnemyNavModel>{
            "internalName": "w6a2",
            "prev": "w6a1",
            "next": "w6a3",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Ricecake"
        }),
        new EnemyNavBase("w6a3", <EnemyNavModel>{
            "internalName": "w6a3",
            "prev": "w6a2",
            "next": "w6a4",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "River Spirit"
        }),
        new EnemyNavBase("w6a4", <EnemyNavModel>{
            "internalName": "w6a4",
            "prev": "w6a3",
            "next": "w6a5",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Baby Troll"
        }),
        new EnemyNavBase("w6a5", <EnemyNavModel>{
            "internalName": "w6a5",
            "prev": "w6a4",
            "next": "w6b1",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Woodlin Spirit"
        }),
        new EnemyNavBase("w6b1", <EnemyNavModel>{
            "internalName": "w6b1",
            "prev": "w6a5",
            "next": "w6b2",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Bamboo Spirit"
        }),
        new EnemyNavBase("w6b2", <EnemyNavModel>{
            "internalName": "w6b2",
            "prev": "w6b1",
            "next": "w6b3",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Lantern Spirit"
        }),
        new EnemyNavBase("w6b3", <EnemyNavModel>{
            "internalName": "w6b3",
            "prev": "w6b2",
            "next": "w6b4",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Mama Troll"
        }),
        new EnemyNavBase("w6b4", <EnemyNavModel>{
            "internalName": "w6b4",
            "prev": "w6b3",
            "next": "w6c1",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Leek Spirit"
        }),
        new EnemyNavBase("w6c1", <EnemyNavModel>{
            "internalName": "w6c1",
            "prev": "w6b4",
            "next": "w6c2",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Ceramic Spirit"
        }),
        new EnemyNavBase("w6c2", <EnemyNavModel>{
            "internalName": "w6c2",
            "prev": "w6c1",
            "next": "w6d1",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Skydoggie Spirit"
        }),
        new EnemyNavBase("w6d1", <EnemyNavModel>{
            "internalName": "w6d1",
            "prev": "w6c2",
            "next": "w6d2",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Royal Egg"
        }),
        new EnemyNavBase("w6d2", <EnemyNavModel>{
            "internalName": "w6d2",
            "prev": "w6d1",
            "next": "w6d3",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Minichief Spirit"
        }),
        new EnemyNavBase("w6d3", <EnemyNavModel>{
            "internalName": "w6d3",
            "prev": "w6d2",
            "next": "Crystal5",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Samurai Guardian"
        }),
        new EnemyNavBase("Crystal5", <EnemyNavModel>{
            "internalName": "Crystal5",
            "prev": "w6d3",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": "Crystal Candalight"
        }),
        new EnemyNavBase("w7a1", <EnemyNavModel>{
            "internalName": "w7a1",
            "prev": undefined,
            "next": "w7a2",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Equinox Broadbass"
        }),
        new EnemyNavBase("w7a2", <EnemyNavModel>{
            "internalName": "w7a2",
            "prev": "w7a1",
            "next": "w7a3",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Doodlefish"
        }),
        new EnemyNavBase("w7a3", <EnemyNavModel>{
            "internalName": "w7a3",
            "prev": "w7a2",
            "next": "w7a4",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Eamsy Earl"
        }),
        new EnemyNavBase("w7a4", <EnemyNavModel>{
            "internalName": "w7a4",
            "prev": "w7a3",
            "next": "w7a5",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Shellslug"
        }),
        new EnemyNavBase("w7a5", <EnemyNavModel>{
            "internalName": "w7a5",
            "prev": "w7a4",
            "next": "w7a6",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Balloonfish"
        }),
        new EnemyNavBase("w7a6", <EnemyNavModel>{
            "internalName": "w7a6",
            "prev": "w7a5",
            "next": "w7a7",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Noble Clam"
        }),
        new EnemyNavBase("w7a7", <EnemyNavModel>{
            "internalName": "w7a7",
            "prev": "w7a6",
            "next": "w7a8",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Litterfish"
        }),
        new EnemyNavBase("w7a8", <EnemyNavModel>{
            "internalName": "w7a8",
            "prev": "w7a7",
            "next": "w7a9",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Pufferblob"
        }),
        new EnemyNavBase("w7a9", <EnemyNavModel>{
            "internalName": "w7a9",
            "prev": "w7a8",
            "next": "w7a10",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Demonblub"
        }),
        new EnemyNavBase("w7a10", <EnemyNavModel>{
            "internalName": "w7a10",
            "prev": "w7a9",
            "next": "w7a11",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Spearfish"
        }),
        new EnemyNavBase("w7a11", <EnemyNavModel>{
            "internalName": "w7a11",
            "prev": "w7a10",
            "next": "w7a12",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Coralcave Crab"
        }),
        new EnemyNavBase("w7a12", <EnemyNavModel>{
            "internalName": "w7a12",
            "prev": "w7a11",
            "next": "w7b1",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Coralcave Guardian"
        }),
        new EnemyNavBase("w7b1", <EnemyNavModel>{
            "internalName": "w7b1",
            "prev": "w7a12",
            "next": "w7b2",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Trench Fish"
        }),
        new EnemyNavBase("w7b2", <EnemyNavModel>{
            "internalName": "w7b2",
            "prev": "w7b1",
            "next": "w7b3",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Boomy Mine"
        }),
        new EnemyNavBase("w7b3", <EnemyNavModel>{
            "internalName": "w7b3",
            "prev": "w7b2",
            "next": "w7b4",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Pirate Underling"
        }),
        new EnemyNavBase("w7b4", <EnemyNavModel>{
            "internalName": "w7b4",
            "prev": "w7b3",
            "next": "w7b5",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Eggroll"
        }),
        new EnemyNavBase("w7b5", <EnemyNavModel>{
            "internalName": "w7b5",
            "prev": "w7b4",
            "next": "w7b6",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Jellofish"
        }),
        new EnemyNavBase("w7b6", <EnemyNavModel>{
            "internalName": "w7b6",
            "prev": "w7b5",
            "next": "w7b7",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Kelpfish"
        }),
        new EnemyNavBase("w7b7", <EnemyNavModel>{
            "internalName": "w7b7",
            "prev": "w7b6",
            "next": "w7b8",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Mantaray"
        }),
        new EnemyNavBase("w7b8", <EnemyNavModel>{
            "internalName": "w7b8",
            "prev": "w7b7",
            "next": "w7b9",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Glowfish"
        }),
        new EnemyNavBase("w7b9", <EnemyNavModel>{
            "internalName": "w7b9",
            "prev": "w7b8",
            "next": "w7b10",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Ancientfish"
        }),
        new EnemyNavBase("w7b10", <EnemyNavModel>{
            "internalName": "w7b10",
            "prev": "w7b9",
            "next": "w7b11",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Magni Pufferfin"
        }),
        new EnemyNavBase("w7b11", <EnemyNavModel>{
            "internalName": "w7b11",
            "prev": "w7b10",
            "next": "w7b12",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Pirate Deckhand"
        }),
        new EnemyNavBase("w7b12", <EnemyNavModel>{
            "internalName": "w7b12",
            "prev": "w7b11",
            "next": "Crystal6",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Dreadnaught Captain"
        }),
        new EnemyNavBase("Crystal6", <EnemyNavModel>{
            "internalName": "Crystal6",
            "prev": "w7b12",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": "Crystal Cuttlefish"
        }),
        new EnemyNavBase("slimeB", <EnemyNavModel>{
            "internalName": "slimeB",
            "prev": undefined,
            "next": "babayaga",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Glunko The Massive"
        }),
        new EnemyNavBase("babayaga", <EnemyNavModel>{
            "internalName": "babayaga",
            "prev": "slimeB",
            "next": "poopBig",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Baba Yaga"
        }),
        new EnemyNavBase("poopBig", <EnemyNavModel>{
            "internalName": "poopBig",
            "prev": "babayaga",
            "next": "poopD",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Dr Defecaus"
        }),
        new EnemyNavBase("poopD", <EnemyNavModel>{
            "internalName": "poopD",
            "prev": "poopBig",
            "next": "wolfA",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Boop"
        }),
        new EnemyNavBase("wolfA", <EnemyNavModel>{
            "internalName": "wolfA",
            "prev": "poopD",
            "next": "wolfB",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Amarok"
        }),
        new EnemyNavBase("wolfB", <EnemyNavModel>{
            "internalName": "wolfB",
            "prev": "wolfA",
            "next": "wolfC",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Chaotic Amarok"
        }),
        new EnemyNavBase("wolfC", <EnemyNavModel>{
            "internalName": "wolfC",
            "prev": "wolfB",
            "next": "babaHour",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Radiant Amarok"
        }),
        new EnemyNavBase("babaHour", <EnemyNavModel>{
            "internalName": "babaHour",
            "prev": "wolfC",
            "next": "babaMummy",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Biggie Hours"
        }),
        new EnemyNavBase("babaMummy", <EnemyNavModel>{
            "internalName": "babaMummy",
            "prev": "babaHour",
            "next": "Boss2A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "King Doot"
        }),
        new EnemyNavBase("Boss2A", <EnemyNavModel>{
            "internalName": "Boss2A",
            "prev": "babaMummy",
            "next": "Boss2B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Efaunt"
        }),
        new EnemyNavBase("Boss2B", <EnemyNavModel>{
            "internalName": "Boss2B",
            "prev": "Boss2A",
            "next": "Boss2C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Chaotic Efaunt"
        }),
        new EnemyNavBase("Boss2C", <EnemyNavModel>{
            "internalName": "Boss2C",
            "prev": "Boss2B",
            "next": "mini3a",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Gilded Efaunt"
        }),
        new EnemyNavBase("mini3a", <EnemyNavModel>{
            "internalName": "mini3a",
            "prev": "Boss2C",
            "next": "Boss3A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Dilapidated Slush"
        }),
        new EnemyNavBase("Boss3A", <EnemyNavModel>{
            "internalName": "Boss3A",
            "prev": "mini3a",
            "next": "Boss3B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Chizoar"
        }),
        new EnemyNavBase("Boss3B", <EnemyNavModel>{
            "internalName": "Boss3B",
            "prev": "Boss3A",
            "next": "Boss3C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Chaotic Chizoar"
        }),
        new EnemyNavBase("Boss3C", <EnemyNavModel>{
            "internalName": "Boss3C",
            "prev": "Boss3B",
            "next": "mini4a",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Blighted Chizoar"
        }),
        new EnemyNavBase("mini4a", <EnemyNavModel>{
            "internalName": "mini4a",
            "prev": "Boss3C",
            "next": "Boss4A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Mutated Mush"
        }),
        new EnemyNavBase("Boss4A", <EnemyNavModel>{
            "internalName": "Boss4A",
            "prev": "mini4a",
            "next": "Boss4B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Massive Troll"
        }),
        new EnemyNavBase("Boss4B", <EnemyNavModel>{
            "internalName": "Boss4B",
            "prev": "Boss4A",
            "next": "Boss4C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Chaotic Troll"
        }),
        new EnemyNavBase("Boss4C", <EnemyNavModel>{
            "internalName": "Boss4C",
            "prev": "Boss4B",
            "next": "mini5a",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Blitzkrieg Troll"
        }),
        new EnemyNavBase("mini5a", <EnemyNavModel>{
            "internalName": "mini5a",
            "prev": "Boss4C",
            "next": "Boss5A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Domeo Magmus"
        }),
        new EnemyNavBase("Boss5A", <EnemyNavModel>{
            "internalName": "Boss5A",
            "prev": "mini5a",
            "next": "Boss5B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Kattlekruk"
        }),
        new EnemyNavBase("Boss5B", <EnemyNavModel>{
            "internalName": "Boss5B",
            "prev": "Boss5A",
            "next": "Boss5C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Chaotic Kattlekruk"
        }),
        new EnemyNavBase("Boss5C", <EnemyNavModel>{
            "internalName": "Boss5C",
            "prev": "Boss5B",
            "next": "mini6a",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Sacrilegious Kattlekruk"
        }),
        new EnemyNavBase("mini6a", <EnemyNavModel>{
            "internalName": "mini6a",
            "prev": "Boss5C",
            "next": "Boss6A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Demented Spiritlord"
        }),
        new EnemyNavBase("Boss6A", <EnemyNavModel>{
            "internalName": "Boss6A",
            "prev": "mini6a",
            "next": "Boss6B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Emperor"
        }),
        new EnemyNavBase("Boss6B", <EnemyNavModel>{
            "internalName": "Boss6B",
            "prev": "Boss6A",
            "next": "Boss6C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Chaotic Emperor"
        }),
        new EnemyNavBase("Boss6C", <EnemyNavModel>{
            "internalName": "Boss6C",
            "prev": "Boss6B",
            "next": "fm_rat",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Sovereign Emperor"
        }),
        new EnemyNavBase("fm_rat", <EnemyNavModel>{
            "internalName": "fm_rat",
            "prev": "Boss6C",
            "next": undefined,
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": "Verminous"
        })    
]
}
