import { PetModel } from '../model/petModel';
import { ShinyBonusModel } from '../model/shinyBonusModel';

export class PetBase { constructor(public index: number, public data: PetModel) { } }



export const initPetRepo = () => {
    return [    
        new PetBase(0, <PetModel>{
            "petId": "mushG",
            "unlockOrder": 1,
            "geneIndex": 0,
            "shinyBonus": {
                "index": 16,
                "description": "+{% Faster Shiny Mob Lv Up Rate",
                "perLevel": 3
            }
        }),
        new PetBase(1, <PetModel>{
            "petId": "Pet0",
            "unlockOrder": 2,
            "geneIndex": 2,
            "shinyBonus": {
                "index": 3,
                "description": "+{ Infinite Star Signs",
                "perLevel": 2
            }
        }),
        new PetBase(2, <PetModel>{
            "petId": "frogG",
            "unlockOrder": 3,
            "geneIndex": 7,
            "shinyBonus": {
                "index": 5,
                "description": "+{% Total Damage",
                "perLevel": 1
            }
        }),
        new PetBase(3, <PetModel>{
            "petId": "beanG",
            "unlockOrder": 4,
            "geneIndex": 3,
            "shinyBonus": {
                "index": 15,
                "description": "+{% Faster Refinery Speed",
                "perLevel": 2
            }
        }),
        new PetBase(4, <PetModel>{
            "petId": "mushR",
            "unlockOrder": 5,
            "geneIndex": 0,
            "shinyBonus": {
                "index": 20,
                "description": "+{% Bonuses from All Meals",
                "perLevel": 1
            }
        }),
        new PetBase(5, <PetModel>{
            "petId": "slimeG",
            "unlockOrder": 6,
            "geneIndex": 12,
            "shinyBonus": {
                "index": 0,
                "description": "+{% Drop Rate",
                "perLevel": 1
            }
        }),
        new PetBase(6, <PetModel>{
            "petId": "Pet1",
            "unlockOrder": 8,
            "geneIndex": 9,
            "shinyBonus": {
                "index": 3,
                "description": "+{ Infinite Star Signs",
                "perLevel": 2
            }
        }),
        new PetBase(7, <PetModel>{
            "petId": "snakeG",
            "unlockOrder": 9,
            "geneIndex": 20,
            "shinyBonus": {
                "index": 4,
                "description": "+{% Multikill Per Tier",
                "perLevel": 1
            }
        }),
        new PetBase(8, <PetModel>{
            "petId": "carrotO",
            "unlockOrder": 11,
            "geneIndex": 6,
            "shinyBonus": {
                "index": 22,
                "description": "+{ Base Efficiency for All Skills",
                "perLevel": 20
            }
        }),
        new PetBase(9, <PetModel>{
            "petId": "goblinG",
            "unlockOrder": 13,
            "geneIndex": 22,
            "shinyBonus": {
                "index": 3,
                "description": "+{ Infinite Star Signs",
                "perLevel": 2
            }
        }),
        new PetBase(10, <PetModel>{
            "petId": "plank",
            "unlockOrder": 16,
            "geneIndex": 26,
            "shinyBonus": {
                "index": 16,
                "description": "+{% Faster Shiny Mob Lv Up Rate",
                "perLevel": 3
            }
        }),
        new PetBase(11, <PetModel>{
            "petId": "frogBIG",
            "unlockOrder": 19,
            "geneIndex": 9,
            "shinyBonus": {
                "index": 22,
                "description": "+{ Base Efficiency for All Skills",
                "perLevel": 20
            }
        }),
        new PetBase(12, <PetModel>{
            "petId": "Pet2",
            "unlockOrder": 22,
            "geneIndex": 28,
            "shinyBonus": {
                "index": 7,
                "description": "+{ Base AGI",
                "perLevel": 2
            }
        }),
        new PetBase(13, <PetModel>{
            "petId": "branch",
            "unlockOrder": 28,
            "geneIndex": 22,
            "shinyBonus": {
                "index": 23,
                "description": "+{ Base Critters per Trap",
                "perLevel": 1
            }
        }),
        new PetBase(14, <PetModel>{
            "petId": "acorn",
            "unlockOrder": 33,
            "geneIndex": 33,
            "shinyBonus": {
                "index": 5,
                "description": "+{% Total Damage",
                "perLevel": 1
            }
        }),
        new PetBase(15, <PetModel>{
            "petId": "poopSmall",
            "unlockOrder": 38,
            "geneIndex": 10,
            "shinyBonus": {
                "index": 24,
                "description": "+{% Farming EXP gain",
                "perLevel": 1
            }
        }),
        new PetBase(16, <PetModel>{
            "petId": "ratB",
            "unlockOrder": 44,
            "geneIndex": 16,
            "shinyBonus": {
                "index": 4,
                "description": "+{% Multikill Per Tier",
                "perLevel": 1
            }
        }),
        new PetBase(17, <PetModel>{
            "petId": "jarSand",
            "unlockOrder": 7,
            "geneIndex": 21,
            "shinyBonus": {
                "index": 1,
                "description": "+{% Class EXP",
                "perLevel": 1
            }
        }),
        new PetBase(18, <PetModel>{
            "petId": "mimicA",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": "+{ Tab 1 Talent Pts",
                "perLevel": 2
            }
        }),
        new PetBase(19, <PetModel>{
            "petId": "crabcake",
            "unlockOrder": 12,
            "geneIndex": 3,
            "shinyBonus": {
                "index": 2,
                "description": "+{% Skill EXP",
                "perLevel": 2
            }
        }),
        new PetBase(20, <PetModel>{
            "petId": "coconut",
            "unlockOrder": 14,
            "geneIndex": 2,
            "shinyBonus": {
                "index": 11,
                "description": "+{ Tab 2 Talent Pts",
                "perLevel": 2
            }
        }),
        new PetBase(21, <PetModel>{
            "petId": "Pet3",
            "unlockOrder": 15,
            "geneIndex": 15,
            "shinyBonus": {
                "index": 19,
                "description": "+{% Line Width in Lab",
                "perLevel": 1
            }
        }),
        new PetBase(22, <PetModel>{
            "petId": "sandcastle",
            "unlockOrder": 17,
            "geneIndex": 19,
            "shinyBonus": {
                "index": 6,
                "description": "+{ Base STR",
                "perLevel": 2
            }
        }),
        new PetBase(23, <PetModel>{
            "petId": "pincermin",
            "unlockOrder": 18,
            "geneIndex": 0,
            "shinyBonus": {
                "index": 5,
                "description": "+{% Total Damage",
                "perLevel": 1
            }
        }),
        new PetBase(24, <PetModel>{
            "petId": "potato",
            "unlockOrder": 19,
            "geneIndex": 9,
            "shinyBonus": {
                "index": 22,
                "description": "+{ Base Efficiency for All Skills",
                "perLevel": 20
            }
        }),
        new PetBase(25, <PetModel>{
            "petId": "steak",
            "unlockOrder": 20,
            "geneIndex": 13,
            "shinyBonus": {
                "index": 21,
                "description": "+{% Higher Artifact Find Chance",
                "perLevel": 2
            }
        }),
        new PetBase(26, <PetModel>{
            "petId": "Pet4",
            "unlockOrder": 24,
            "geneIndex": 18,
            "shinyBonus": {
                "index": 15,
                "description": "+{% Faster Refinery Speed",
                "perLevel": 2
            }
        }),
        new PetBase(27, <PetModel>{
            "petId": "moonman",
            "unlockOrder": 26,
            "geneIndex": 6,
            "shinyBonus": {
                "index": 8,
                "description": "+{ Base WIS",
                "perLevel": 2
            }
        }),
        new PetBase(28, <PetModel>{
            "petId": "sandgiant",
            "unlockOrder": 30,
            "geneIndex": 11,
            "shinyBonus": {
                "index": 22,
                "description": "+{ Base Efficiency for All Skills",
                "perLevel": 20
            }
        }),
        new PetBase(29, <PetModel>{
            "petId": "snailZ",
            "unlockOrder": 35,
            "geneIndex": 16,
            "shinyBonus": {
                "index": 13,
                "description": "+{ Tab 4 Talent Pts",
                "perLevel": 2
            }
        }),
        new PetBase(30, <PetModel>{
            "petId": "shovelR",
            "unlockOrder": 46,
            "geneIndex": 24,
            "shinyBonus": {
                "index": 24,
                "description": "+{% Farming EXP gain",
                "perLevel": 1
            }
        }),
        new PetBase(31, <PetModel>{
            "petId": "steakR",
            "unlockOrder": 53,
            "geneIndex": 25,
            "shinyBonus": {
                "index": 9,
                "description": "+{ Base LUK",
                "perLevel": 2
            }
        }),
        new PetBase(32, <PetModel>{
            "petId": "potatoB",
            "unlockOrder": 60,
            "geneIndex": 16,
            "shinyBonus": {
                "index": 16,
                "description": "+{% Faster Shiny Mob Lv Up Rate",
                "perLevel": 3
            }
        }),
        new PetBase(33, <PetModel>{
            "petId": "Pet5",
            "unlockOrder": 62,
            "geneIndex": 23,
            "shinyBonus": {
                "index": 25,
                "description": "+{% Summoning EXP gain",
                "perLevel": 1
            }
        }),
        new PetBase(34, <PetModel>{
            "petId": "sheep",
            "unlockOrder": 21,
            "geneIndex": 8,
            "shinyBonus": {
                "index": 20,
                "description": "+{% Bonuses from All Meals",
                "perLevel": 1
            }
        }),
        new PetBase(35, <PetModel>{
            "petId": "flake",
            "unlockOrder": 23,
            "geneIndex": 30,
            "shinyBonus": {
                "index": 12,
                "description": "+{ Tab 3 Talent Pts",
                "perLevel": 2
            }
        }),
        new PetBase(36, <PetModel>{
            "petId": "stache",
            "unlockOrder": 25,
            "geneIndex": 23,
            "shinyBonus": {
                "index": 3,
                "description": "+{ Infinite Star Signs",
                "perLevel": 2
            }
        }),
        new PetBase(37, <PetModel>{
            "petId": "skele",
            "unlockOrder": 27,
            "geneIndex": 15,
            "shinyBonus": {
                "index": 0,
                "description": "+{% Drop Rate",
                "perLevel": 1
            }
        }),
        new PetBase(38, <PetModel>{
            "petId": "Pet6",
            "unlockOrder": 29,
            "geneIndex": 14,
            "shinyBonus": {
                "index": 9,
                "description": "+{ Base LUK",
                "perLevel": 2
            }
        }),
        new PetBase(39, <PetModel>{
            "petId": "bloque",
            "unlockOrder": 31,
            "geneIndex": 17,
            "shinyBonus": {
                "index": 4,
                "description": "+{% Multikill Per Tier",
                "perLevel": 1
            }
        }),
        new PetBase(40, <PetModel>{
            "petId": "mamoth",
            "unlockOrder": 32,
            "geneIndex": 21,
            "shinyBonus": {
                "index": 21,
                "description": "+{% Higher Artifact Find Chance",
                "perLevel": 2
            }
        }),
        new PetBase(41, <PetModel>{
            "petId": "snowball",
            "unlockOrder": 34,
            "geneIndex": 19,
            "shinyBonus": {
                "index": 1,
                "description": "+{% Class EXP",
                "perLevel": 1
            }
        }),
        new PetBase(42, <PetModel>{
            "petId": "penguin",
            "unlockOrder": 36,
            "geneIndex": 13,
            "shinyBonus": {
                "index": 3,
                "description": "+{ Infinite Star Signs",
                "perLevel": 2
            }
        }),
        new PetBase(43, <PetModel>{
            "petId": "thermostat",
            "unlockOrder": 37,
            "geneIndex": 8,
            "shinyBonus": {
                "index": 2,
                "description": "+{% Skill EXP",
                "perLevel": 2
            }
        }),
        new PetBase(44, <PetModel>{
            "petId": "glass",
            "unlockOrder": 39,
            "geneIndex": 7,
            "shinyBonus": {
                "index": 16,
                "description": "+{% Faster Shiny Mob Lv Up Rate",
                "perLevel": 3
            }
        }),
        new PetBase(45, <PetModel>{
            "petId": "snakeB",
            "unlockOrder": 40,
            "geneIndex": 23,
            "shinyBonus": {
                "index": 14,
                "description": "+{ Star Talent Pts",
                "perLevel": 2
            }
        }),
        new PetBase(46, <PetModel>{
            "petId": "Pet7",
            "unlockOrder": 43,
            "geneIndex": 25,
            "shinyBonus": {
                "index": 6,
                "description": "+{ Base STR",
                "perLevel": 2
            }
        }),
        new PetBase(47, <PetModel>{
            "petId": "speaker",
            "unlockOrder": 51,
            "geneIndex": 27,
            "shinyBonus": {
                "index": 3,
                "description": "+{ Infinite Star Signs",
                "perLevel": 2
            }
        }),
        new PetBase(48, <PetModel>{
            "petId": "eye",
            "unlockOrder": 54,
            "geneIndex": 24,
            "shinyBonus": {
                "index": 24,
                "description": "+{% Farming EXP gain",
                "perLevel": 1
            }
        }),
        new PetBase(49, <PetModel>{
            "petId": "ram",
            "unlockOrder": 58,
            "geneIndex": 9,
            "shinyBonus": {
                "index": 4,
                "description": "+{% Multikill Per Tier",
                "perLevel": 1
            }
        }),
        new PetBase(50, <PetModel>{
            "petId": "skele2",
            "unlockOrder": 61,
            "geneIndex": 20,
            "shinyBonus": {
                "index": 24,
                "description": "+{% Farming EXP gain",
                "perLevel": 1
            }
        }),
        new PetBase(51, <PetModel>{
            "petId": "Pet8",
            "unlockOrder": 64,
            "geneIndex": 27,
            "shinyBonus": {
                "index": 5,
                "description": "+{% Total Damage",
                "perLevel": 1
            }
        }),
        new PetBase(52, <PetModel>{
            "petId": "mushP",
            "unlockOrder": 38,
            "geneIndex": 10,
            "shinyBonus": {
                "index": 24,
                "description": "+{% Farming EXP gain",
                "perLevel": 1
            }
        }),
        new PetBase(53, <PetModel>{
            "petId": "w4a2",
            "unlockOrder": 41,
            "geneIndex": 11,
            "shinyBonus": {
                "index": 17,
                "description": "+{% Sail Captain EXP Gain",
                "perLevel": 3
            }
        }),
        new PetBase(54, <PetModel>{
            "petId": "w4a3",
            "unlockOrder": 42,
            "geneIndex": 14,
            "shinyBonus": {
                "index": 25,
                "description": "+{% Summoning EXP gain",
                "perLevel": 1
            }
        }),
        new PetBase(55, <PetModel>{
            "petId": "demonP",
            "unlockOrder": 45,
            "geneIndex": 31,
            "shinyBonus": {
                "index": 15,
                "description": "+{% Faster Refinery Speed",
                "perLevel": 2
            }
        }),
        new PetBase(56, <PetModel>{
            "petId": "w4b1",
            "unlockOrder": 47,
            "geneIndex": 33,
            "shinyBonus": {
                "index": 7,
                "description": "+{ Base AGI",
                "perLevel": 2
            }
        }),
        new PetBase(57, <PetModel>{
            "petId": "Pet9",
            "unlockOrder": 48,
            "geneIndex": 32,
            "shinyBonus": {
                "index": 18,
                "description": "+{% Lower Minimum Travel Time for Sailing",
                "perLevel": 1
            }
        }),
        new PetBase(58, <PetModel>{
            "petId": "w4b2",
            "unlockOrder": 49,
            "geneIndex": 29,
            "shinyBonus": {
                "index": 21,
                "description": "+{% Higher Artifact Find Chance",
                "perLevel": 2
            }
        }),
        new PetBase(59, <PetModel>{
            "petId": "w4b3",
            "unlockOrder": 50,
            "geneIndex": 14,
            "shinyBonus": {
                "index": 5,
                "description": "+{% Total Damage",
                "perLevel": 1
            }
        }),
        new PetBase(60, <PetModel>{
            "petId": "w4b4",
            "unlockOrder": 52,
            "geneIndex": 31,
            "shinyBonus": {
                "index": 0,
                "description": "+{% Drop Rate",
                "perLevel": 1
            }
        }),
        new PetBase(61, <PetModel>{
            "petId": "w4b5",
            "unlockOrder": 55,
            "geneIndex": 10,
            "shinyBonus": {
                "index": 1,
                "description": "+{% Class EXP",
                "perLevel": 1
            }
        }),
        new PetBase(62, <PetModel>{
            "petId": "Pet10",
            "unlockOrder": 56,
            "geneIndex": 33,
            "shinyBonus": {
                "index": 6,
                "description": "+{ Base STR",
                "perLevel": 2
            }
        }),
        new PetBase(63, <PetModel>{
            "petId": "w4c1",
            "unlockOrder": 57,
            "geneIndex": 6,
            "shinyBonus": {
                "index": 2,
                "description": "+{% Skill EXP",
                "perLevel": 2
            }
        }),
        new PetBase(64, <PetModel>{
            "petId": "w4c2",
            "unlockOrder": 59,
            "geneIndex": 12,
            "shinyBonus": {
                "index": 23,
                "description": "+{ Base Critters per Trap",
                "perLevel": 1
            }
        }),
        new PetBase(65, <PetModel>{
            "petId": "w4c3",
            "unlockOrder": 63,
            "geneIndex": 25,
            "shinyBonus": {
                "index": 7,
                "description": "+{ Base AGI",
                "perLevel": 2
            }
        }),
        new PetBase(66, <PetModel>{
            "petId": "w4c4",
            "unlockOrder": 65,
            "geneIndex": 33,
            "shinyBonus": {
                "index": 8,
                "description": "+{ Base WIS",
                "perLevel": 2
            }
        }),
        new PetBase(67, <PetModel>{
            "petId": "Pet11",
            "unlockOrder": 66,
            "geneIndex": 32,
            "shinyBonus": {
                "index": 9,
                "description": "+{ Base LUK",
                "perLevel": 2
            }
        }),
        new PetBase(68, <PetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": "+{ Tab 1 Talent Pts",
                "perLevel": 2
            }
        }),
        new PetBase(69, <PetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": "+{ Tab 1 Talent Pts",
                "perLevel": 2
            }
        }),
        new PetBase(70, <PetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": "+{ Tab 1 Talent Pts",
                "perLevel": 2
            }
        }),
        new PetBase(71, <PetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": "+{ Tab 1 Talent Pts",
                "perLevel": 2
            }
        })    
]
}
