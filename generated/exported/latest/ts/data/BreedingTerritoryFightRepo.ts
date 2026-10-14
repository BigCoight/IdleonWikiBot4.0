import { BreedingTerritoryEnemyModel } from '../model/breedingTerritoryEnemyModel';
import { BreedingTerritoryFightModel } from '../model/breedingTerritoryFightModel';
import { GameText } from '../model/gameText';

export class BreedingTerritoryFightBase { constructor(public index: number, public data: BreedingTerritoryFightModel) { } }



export const initBreedingTerritoryFightRepo = () => {
    return [    
        new BreedingTerritoryFightBase(0, <BreedingTerritoryFightModel>{
            "image": "PetFightBG0.png",
            "trekReq": 5,
            "fightPower": 0,
            "enemyAttack": 1,
            "battleName": new GameText("The_Grass_Gang"),
            "enemies": [
                {
                    "id": new GameText("mushG"),
                    "health": 10,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("frogG"),
                    "health": 30,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("beanG"),
                    "health": 50,
                    "colour": 0,
                    "size": 300
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(1, <BreedingTerritoryFightModel>{
            "image": "5bg.png",
            "trekReq": 20,
            "fightPower": 0,
            "enemyAttack": 3,
            "battleName": new GameText("The_Carrot_Crew"),
            "enemies": [
                {
                    "id": new GameText("carrotO"),
                    "health": 20,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("carrotO"),
                    "health": 50,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("carrotO"),
                    "health": 70,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("carrotO"),
                    "health": 150,
                    "colour": 0,
                    "size": 300
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(2, <BreedingTerritoryFightModel>{
            "image": "10bg.png",
            "trekReq": 100,
            "fightPower": 0,
            "enemyAttack": 12,
            "battleName": new GameText("Big_Boy_Plank_and_the_Gs"),
            "enemies": [
                {
                    "id": new GameText("goblinG"),
                    "health": 200,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("goblinG"),
                    "health": 200,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("plank"),
                    "health": 500,
                    "colour": 0,
                    "size": 400
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(3, <BreedingTerritoryFightModel>{
            "image": "4bg.png",
            "trekReq": 250,
            "fightPower": 0,
            "enemyAttack": 20,
            "battleName": new GameText("Branchial_Heirarchy"),
            "enemies": [
                {
                    "id": new GameText("branch"),
                    "health": 100,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": new GameText("branch"),
                    "health": 300,
                    "colour": 348,
                    "size": 200
                },
                {
                    "id": new GameText("branch"),
                    "health": 600,
                    "colour": 336,
                    "size": 300
                },
                {
                    "id": new GameText("branch"),
                    "health": 1200,
                    "colour": 324,
                    "size": 400
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(4, <BreedingTerritoryFightModel>{
            "image": "1bg.png",
            "trekReq": 1000,
            "fightPower": 0,
            "enemyAttack": 35,
            "battleName": new GameText("Dr._Def,_phD_MD"),
            "enemies": [
                {
                    "id": new GameText("poopBig"),
                    "health": 5000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("poopBig"),
                    "health": 10,
                    "colour": 0,
                    "size": 100
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(5, <BreedingTerritoryFightModel>{
            "image": "9bg.png",
            "trekReq": 2000,
            "fightPower": 0,
            "enemyAttack": 70,
            "battleName": new GameText("Confetti_Cake_Brigade"),
            "enemies": [
                {
                    "id": new GameText("crabcake"),
                    "health": 200,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("crabcake"),
                    "health": 800,
                    "colour": 70,
                    "size": 300
                },
                {
                    "id": new GameText("crabcake"),
                    "health": 2000,
                    "colour": 140,
                    "size": 300
                },
                {
                    "id": new GameText("crabcake"),
                    "health": 3000,
                    "colour": 210,
                    "size": 300
                },
                {
                    "id": new GameText("crabcake"),
                    "health": 6000,
                    "colour": 280,
                    "size": 300
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(6, <BreedingTerritoryFightModel>{
            "image": "PetFightBG4.png",
            "trekReq": 5000,
            "fightPower": 0,
            "enemyAttack": 150,
            "battleName": new GameText("The_Giant_Grumblo"),
            "enemies": [
                {
                    "id": new GameText("rocky"),
                    "health": 40000,
                    "colour": 15,
                    "size": 600
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(7, <BreedingTerritoryFightModel>{
            "image": "14bg.png",
            "trekReq": 10000,
            "fightPower": 0,
            "enemyAttack": 300,
            "battleName": new GameText("The_Beach_Boys"),
            "enemies": [
                {
                    "id": new GameText("coconut"),
                    "health": 10000,
                    "colour": 200,
                    "size": 200
                },
                {
                    "id": new GameText("coconut"),
                    "health": 50000,
                    "colour": 300,
                    "size": 300
                },
                {
                    "id": new GameText("potato"),
                    "health": 10000,
                    "colour": 200,
                    "size": 200
                },
                {
                    "id": new GameText("potato"),
                    "health": 50000,
                    "colour": 300,
                    "size": 300
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(8, <BreedingTerritoryFightModel>{
            "image": "PetFightBG1.png",
            "trekReq": 20000,
            "fightPower": 0,
            "enemyAttack": 600,
            "battleName": new GameText("The_Sands_of_Time"),
            "enemies": [
                {
                    "id": new GameText("babaHour"),
                    "health": 140000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("sandgiant"),
                    "health": 10000,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": new GameText("sandgiant"),
                    "health": 10000,
                    "colour": 0,
                    "size": 100
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(9, <BreedingTerritoryFightModel>{
            "image": "20bg.png",
            "trekReq": 30000,
            "fightPower": 0,
            "enemyAttack": 1500,
            "battleName": new GameText("The_Dungeoneering_Duo"),
            "enemies": [
                {
                    "id": new GameText("babaMummy"),
                    "health": 200000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("snakeZ"),
                    "health": 500000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(10, <BreedingTerritoryFightModel>{
            "image": "PetFightBG2.png",
            "trekReq": 50000,
            "fightPower": 0,
            "enemyAttack": 5000,
            "battleName": new GameText("The_Stray_Flock"),
            "enemies": [
                {
                    "id": new GameText("sheep"),
                    "health": 200000,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": new GameText("sheep"),
                    "health": 600000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("sheep"),
                    "health": 200000,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": new GameText("sheep"),
                    "health": 600000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("sheep"),
                    "health": 200000,
                    "colour": 0,
                    "size": 100
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(11, <BreedingTerritoryFightModel>{
            "image": "PetFightBG3.png",
            "trekReq": 100000,
            "fightPower": 0,
            "enemyAttack": 15000,
            "battleName": new GameText("The_Permafrost_Brothers"),
            "enemies": [
                {
                    "id": new GameText("bloque"),
                    "health": 1200000,
                    "colour": 30,
                    "size": 400
                },
                {
                    "id": new GameText("snowball"),
                    "health": 1200000,
                    "colour": 50,
                    "size": 400
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(12, <BreedingTerritoryFightModel>{
            "image": "18bg.png",
            "trekReq": 250000,
            "fightPower": 0,
            "enemyAttack": 25000,
            "battleName": new GameText("The_Coolest_Beats"),
            "enemies": [
                {
                    "id": new GameText("speaker"),
                    "health": 1500000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("speaker"),
                    "health": 1500000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("iceknight"),
                    "health": 5000000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(13, <BreedingTerritoryFightModel>{
            "image": "17bg.png",
            "trekReq": 500000,
            "fightPower": 0,
            "enemyAttack": 40000,
            "battleName": new GameText("The_Cursed_Shepherd_Boy"),
            "enemies": [
                {
                    "id": new GameText("ram"),
                    "health": 2000000,
                    "colour": 0,
                    "size": 100
                },
                {
                    "id": new GameText("ram"),
                    "health": 5000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("skele2"),
                    "health": 12000000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("ram"),
                    "health": 5000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ram"),
                    "health": 3000000,
                    "colour": 0,
                    "size": 100
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(14, <BreedingTerritoryFightModel>{
            "image": "PetFightBGz.png",
            "trekReq": 800000,
            "fightPower": 77000,
            "enemyAttack": 1,
            "battleName": new GameText("BRuh"),
            "enemies": [
                {
                    "id": new GameText("shovelR"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("shovelR"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("shovelR"),
                    "health": 125,
                    "colour": 0,
                    "size": 300
                }
            ],
            "placeholder": true
        }),
        new BreedingTerritoryFightBase(15, <BreedingTerritoryFightModel>{
            "image": "8bg.png",
            "trekReq": 1250000,
            "fightPower": 0,
            "enemyAttack": 75000,
            "battleName": new GameText("The_Blue_Jeans_Group"),
            "enemies": [
                {
                    "id": new GameText("demonP"),
                    "health": 5000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": new GameText("demonP"),
                    "health": 10000000,
                    "colour": 300,
                    "size": 200
                },
                {
                    "id": new GameText("demonP"),
                    "health": 15000000,
                    "colour": 270,
                    "size": 200
                },
                {
                    "id": new GameText("demonP"),
                    "health": 20000000,
                    "colour": 250,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(16, <BreedingTerritoryFightModel>{
            "image": "21bg.png",
            "trekReq": 1500000,
            "fightPower": 0,
            "enemyAttack": 110000,
            "battleName": new GameText("The_Big_Fissure_Wurm"),
            "enemies": [
                {
                    "id": new GameText("w4b5"),
                    "health": 10000000,
                    "colour": 0,
                    "size": 500
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(17, <BreedingTerritoryFightModel>{
            "image": "22bg.png",
            "trekReq": 3000000,
            "fightPower": 0,
            "enemyAttack": 150000,
            "battleName": new GameText("Calamity_Clammies"),
            "enemies": [
                {
                    "id": new GameText("w4c1"),
                    "health": 25000000,
                    "colour": 120,
                    "size": 400
                },
                {
                    "id": new GameText("w4c1"),
                    "health": 25000000,
                    "colour": 240,
                    "size": 500
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(18, <BreedingTerritoryFightModel>{
            "image": "24bg.png",
            "trekReq": 5000000,
            "fightPower": 0,
            "enemyAttack": 200000,
            "battleName": new GameText("The_Suggma_Ballers"),
            "enemies": [
                {
                    "id": new GameText("w5a1"),
                    "health": 40000000,
                    "colour": 0,
                    "size": 400
                },
                {
                    "id": new GameText("w5a1"),
                    "health": 40000000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("w5a1"),
                    "health": 40000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w5a1"),
                    "health": 40000000,
                    "colour": 0,
                    "size": 300
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(19, <BreedingTerritoryFightModel>{
            "image": "25bg.png",
            "trekReq": 10000000,
            "fightPower": 0,
            "enemyAttack": 250000,
            "battleName": new GameText("The_Juicer_Gang"),
            "enemies": [
                {
                    "id": new GameText("w5b3"),
                    "health": 60000000,
                    "colour": 80,
                    "size": 200
                },
                {
                    "id": new GameText("w5b3"),
                    "health": 60000000,
                    "colour": 160,
                    "size": 200
                },
                {
                    "id": new GameText("w5b3"),
                    "health": 60000000,
                    "colour": 220,
                    "size": 200
                },
                {
                    "id": new GameText("w5b3"),
                    "health": 60000000,
                    "colour": 300,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(20, <BreedingTerritoryFightModel>{
            "image": "3bg.png",
            "trekReq": 15000000,
            "fightPower": 0,
            "enemyAttack": 300000,
            "battleName": new GameText("The_Ultrawurm_et_All"),
            "enemies": [
                {
                    "id": new GameText("w5c2"),
                    "health": 90000000,
                    "colour": 180,
                    "size": 400
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 90000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 90000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 90000000,
                    "colour": 30,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 90000000,
                    "colour": 300,
                    "size": 300
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(21, <BreedingTerritoryFightModel>{
            "image": "27bg.png",
            "trekReq": 50000000,
            "fightPower": 0,
            "enemyAttack": 500000,
            "battleName": new GameText("The_Dihydrogen_Monoxiders"),
            "enemies": [
                {
                    "id": new GameText("w6a1"),
                    "health": 200000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w6a1"),
                    "health": 200000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w6a3"),
                    "health": 200000000,
                    "colour": 0,
                    "size": 300
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(22, <BreedingTerritoryFightModel>{
            "image": "28bg.png",
            "trekReq": 100000000,
            "fightPower": 0,
            "enemyAttack": 700000,
            "battleName": new GameText("Mama_Mia_and_the_Babbies"),
            "enemies": [
                {
                    "id": new GameText("w6b3"),
                    "health": 700000000,
                    "colour": 0,
                    "size": 400
                },
                {
                    "id": new GameText("w6a4"),
                    "health": 700000000,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("w6a4"),
                    "health": 200000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w6a4"),
                    "health": 100000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w6a4"),
                    "health": 1000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(23, <BreedingTerritoryFightModel>{
            "image": "29bg.png",
            "trekReq": 300000000,
            "fightPower": 0,
            "enemyAttack": 1000000,
            "battleName": new GameText("Mr_Johnson's_Pottery_Class"),
            "enemies": [
                {
                    "id": new GameText("w6c1"),
                    "health": 1500000000,
                    "colour": 0,
                    "size": 500
                },
                {
                    "id": new GameText("w6c1"),
                    "health": 700000000,
                    "colour": 40,
                    "size": 200
                },
                {
                    "id": new GameText("w6c1"),
                    "health": 500000000,
                    "colour": 230,
                    "size": 200
                },
                {
                    "id": new GameText("w6c1"),
                    "health": 300000000,
                    "colour": 110,
                    "size": 300
                },
                {
                    "id": new GameText("w6c1"),
                    "health": 200000000,
                    "colour": 290,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(24, <BreedingTerritoryFightModel>{
            "image": "29bg.png",
            "trekReq": 500000000,
            "fightPower": 0,
            "enemyAttack": 1500000,
            "battleName": new GameText("Green_Eggs_and_BLAM"),
            "enemies": [
                {
                    "id": new GameText("w6d1"),
                    "health": 4000000000,
                    "colour": 65,
                    "size": 600
                },
                {
                    "id": new GameText("w6d1"),
                    "health": 1000000000,
                    "colour": 85,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(25, <BreedingTerritoryFightModel>{
            "image": "32bg.png",
            "trekReq": 1000000000,
            "fightPower": 0,
            "enemyAttack": 2100000,
            "battleName": new GameText("The_Doodling_School"),
            "enemies": [
                {
                    "id": new GameText("w7a2"),
                    "health": 25000000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w7a2"),
                    "health": 25000000000,
                    "colour": 340,
                    "size": 200
                },
                {
                    "id": new GameText("w7a2"),
                    "health": 25000000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": new GameText("w7a2"),
                    "health": 25000000000,
                    "colour": 320,
                    "size": 200
                },
                {
                    "id": new GameText("w7a2"),
                    "health": 25000000000,
                    "colour": 310,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(26, <BreedingTerritoryFightModel>{
            "image": "33bg.png",
            "trekReq": 1500000000,
            "fightPower": 0,
            "enemyAttack": 3000000,
            "battleName": new GameText("The_Koi_Gee_Biv_Crew"),
            "enemies": [
                {
                    "id": new GameText("w7b1"),
                    "health": 50000000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w7b1"),
                    "health": 60000000000,
                    "colour": 90,
                    "size": 200
                },
                {
                    "id": new GameText("w7b1"),
                    "health": 120000000000,
                    "colour": 150,
                    "size": 200
                },
                {
                    "id": new GameText("w7b1"),
                    "health": 170000000000,
                    "colour": 210,
                    "size": 200
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(27, <BreedingTerritoryFightModel>{
            "image": "3bg.png",
            "trekReq": 1300000000,
            "fightPower": 0,
            "enemyAttack": 2500000,
            "battleName": new GameText("Filler_Filler"),
            "enemies": [
                {
                    "id": new GameText("w5c1"),
                    "health": 1000000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 2500000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 4000000000,
                    "colour": 30,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 6000000000,
                    "colour": 300,
                    "size": 300
                },
                {
                    "id": new GameText("w5c2"),
                    "health": 50000000000,
                    "colour": 180,
                    "size": 400
                }
            ],
            "placeholder": false
        }),
        new BreedingTerritoryFightBase(28, <BreedingTerritoryFightModel>{
            "image": "3bg.png",
            "trekReq": 1300000000,
            "fightPower": 0,
            "enemyAttack": 2500000,
            "battleName": new GameText("Filler_Filler"),
            "enemies": [
                {
                    "id": new GameText("w5c1"),
                    "health": 1000000000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 2500000000,
                    "colour": 330,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 4000000000,
                    "colour": 30,
                    "size": 200
                },
                {
                    "id": new GameText("w5c1"),
                    "health": 6000000000,
                    "colour": 300,
                    "size": 300
                },
                {
                    "id": new GameText("w5c2"),
                    "health": 50000000000,
                    "colour": 180,
                    "size": 400
                }
            ],
            "placeholder": false
        })    
]
}
