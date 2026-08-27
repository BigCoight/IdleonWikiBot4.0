import { TerritoryEnemyModel } from '../model/territoryEnemyModel';
import { TerritoryFightModel } from '../model/territoryFightModel';

export class TerritoryFightBase { constructor(public index: number, public data: TerritoryFightModel) { } }



export const initTerritoryFightRepo = () => {
    return [    
        new TerritoryFightBase(0, <TerritoryFightModel>{
            "image": "PetFightBG0.png",
            "trekReq": 5,
            "fightPower": 0,
            "enemyAttack": 1,
            "battleName": "The Grass Gang",
            "enemies": [
                {
                    "id": "mushG",
                    "health": 10,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "frogG",
                    "health": 30,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "beanG",
                    "health": 50,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new TerritoryFightBase(1, <TerritoryFightModel>{
            "image": "5bg.png",
            "trekReq": 20,
            "fightPower": 0,
            "enemyAttack": 3,
            "battleName": "The Carrot Crew",
            "enemies": [
                {
                    "id": "carrotO",
                    "health": 20,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "carrotO",
                    "health": 50,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "carrotO",
                    "health": 70,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "carrotO",
                    "health": 150,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new TerritoryFightBase(2, <TerritoryFightModel>{
            "image": "10bg.png",
            "trekReq": 100,
            "fightPower": 0,
            "enemyAttack": 12,
            "battleName": "Big Boy Plank and the Gs",
            "enemies": [
                {
                    "id": "goblinG",
                    "health": 200,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "goblinG",
                    "health": 200,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "plank",
                    "health": 500,
                    "colour": 0,
                    "size": 400
                }
            ]
        }),
        new TerritoryFightBase(3, <TerritoryFightModel>{
            "image": "4bg.png",
            "trekReq": 250,
            "fightPower": 0,
            "enemyAttack": 20,
            "battleName": "Branchial Heirarchy",
            "enemies": [
                {
                    "id": "branch",
                    "health": 100,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": "branch",
                    "health": 300,
                    "colour": 348,
                    "size": 200
                },
                {
                    "id": "branch",
                    "health": 600,
                    "colour": 336,
                    "size": 300
                },
                {
                    "id": "branch",
                    "health": 1200,
                    "colour": 324,
                    "size": 400
                }
            ]
        }),
        new TerritoryFightBase(4, <TerritoryFightModel>{
            "image": "1bg.png",
            "trekReq": 1000,
            "fightPower": 0,
            "enemyAttack": 35,
            "battleName": "Dr. Def, phD MD",
            "enemies": [
                {
                    "id": "poopBig",
                    "health": 5000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "poopBig",
                    "health": 10,
                    "colour": 0,
                    "size": 100
                }
            ]
        }),
        new TerritoryFightBase(5, <TerritoryFightModel>{
            "image": "9bg.png",
            "trekReq": 2000,
            "fightPower": 0,
            "enemyAttack": 70,
            "battleName": "Confetti Cake Brigade",
            "enemies": [
                {
                    "id": "crabcake",
                    "health": 200,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "crabcake",
                    "health": 800,
                    "colour": 70,
                    "size": 300
                },
                {
                    "id": "crabcake",
                    "health": 2000,
                    "colour": 140,
                    "size": 300
                },
                {
                    "id": "crabcake",
                    "health": 3000,
                    "colour": 210,
                    "size": 300
                },
                {
                    "id": "crabcake",
                    "health": 6000,
                    "colour": 280,
                    "size": 300
                }
            ]
        }),
        new TerritoryFightBase(6, <TerritoryFightModel>{
            "image": "PetFightBG4.png",
            "trekReq": 5000,
            "fightPower": 0,
            "enemyAttack": 150,
            "battleName": "The Giant Grumblo",
            "enemies": [
                {
                    "id": "rocky",
                    "health": 40000,
                    "colour": 15,
                    "size": 600
                }
            ]
        }),
        new TerritoryFightBase(7, <TerritoryFightModel>{
            "image": "14bg.png",
            "trekReq": 10000,
            "fightPower": 0,
            "enemyAttack": 300,
            "battleName": "The Beach Boys",
            "enemies": [
                {
                    "id": "coconut",
                    "health": 10000,
                    "colour": 200,
                    "size": 200
                },
                {
                    "id": "coconut",
                    "health": 50000,
                    "colour": 300,
                    "size": 300
                },
                {
                    "id": "potato",
                    "health": 10000,
                    "colour": 200,
                    "size": 200
                },
                {
                    "id": "potato",
                    "health": 50000,
                    "colour": 300,
                    "size": 300
                }
            ]
        }),
        new TerritoryFightBase(8, <TerritoryFightModel>{
            "image": "PetFightBG1.png",
            "trekReq": 20000,
            "fightPower": 0,
            "enemyAttack": 600,
            "battleName": "The Sands of Time",
            "enemies": [
                {
                    "id": "babaHour",
                    "health": 140000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "sandgiant",
                    "health": 10000,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": "sandgiant",
                    "health": 10000,
                    "colour": 0,
                    "size": 100
                }
            ]
        }),
        new TerritoryFightBase(9, <TerritoryFightModel>{
            "image": "20bg.png",
            "trekReq": 30000,
            "fightPower": 0,
            "enemyAttack": 1500,
            "battleName": "The Dungeoneering Duo",
            "enemies": [
                {
                    "id": "babaMummy",
                    "health": 200000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "snakeZ",
                    "health": 500000,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(10, <TerritoryFightModel>{
            "image": "PetFightBG2.png",
            "trekReq": 50000,
            "fightPower": 0,
            "enemyAttack": 5000,
            "battleName": "The Stray Flock",
            "enemies": [
                {
                    "id": "sheep",
                    "health": 200000,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": "sheep",
                    "health": 600000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "sheep",
                    "health": 200000,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": "sheep",
                    "health": 600000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "sheep",
                    "health": 200000,
                    "colour": 0,
                    "size": 100
                }
            ]
        }),
        new TerritoryFightBase(11, <TerritoryFightModel>{
            "image": "PetFightBG3.png",
            "trekReq": 100000,
            "fightPower": 0,
            "enemyAttack": 15000,
            "battleName": "The Permafrost Brothers",
            "enemies": [
                {
                    "id": "bloque",
                    "health": 1200000,
                    "colour": 30,
                    "size": 400
                },
                {
                    "id": "snowball",
                    "health": 1200000,
                    "colour": 50,
                    "size": 400
                }
            ]
        }),
        new TerritoryFightBase(12, <TerritoryFightModel>{
            "image": "18bg.png",
            "trekReq": 250000,
            "fightPower": 0,
            "enemyAttack": 25000,
            "battleName": "The Coolest Beats",
            "enemies": [
                {
                    "id": "speaker",
                    "health": 1500000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "speaker",
                    "health": 1500000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "iceknight",
                    "health": 5000000,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(13, <TerritoryFightModel>{
            "image": "17bg.png",
            "trekReq": 500000,
            "fightPower": 0,
            "enemyAttack": 40000,
            "battleName": "The Cursed Shepherd Boy",
            "enemies": [
                {
                    "id": "ram",
                    "health": 2000000,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": "ram",
                    "health": 5000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "skele2",
                    "health": 12000000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "ram",
                    "health": 5000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "ram",
                    "health": 3000000,
                    "colour": 0,
                    "size": 100
                }
            ]
        }),
        new TerritoryFightBase(14, <TerritoryFightModel>{
            "image": "PetFightBGz.png",
            "trekReq": 800000,
            "fightPower": 77000,
            "enemyAttack": 1,
            "battleName": "BRuh",
            "enemies": [
                {
                    "id": "shovelR",
                    "health": 50,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "shovelR",
                    "health": 50,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "shovelR",
                    "health": 125,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new TerritoryFightBase(15, <TerritoryFightModel>{
            "image": "8bg.png",
            "trekReq": 1250000,
            "fightPower": 0,
            "enemyAttack": 75000,
            "battleName": "The Blue Jeans Group",
            "enemies": [
                {
                    "id": "demonP",
                    "health": 5000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": "demonP",
                    "health": 10000000,
                    "colour": 300,
                    "size": 200
                },
                {
                    "id": "demonP",
                    "health": 15000000,
                    "colour": 270,
                    "size": 200
                },
                {
                    "id": "demonP",
                    "health": 20000000,
                    "colour": 250,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(16, <TerritoryFightModel>{
            "image": "21bg.png",
            "trekReq": 1500000,
            "fightPower": 0,
            "enemyAttack": 110000,
            "battleName": "The Big Fissure Wurm",
            "enemies": [
                {
                    "id": "w4b5",
                    "health": 10000000,
                    "colour": 0,
                    "size": 500
                }
            ]
        }),
        new TerritoryFightBase(17, <TerritoryFightModel>{
            "image": "22bg.png",
            "trekReq": 3000000,
            "fightPower": 0,
            "enemyAttack": 150000,
            "battleName": "Calamity Clammies",
            "enemies": [
                {
                    "id": "w4c1",
                    "health": 25000000,
                    "colour": 120,
                    "size": 400
                },
                {
                    "id": "w4c1",
                    "health": 25000000,
                    "colour": 240,
                    "size": 500
                }
            ]
        }),
        new TerritoryFightBase(18, <TerritoryFightModel>{
            "image": "24bg.png",
            "trekReq": 5000000,
            "fightPower": 0,
            "enemyAttack": 200000,
            "battleName": "The Suggma Ballers",
            "enemies": [
                {
                    "id": "w5a1",
                    "health": 40000000,
                    "colour": 0,
                    "size": 400
                },
                {
                    "id": "w5a1",
                    "health": 40000000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "w5a1",
                    "health": 40000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w5a1",
                    "health": 40000000,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new TerritoryFightBase(19, <TerritoryFightModel>{
            "image": "25bg.png",
            "trekReq": 10000000,
            "fightPower": 0,
            "enemyAttack": 250000,
            "battleName": "The Juicer Gang",
            "enemies": [
                {
                    "id": "w5b3",
                    "health": 60000000,
                    "colour": 80,
                    "size": 200
                },
                {
                    "id": "w5b3",
                    "health": 60000000,
                    "colour": 160,
                    "size": 200
                },
                {
                    "id": "w5b3",
                    "health": 60000000,
                    "colour": 220,
                    "size": 200
                },
                {
                    "id": "w5b3",
                    "health": 60000000,
                    "colour": 300,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(20, <TerritoryFightModel>{
            "image": "3bg.png",
            "trekReq": 15000000,
            "fightPower": 0,
            "enemyAttack": 300000,
            "battleName": "The Ultrawurm et All",
            "enemies": [
                {
                    "id": "w5c2",
                    "health": 90000000,
                    "colour": 180,
                    "size": 400
                },
                {
                    "id": "w5c1",
                    "health": 90000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 90000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 90000000,
                    "colour": 30,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 90000000,
                    "colour": 300,
                    "size": 300
                }
            ]
        }),
        new TerritoryFightBase(21, <TerritoryFightModel>{
            "image": "27bg.png",
            "trekReq": 50000000,
            "fightPower": 0,
            "enemyAttack": 500000,
            "battleName": "The Dihydrogen Monoxiders",
            "enemies": [
                {
                    "id": "w6a1",
                    "health": 200000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w6a1",
                    "health": 200000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w6a3",
                    "health": 200000000,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new TerritoryFightBase(22, <TerritoryFightModel>{
            "image": "28bg.png",
            "trekReq": 100000000,
            "fightPower": 0,
            "enemyAttack": 700000,
            "battleName": "Mama Mia and the Babbies",
            "enemies": [
                {
                    "id": "w6b3",
                    "health": 700000000,
                    "colour": 0,
                    "size": 400
                },
                {
                    "id": "w6a4",
                    "health": 700000000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": "w6a4",
                    "health": 200000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w6a4",
                    "health": 100000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w6a4",
                    "health": 1000,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(23, <TerritoryFightModel>{
            "image": "29bg.png",
            "trekReq": 300000000,
            "fightPower": 0,
            "enemyAttack": 1000000,
            "battleName": "Mr Johnson's Pottery Class",
            "enemies": [
                {
                    "id": "w6c1",
                    "health": 1500000000,
                    "colour": 0,
                    "size": 500
                },
                {
                    "id": "w6c1",
                    "health": 700000000,
                    "colour": 40,
                    "size": 200
                },
                {
                    "id": "w6c1",
                    "health": 500000000,
                    "colour": 230,
                    "size": 200
                },
                {
                    "id": "w6c1",
                    "health": 300000000,
                    "colour": 110,
                    "size": 300
                },
                {
                    "id": "w6c1",
                    "health": 200000000,
                    "colour": 290,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(24, <TerritoryFightModel>{
            "image": "29bg.png",
            "trekReq": 500000000,
            "fightPower": 0,
            "enemyAttack": 1500000,
            "battleName": "Green Eggs and BLAM",
            "enemies": [
                {
                    "id": "w6d1",
                    "health": 4000000000,
                    "colour": 65,
                    "size": 600
                },
                {
                    "id": "w6d1",
                    "health": 1000000000,
                    "colour": 85,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(25, <TerritoryFightModel>{
            "image": "32bg.png",
            "trekReq": 1000000000,
            "fightPower": 0,
            "enemyAttack": 2100000,
            "battleName": "The Doodling School",
            "enemies": [
                {
                    "id": "w7a2",
                    "health": 25000000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w7a2",
                    "health": 25000000000,
                    "colour": 340,
                    "size": 200
                },
                {
                    "id": "w7a2",
                    "health": 25000000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": "w7a2",
                    "health": 25000000000,
                    "colour": 320,
                    "size": 200
                },
                {
                    "id": "w7a2",
                    "health": 25000000000,
                    "colour": 310,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(26, <TerritoryFightModel>{
            "image": "33bg.png",
            "trekReq": 1500000000,
            "fightPower": 0,
            "enemyAttack": 3000000,
            "battleName": "The Koi Gee Biv Crew",
            "enemies": [
                {
                    "id": "w7b1",
                    "health": 50000000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w7b1",
                    "health": 60000000000,
                    "colour": 90,
                    "size": 200
                },
                {
                    "id": "w7b1",
                    "health": 120000000000,
                    "colour": 150,
                    "size": 200
                },
                {
                    "id": "w7b1",
                    "health": 170000000000,
                    "colour": 210,
                    "size": 200
                }
            ]
        }),
        new TerritoryFightBase(27, <TerritoryFightModel>{
            "image": "3bg.png",
            "trekReq": 1300000000,
            "fightPower": 0,
            "enemyAttack": 2500000,
            "battleName": "Filler Filler",
            "enemies": [
                {
                    "id": "w5c1",
                    "health": 1000000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 2500000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 4000000000,
                    "colour": 30,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 6000000000,
                    "colour": 300,
                    "size": 300
                },
                {
                    "id": "w5c2",
                    "health": 50000000000,
                    "colour": 180,
                    "size": 400
                }
            ]
        }),
        new TerritoryFightBase(28, <TerritoryFightModel>{
            "image": "3bg.png",
            "trekReq": 1300000000,
            "fightPower": 0,
            "enemyAttack": 2500000,
            "battleName": "Filler Filler",
            "enemies": [
                {
                    "id": "w5c1",
                    "health": 1000000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 2500000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 4000000000,
                    "colour": 30,
                    "size": 200
                },
                {
                    "id": "w5c1",
                    "health": 6000000000,
                    "colour": 300,
                    "size": 300
                },
                {
                    "id": "w5c2",
                    "health": 50000000000,
                    "colour": 180,
                    "size": 400
                }
            ]
        })    
]
}
