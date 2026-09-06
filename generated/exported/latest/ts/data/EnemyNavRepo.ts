import { EnemyNavModel } from '../model/enemyNavModel';
import { GameText } from '../model/gameText';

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
            "displayName": new GameText("Green_Mushroom")
        }),
        new EnemyNavBase("mushR", <EnemyNavModel>{
            "internalName": "mushR",
            "prev": "mushG",
            "next": "frogG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Red_Mushroom")
        }),
        new EnemyNavBase("frogG", <EnemyNavModel>{
            "internalName": "frogG",
            "prev": "mushR",
            "next": "beanG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Frog")
        }),
        new EnemyNavBase("beanG", <EnemyNavModel>{
            "internalName": "beanG",
            "prev": "frogG",
            "next": "slimeG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Bored_Bean")
        }),
        new EnemyNavBase("slimeG", <EnemyNavModel>{
            "internalName": "slimeG",
            "prev": "beanG",
            "next": "snakeG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Slime")
        }),
        new EnemyNavBase("snakeG", <EnemyNavModel>{
            "internalName": "snakeG",
            "prev": "slimeG",
            "next": "carrotO",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Baby_Boa")
        }),
        new EnemyNavBase("carrotO", <EnemyNavModel>{
            "internalName": "carrotO",
            "prev": "snakeG",
            "next": "goblinG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Carrotman")
        }),
        new EnemyNavBase("goblinG", <EnemyNavModel>{
            "internalName": "goblinG",
            "prev": "carrotO",
            "next": "plank",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Glublin")
        }),
        new EnemyNavBase("plank", <EnemyNavModel>{
            "internalName": "plank",
            "prev": "goblinG",
            "next": "frogBIG",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Wode_Board")
        }),
        new EnemyNavBase("frogBIG", <EnemyNavModel>{
            "internalName": "frogBIG",
            "prev": "plank",
            "next": "poopSmall",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Gigafrog")
        }),
        new EnemyNavBase("poopSmall", <EnemyNavModel>{
            "internalName": "poopSmall",
            "prev": "frogBIG",
            "next": "ratB",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Poop")
        }),
        new EnemyNavBase("ratB", <EnemyNavModel>{
            "internalName": "ratB",
            "prev": "poopSmall",
            "next": "branch",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Rat")
        }),
        new EnemyNavBase("branch", <EnemyNavModel>{
            "internalName": "branch",
            "prev": "ratB",
            "next": "acorn",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Walking_Stick")
        }),
        new EnemyNavBase("acorn", <EnemyNavModel>{
            "internalName": "acorn",
            "prev": "branch",
            "next": "Crystal0",
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Nutto")
        }),
        new EnemyNavBase("Crystal0", <EnemyNavModel>{
            "internalName": "Crystal0",
            "prev": "acorn",
            "next": "mushW",
            "hasCrystal": false,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Crystal_Carrot")
        }),
        new EnemyNavBase("mushW", <EnemyNavModel>{
            "internalName": "mushW",
            "prev": "Crystal0",
            "next": undefined,
            "hasCrystal": true,
            "crystalName": "Crystal0",
            "hasCard": true,
            "displayName": new GameText("Wood_Mushroom")
        }),
        new EnemyNavBase("jarSand", <EnemyNavModel>{
            "internalName": "jarSand",
            "prev": undefined,
            "next": "mimicA",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Sandy_Pot")
        }),
        new EnemyNavBase("mimicA", <EnemyNavModel>{
            "internalName": "mimicA",
            "prev": "jarSand",
            "next": "crabcake",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Mimic")
        }),
        new EnemyNavBase("crabcake", <EnemyNavModel>{
            "internalName": "crabcake",
            "prev": "mimicA",
            "next": "coconut",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Crabcake")
        }),
        new EnemyNavBase("coconut", <EnemyNavModel>{
            "internalName": "coconut",
            "prev": "crabcake",
            "next": "sandcastle",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Mafioso")
        }),
        new EnemyNavBase("sandcastle", <EnemyNavModel>{
            "internalName": "sandcastle",
            "prev": "coconut",
            "next": "pincermin",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Sand_Castle")
        }),
        new EnemyNavBase("pincermin", <EnemyNavModel>{
            "internalName": "pincermin",
            "prev": "sandcastle",
            "next": "potato",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Pincermin")
        }),
        new EnemyNavBase("potato", <EnemyNavModel>{
            "internalName": "potato",
            "prev": "pincermin",
            "next": "steak",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Mashed_Potato")
        }),
        new EnemyNavBase("steak", <EnemyNavModel>{
            "internalName": "steak",
            "prev": "potato",
            "next": "moonman",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Tyson")
        }),
        new EnemyNavBase("moonman", <EnemyNavModel>{
            "internalName": "moonman",
            "prev": "steak",
            "next": "sandgiant",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Moonmoon")
        }),
        new EnemyNavBase("sandgiant", <EnemyNavModel>{
            "internalName": "sandgiant",
            "prev": "moonman",
            "next": "snailZ",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Sand_Giant")
        }),
        new EnemyNavBase("snailZ", <EnemyNavModel>{
            "internalName": "snailZ",
            "prev": "sandgiant",
            "next": "shovelR",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Snelbie")
        }),
        new EnemyNavBase("shovelR", <EnemyNavModel>{
            "internalName": "shovelR",
            "prev": "snailZ",
            "next": "Crystal1",
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Dig_Doug")
        }),
        new EnemyNavBase("Crystal1", <EnemyNavModel>{
            "internalName": "Crystal1",
            "prev": "shovelR",
            "next": "Bandit_Bob",
            "hasCrystal": false,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Crystal_Crabal")
        }),
        new EnemyNavBase("Bandit_Bob", <EnemyNavModel>{
            "internalName": "Bandit_Bob",
            "prev": "Crystal1",
            "next": undefined,
            "hasCrystal": true,
            "crystalName": "Crystal1",
            "hasCard": true,
            "displayName": new GameText("Bandit_Bob")
        }),
        new EnemyNavBase("sheep", <EnemyNavModel>{
            "internalName": "sheep",
            "prev": undefined,
            "next": "flake",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Sheepie")
        }),
        new EnemyNavBase("flake", <EnemyNavModel>{
            "internalName": "flake",
            "prev": "sheep",
            "next": "stache",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Frost_Flake")
        }),
        new EnemyNavBase("stache", <EnemyNavModel>{
            "internalName": "stache",
            "prev": "flake",
            "next": "bloque",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Sir_Stache")
        }),
        new EnemyNavBase("bloque", <EnemyNavModel>{
            "internalName": "bloque",
            "prev": "stache",
            "next": "mamoth",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Bloque")
        }),
        new EnemyNavBase("mamoth", <EnemyNavModel>{
            "internalName": "mamoth",
            "prev": "bloque",
            "next": "snowball",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Mamooth")
        }),
        new EnemyNavBase("snowball", <EnemyNavModel>{
            "internalName": "snowball",
            "prev": "mamoth",
            "next": "penguin",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Snowman")
        }),
        new EnemyNavBase("penguin", <EnemyNavModel>{
            "internalName": "penguin",
            "prev": "snowball",
            "next": "thermostat",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Penguin")
        }),
        new EnemyNavBase("thermostat", <EnemyNavModel>{
            "internalName": "thermostat",
            "prev": "penguin",
            "next": "glass",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Thermister")
        }),
        new EnemyNavBase("glass", <EnemyNavModel>{
            "internalName": "glass",
            "prev": "thermostat",
            "next": "snakeB",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Quenchie")
        }),
        new EnemyNavBase("snakeB", <EnemyNavModel>{
            "internalName": "snakeB",
            "prev": "glass",
            "next": "speaker",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Cryosnake")
        }),
        new EnemyNavBase("speaker", <EnemyNavModel>{
            "internalName": "speaker",
            "prev": "snakeB",
            "next": "eye",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Bop_Box")
        }),
        new EnemyNavBase("eye", <EnemyNavModel>{
            "internalName": "eye",
            "prev": "speaker",
            "next": "ram",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Neyeptune")
        }),
        new EnemyNavBase("ram", <EnemyNavModel>{
            "internalName": "ram",
            "prev": "eye",
            "next": "skele",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Dedotated_Ram")
        }),
        new EnemyNavBase("skele", <EnemyNavModel>{
            "internalName": "skele",
            "prev": "ram",
            "next": "skele2",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Xylobone")
        }),
        new EnemyNavBase("skele2", <EnemyNavModel>{
            "internalName": "skele2",
            "prev": "skele",
            "next": "Crystal2",
            "hasCrystal": true,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Bloodbone")
        }),
        new EnemyNavBase("Crystal2", <EnemyNavModel>{
            "internalName": "Crystal2",
            "prev": "skele2",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal2",
            "hasCard": true,
            "displayName": new GameText("Crystal_Cattle")
        }),
        new EnemyNavBase("mushP", <EnemyNavModel>{
            "internalName": "mushP",
            "prev": undefined,
            "next": "w4a2",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Purp_Mushroom")
        }),
        new EnemyNavBase("w4a2", <EnemyNavModel>{
            "internalName": "w4a2",
            "prev": "mushP",
            "next": "w4a3",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("TV")
        }),
        new EnemyNavBase("w4a3", <EnemyNavModel>{
            "internalName": "w4a3",
            "prev": "w4a2",
            "next": "demonP",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Donut")
        }),
        new EnemyNavBase("demonP", <EnemyNavModel>{
            "internalName": "demonP",
            "prev": "w4a3",
            "next": "w4b2",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Demon_Genie")
        }),
        new EnemyNavBase("w4b2", <EnemyNavModel>{
            "internalName": "w4b2",
            "prev": "demonP",
            "next": "w4b1",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Soda_Can")
        }),
        new EnemyNavBase("w4b1", <EnemyNavModel>{
            "internalName": "w4b1",
            "prev": "w4b2",
            "next": "w4b3",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Flying_Worm")
        }),
        new EnemyNavBase("w4b3", <EnemyNavModel>{
            "internalName": "w4b3",
            "prev": "w4b1",
            "next": "w4b4",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Gelatinous_Cuboid")
        }),
        new EnemyNavBase("w4b4", <EnemyNavModel>{
            "internalName": "w4b4",
            "prev": "w4b3",
            "next": "w4b5",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Choccie")
        }),
        new EnemyNavBase("w4b5", <EnemyNavModel>{
            "internalName": "w4b5",
            "prev": "w4b4",
            "next": "w4c1",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Biggole_Wurm")
        }),
        new EnemyNavBase("w4c1", <EnemyNavModel>{
            "internalName": "w4c1",
            "prev": "w4b5",
            "next": "w4c2",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Clammie")
        }),
        new EnemyNavBase("w4c2", <EnemyNavModel>{
            "internalName": "w4c2",
            "prev": "w4c1",
            "next": "w4c3",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Octodar")
        }),
        new EnemyNavBase("w4c3", <EnemyNavModel>{
            "internalName": "w4c3",
            "prev": "w4c2",
            "next": "w4c4",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Flombeige")
        }),
        new EnemyNavBase("w4c4", <EnemyNavModel>{
            "internalName": "w4c4",
            "prev": "w4c3",
            "next": "Crystal3",
            "hasCrystal": true,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Stilted_Seeker")
        }),
        new EnemyNavBase("Crystal3", <EnemyNavModel>{
            "internalName": "Crystal3",
            "prev": "w4c4",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal3",
            "hasCard": true,
            "displayName": new GameText("Crystal_Custard")
        }),
        new EnemyNavBase("w5a1", <EnemyNavModel>{
            "internalName": "w5a1",
            "prev": undefined,
            "next": "w5a2",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Suggma")
        }),
        new EnemyNavBase("w5a2", <EnemyNavModel>{
            "internalName": "w5a2",
            "prev": "w5a1",
            "next": "w5a3",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Maccie")
        }),
        new EnemyNavBase("w5a3", <EnemyNavModel>{
            "internalName": "w5a3",
            "prev": "w5a2",
            "next": "w5a4",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Mister_Brightside")
        }),
        new EnemyNavBase("w5a4", <EnemyNavModel>{
            "internalName": "w5a4",
            "prev": "w5a3",
            "next": "w5a5",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Cheese_Nub")
        }),
        new EnemyNavBase("w5a5", <EnemyNavModel>{
            "internalName": "w5a5",
            "prev": "w5a4",
            "next": "w5b1",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Stiltmole")
        }),
        new EnemyNavBase("w5b1", <EnemyNavModel>{
            "internalName": "w5b1",
            "prev": "w5a5",
            "next": "w5b2",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Molti")
        }),
        new EnemyNavBase("w5b2", <EnemyNavModel>{
            "internalName": "w5b2",
            "prev": "w5b1",
            "next": "w5b3",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Purgatory_Stalker")
        }),
        new EnemyNavBase("w5b3", <EnemyNavModel>{
            "internalName": "w5b3",
            "prev": "w5b2",
            "next": "w5b4",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Citringe")
        }),
        new EnemyNavBase("w5b4", <EnemyNavModel>{
            "internalName": "w5b4",
            "prev": "w5b3",
            "next": "w5b5",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Lampar")
        }),
        new EnemyNavBase("w5b5", <EnemyNavModel>{
            "internalName": "w5b5",
            "prev": "w5b4",
            "next": "w5b6",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Fire_Spirit")
        }),
        new EnemyNavBase("w5b6", <EnemyNavModel>{
            "internalName": "w5b6",
            "prev": "w5b5",
            "next": "w5c1",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Biggole_Mole")
        }),
        new EnemyNavBase("w5c1", <EnemyNavModel>{
            "internalName": "w5c1",
            "prev": "w5b6",
            "next": "w5c2",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Crawler")
        }),
        new EnemyNavBase("w5c2", <EnemyNavModel>{
            "internalName": "w5c2",
            "prev": "w5c1",
            "next": "caveB",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Tremor_Wurm")
        }),
        new EnemyNavBase("caveB", <EnemyNavModel>{
            "internalName": "caveB",
            "prev": "w5c2",
            "next": "caveC",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Gloomie_Mushroom")
        }),
        new EnemyNavBase("caveC", <EnemyNavModel>{
            "internalName": "caveC",
            "prev": "caveB",
            "next": "caveD",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Ancient_Golem")
        }),
        new EnemyNavBase("caveD", <EnemyNavModel>{
            "internalName": "caveD",
            "prev": "caveC",
            "next": "Crystal4",
            "hasCrystal": true,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Crystal_Glunko")
        }),
        new EnemyNavBase("Crystal4", <EnemyNavModel>{
            "internalName": "Crystal4",
            "prev": "caveD",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal4",
            "hasCard": true,
            "displayName": new GameText("Crystal_Capybara")
        }),
        new EnemyNavBase("w6a1", <EnemyNavModel>{
            "internalName": "w6a1",
            "prev": undefined,
            "next": "w6a2",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Sprout_Spirit")
        }),
        new EnemyNavBase("w6a2", <EnemyNavModel>{
            "internalName": "w6a2",
            "prev": "w6a1",
            "next": "w6a3",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Ricecake")
        }),
        new EnemyNavBase("w6a3", <EnemyNavModel>{
            "internalName": "w6a3",
            "prev": "w6a2",
            "next": "w6a4",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("River_Spirit")
        }),
        new EnemyNavBase("w6a4", <EnemyNavModel>{
            "internalName": "w6a4",
            "prev": "w6a3",
            "next": "w6a5",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Baby_Troll")
        }),
        new EnemyNavBase("w6a5", <EnemyNavModel>{
            "internalName": "w6a5",
            "prev": "w6a4",
            "next": "w6b1",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Woodlin_Spirit")
        }),
        new EnemyNavBase("w6b1", <EnemyNavModel>{
            "internalName": "w6b1",
            "prev": "w6a5",
            "next": "w6b2",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Bamboo_Spirit")
        }),
        new EnemyNavBase("w6b2", <EnemyNavModel>{
            "internalName": "w6b2",
            "prev": "w6b1",
            "next": "w6b3",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Lantern_Spirit")
        }),
        new EnemyNavBase("w6b3", <EnemyNavModel>{
            "internalName": "w6b3",
            "prev": "w6b2",
            "next": "w6b4",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Mama_Troll")
        }),
        new EnemyNavBase("w6b4", <EnemyNavModel>{
            "internalName": "w6b4",
            "prev": "w6b3",
            "next": "w6c1",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Leek_Spirit")
        }),
        new EnemyNavBase("w6c1", <EnemyNavModel>{
            "internalName": "w6c1",
            "prev": "w6b4",
            "next": "w6c2",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Ceramic_Spirit")
        }),
        new EnemyNavBase("w6c2", <EnemyNavModel>{
            "internalName": "w6c2",
            "prev": "w6c1",
            "next": "w6d1",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Skydoggie_Spirit")
        }),
        new EnemyNavBase("w6d1", <EnemyNavModel>{
            "internalName": "w6d1",
            "prev": "w6c2",
            "next": "w6d2",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Royal_Egg")
        }),
        new EnemyNavBase("w6d2", <EnemyNavModel>{
            "internalName": "w6d2",
            "prev": "w6d1",
            "next": "w6d3",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Minichief_Spirit")
        }),
        new EnemyNavBase("w6d3", <EnemyNavModel>{
            "internalName": "w6d3",
            "prev": "w6d2",
            "next": "Crystal5",
            "hasCrystal": true,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Samurai_Guardian")
        }),
        new EnemyNavBase("Crystal5", <EnemyNavModel>{
            "internalName": "Crystal5",
            "prev": "w6d3",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal5",
            "hasCard": true,
            "displayName": new GameText("Crystal_Candalight")
        }),
        new EnemyNavBase("w7a1", <EnemyNavModel>{
            "internalName": "w7a1",
            "prev": undefined,
            "next": "w7a2",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Equinox_Broadbass")
        }),
        new EnemyNavBase("w7a2", <EnemyNavModel>{
            "internalName": "w7a2",
            "prev": "w7a1",
            "next": "w7a3",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Doodlefish")
        }),
        new EnemyNavBase("w7a3", <EnemyNavModel>{
            "internalName": "w7a3",
            "prev": "w7a2",
            "next": "w7a4",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Eamsy_Earl")
        }),
        new EnemyNavBase("w7a4", <EnemyNavModel>{
            "internalName": "w7a4",
            "prev": "w7a3",
            "next": "w7a5",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Shellslug")
        }),
        new EnemyNavBase("w7a5", <EnemyNavModel>{
            "internalName": "w7a5",
            "prev": "w7a4",
            "next": "w7a6",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Balloonfish")
        }),
        new EnemyNavBase("w7a6", <EnemyNavModel>{
            "internalName": "w7a6",
            "prev": "w7a5",
            "next": "w7a7",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Noble_Clam")
        }),
        new EnemyNavBase("w7a7", <EnemyNavModel>{
            "internalName": "w7a7",
            "prev": "w7a6",
            "next": "w7a8",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Litterfish")
        }),
        new EnemyNavBase("w7a8", <EnemyNavModel>{
            "internalName": "w7a8",
            "prev": "w7a7",
            "next": "w7a9",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Pufferblob")
        }),
        new EnemyNavBase("w7a9", <EnemyNavModel>{
            "internalName": "w7a9",
            "prev": "w7a8",
            "next": "w7a10",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Demonblub")
        }),
        new EnemyNavBase("w7a10", <EnemyNavModel>{
            "internalName": "w7a10",
            "prev": "w7a9",
            "next": "w7a11",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Spearfish")
        }),
        new EnemyNavBase("w7a11", <EnemyNavModel>{
            "internalName": "w7a11",
            "prev": "w7a10",
            "next": "w7a12",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Coralcave_Crab")
        }),
        new EnemyNavBase("w7a12", <EnemyNavModel>{
            "internalName": "w7a12",
            "prev": "w7a11",
            "next": "w7b1",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Coralcave_Guardian")
        }),
        new EnemyNavBase("w7b1", <EnemyNavModel>{
            "internalName": "w7b1",
            "prev": "w7a12",
            "next": "w7b2",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Trench_Fish")
        }),
        new EnemyNavBase("w7b2", <EnemyNavModel>{
            "internalName": "w7b2",
            "prev": "w7b1",
            "next": "w7b3",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Boomy_Mine")
        }),
        new EnemyNavBase("w7b3", <EnemyNavModel>{
            "internalName": "w7b3",
            "prev": "w7b2",
            "next": "w7b4",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Pirate_Underling")
        }),
        new EnemyNavBase("w7b4", <EnemyNavModel>{
            "internalName": "w7b4",
            "prev": "w7b3",
            "next": "w7b5",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Eggroll")
        }),
        new EnemyNavBase("w7b5", <EnemyNavModel>{
            "internalName": "w7b5",
            "prev": "w7b4",
            "next": "w7b6",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Jellofish")
        }),
        new EnemyNavBase("w7b6", <EnemyNavModel>{
            "internalName": "w7b6",
            "prev": "w7b5",
            "next": "w7b7",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Kelpfish")
        }),
        new EnemyNavBase("w7b7", <EnemyNavModel>{
            "internalName": "w7b7",
            "prev": "w7b6",
            "next": "w7b8",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Mantaray")
        }),
        new EnemyNavBase("w7b8", <EnemyNavModel>{
            "internalName": "w7b8",
            "prev": "w7b7",
            "next": "w7b9",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Glowfish")
        }),
        new EnemyNavBase("w7b9", <EnemyNavModel>{
            "internalName": "w7b9",
            "prev": "w7b8",
            "next": "w7b10",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Ancientfish")
        }),
        new EnemyNavBase("w7b10", <EnemyNavModel>{
            "internalName": "w7b10",
            "prev": "w7b9",
            "next": "w7b11",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Magni_Pufferfin")
        }),
        new EnemyNavBase("w7b11", <EnemyNavModel>{
            "internalName": "w7b11",
            "prev": "w7b10",
            "next": "w7b12",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Pirate_Deckhand")
        }),
        new EnemyNavBase("w7b12", <EnemyNavModel>{
            "internalName": "w7b12",
            "prev": "w7b11",
            "next": "Crystal6",
            "hasCrystal": true,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Dreadnaught_Captain")
        }),
        new EnemyNavBase("Crystal6", <EnemyNavModel>{
            "internalName": "Crystal6",
            "prev": "w7b12",
            "next": undefined,
            "hasCrystal": false,
            "crystalName": "Crystal6",
            "hasCard": true,
            "displayName": new GameText("Crystal_Cuttlefish")
        }),
        new EnemyNavBase("slimeB", <EnemyNavModel>{
            "internalName": "slimeB",
            "prev": undefined,
            "next": "babayaga",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Glunko_The_Massive")
        }),
        new EnemyNavBase("babayaga", <EnemyNavModel>{
            "internalName": "babayaga",
            "prev": "slimeB",
            "next": "poopBig",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Baba_Yaga")
        }),
        new EnemyNavBase("poopBig", <EnemyNavModel>{
            "internalName": "poopBig",
            "prev": "babayaga",
            "next": "poopD",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Dr_Defecaus")
        }),
        new EnemyNavBase("poopD", <EnemyNavModel>{
            "internalName": "poopD",
            "prev": "poopBig",
            "next": "wolfA",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Boop")
        }),
        new EnemyNavBase("wolfA", <EnemyNavModel>{
            "internalName": "wolfA",
            "prev": "poopD",
            "next": "wolfB",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Amarok")
        }),
        new EnemyNavBase("wolfB", <EnemyNavModel>{
            "internalName": "wolfB",
            "prev": "wolfA",
            "next": "wolfC",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Chaotic_Amarok")
        }),
        new EnemyNavBase("wolfC", <EnemyNavModel>{
            "internalName": "wolfC",
            "prev": "wolfB",
            "next": "babaHour",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Radiant_Amarok")
        }),
        new EnemyNavBase("babaHour", <EnemyNavModel>{
            "internalName": "babaHour",
            "prev": "wolfC",
            "next": "babaMummy",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Biggie_Hours")
        }),
        new EnemyNavBase("babaMummy", <EnemyNavModel>{
            "internalName": "babaMummy",
            "prev": "babaHour",
            "next": "Boss2A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("King_Doot")
        }),
        new EnemyNavBase("Boss2A", <EnemyNavModel>{
            "internalName": "Boss2A",
            "prev": "babaMummy",
            "next": "Boss2B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Efaunt")
        }),
        new EnemyNavBase("Boss2B", <EnemyNavModel>{
            "internalName": "Boss2B",
            "prev": "Boss2A",
            "next": "Boss2C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Chaotic_Efaunt")
        }),
        new EnemyNavBase("Boss2C", <EnemyNavModel>{
            "internalName": "Boss2C",
            "prev": "Boss2B",
            "next": "mini3a",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Gilded_Efaunt")
        }),
        new EnemyNavBase("mini3a", <EnemyNavModel>{
            "internalName": "mini3a",
            "prev": "Boss2C",
            "next": "Boss3A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Dilapidated_Slush")
        }),
        new EnemyNavBase("Boss3A", <EnemyNavModel>{
            "internalName": "Boss3A",
            "prev": "mini3a",
            "next": "Boss3B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Chizoar")
        }),
        new EnemyNavBase("Boss3B", <EnemyNavModel>{
            "internalName": "Boss3B",
            "prev": "Boss3A",
            "next": "Boss3C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Chaotic_Chizoar")
        }),
        new EnemyNavBase("Boss3C", <EnemyNavModel>{
            "internalName": "Boss3C",
            "prev": "Boss3B",
            "next": "mini4a",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Blighted_Chizoar")
        }),
        new EnemyNavBase("mini4a", <EnemyNavModel>{
            "internalName": "mini4a",
            "prev": "Boss3C",
            "next": "Boss4A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Mutated_Mush")
        }),
        new EnemyNavBase("Boss4A", <EnemyNavModel>{
            "internalName": "Boss4A",
            "prev": "mini4a",
            "next": "Boss4B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Massive_Troll")
        }),
        new EnemyNavBase("Boss4B", <EnemyNavModel>{
            "internalName": "Boss4B",
            "prev": "Boss4A",
            "next": "Boss4C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Chaotic_Troll")
        }),
        new EnemyNavBase("Boss4C", <EnemyNavModel>{
            "internalName": "Boss4C",
            "prev": "Boss4B",
            "next": "mini5a",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Blitzkrieg_Troll")
        }),
        new EnemyNavBase("mini5a", <EnemyNavModel>{
            "internalName": "mini5a",
            "prev": "Boss4C",
            "next": "Boss5A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Domeo_Magmus")
        }),
        new EnemyNavBase("Boss5A", <EnemyNavModel>{
            "internalName": "Boss5A",
            "prev": "mini5a",
            "next": "Boss5B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Kattlekruk")
        }),
        new EnemyNavBase("Boss5B", <EnemyNavModel>{
            "internalName": "Boss5B",
            "prev": "Boss5A",
            "next": "Boss5C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Chaotic_Kattlekruk")
        }),
        new EnemyNavBase("Boss5C", <EnemyNavModel>{
            "internalName": "Boss5C",
            "prev": "Boss5B",
            "next": "mini6a",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Sacrilegious_Kattlekruk")
        }),
        new EnemyNavBase("mini6a", <EnemyNavModel>{
            "internalName": "mini6a",
            "prev": "Boss5C",
            "next": "Boss6A",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Demented_Spiritlord")
        }),
        new EnemyNavBase("Boss6A", <EnemyNavModel>{
            "internalName": "Boss6A",
            "prev": "mini6a",
            "next": "Boss6B",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Emperor")
        }),
        new EnemyNavBase("Boss6B", <EnemyNavModel>{
            "internalName": "Boss6B",
            "prev": "Boss6A",
            "next": "Boss6C",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Chaotic_Emperor")
        }),
        new EnemyNavBase("Boss6C", <EnemyNavModel>{
            "internalName": "Boss6C",
            "prev": "Boss6B",
            "next": "fm_rat",
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Sovereign_Emperor")
        }),
        new EnemyNavBase("fm_rat", <EnemyNavModel>{
            "internalName": "fm_rat",
            "prev": "Boss6C",
            "next": undefined,
            "hasCrystal": true,
            "crystalName": undefined,
            "hasCard": true,
            "displayName": new GameText("Verminous")
        })    
]
}
