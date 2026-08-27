import { SubTableModel } from '../model/subTableModel';
import { SubTableSourceModel } from '../model/subTableSourceModel';

export class SubTableBase { constructor(public index: number, public data: SubTableModel) { } }



export const initSubTableRepo = () => {
    return [    
        new SubTableBase(0, <SubTableModel>{
            "name": "DropTable1",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.6,
                    "quantity": 1
                },
                {
                    "name": "mushG",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "mushR",
                    "chance": 0.0052,
                    "quantity": 1
                },
                {
                    "name": "frogG",
                    "chance": 0.0038,
                    "quantity": 1
                },
                {
                    "name": "beanG",
                    "chance": 0.0045,
                    "quantity": 1
                },
                {
                    "name": "babayaga",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "wolfA",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "wolfB",
                    "chance": 1,
                    "quantity": 4
                },
                {
                    "name": "ChestA1",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(1, <SubTableModel>{
            "name": "DropTable2",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "slimeG",
                    "chance": 0.004,
                    "quantity": 1
                },
                {
                    "name": "snakeG",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "carrotO",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "babayaga",
                    "chance": 1,
                    "quantity": 1
                },
                {
                    "name": "wolfA",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "wolfB",
                    "chance": 1,
                    "quantity": 4
                },
                {
                    "name": "ChestB1",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(2, <SubTableModel>{
            "name": "DropTable3",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.4,
                    "quantity": 1
                },
                {
                    "name": "goblinG",
                    "chance": 0.004,
                    "quantity": 1
                },
                {
                    "name": "plank",
                    "chance": 0.0045,
                    "quantity": 1
                },
                {
                    "name": "frogBIG",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "babayaga",
                    "chance": 1,
                    "quantity": 0.5
                },
                {
                    "name": "poopBig",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "slimeB",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "wolfA",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "wolfB",
                    "chance": 1,
                    "quantity": 4
                },
                {
                    "name": "wolfC",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestC1",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(3, <SubTableModel>{
            "name": "DropTable4",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.6,
                    "quantity": 1
                },
                {
                    "name": "Copper",
                    "chance": 0.0065,
                    "quantity": 1
                },
                {
                    "name": "Iron",
                    "chance": 0.007,
                    "quantity": 1
                },
                {
                    "name": "Gold",
                    "chance": 0.0075,
                    "quantity": 1
                },
                {
                    "name": "Plat",
                    "chance": 0.0077,
                    "quantity": 1
                },
                {
                    "name": "Dementia",
                    "chance": 0.0082,
                    "quantity": 1
                },
                {
                    "name": "Void",
                    "chance": 0.009,
                    "quantity": 2
                },
                {
                    "name": "Lustre",
                    "chance": 0.0095,
                    "quantity": 2
                },
                {
                    "name": "Starfire",
                    "chance": 0.011,
                    "quantity": 2
                },
                {
                    "name": "Dreadlo",
                    "chance": 0.013,
                    "quantity": 2
                },
                {
                    "name": "Marble",
                    "chance": 0.014,
                    "quantity": 2
                },
                {
                    "name": "Godshard",
                    "chance": 0.015,
                    "quantity": 2
                },
                {
                    "name": "Prehistrium",
                    "chance": 0.015,
                    "quantity": 2
                },
                {
                    "name": "Motherlode",
                    "chance": 1e-08,
                    "quantity": 2
                },
                {
                    "name": "Bug14",
                    "chance": 1e-08,
                    "quantity": 2
                },
                {
                    "name": "MotherlodeTREE",
                    "chance": 1e-08,
                    "quantity": 2
                },
                {
                    "name": "MotherlodeFISH",
                    "chance": 1e-08,
                    "quantity": 2
                },
                {
                    "name": "Spelunking0",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking1",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking2",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking3",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking4",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking5",
                    "chance": 0,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(4, <SubTableModel>{
            "name": "DropTable5",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "OakTree",
                    "chance": 0.008,
                    "quantity": 1
                },
                {
                    "name": "BirchTree",
                    "chance": 0.0085,
                    "quantity": 1
                },
                {
                    "name": "JungleTree",
                    "chance": 0.009,
                    "quantity": 1
                },
                {
                    "name": "ForestTree",
                    "chance": 0.0095,
                    "quantity": 1
                },
                {
                    "name": "StumpTree",
                    "chance": 0.0102,
                    "quantity": 1
                },
                {
                    "name": "ToiletTree",
                    "chance": 0.0106,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(5, <SubTableModel>{
            "name": "DropTable5b",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Crystal2",
                    "chance": 1,
                    "quantity": 3
                },
                {
                    "name": "mushW",
                    "chance": 0.002,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(6, <SubTableModel>{
            "name": "DropTable6",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.6,
                    "quantity": 1
                },
                {
                    "name": "jarSand",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "mimicA",
                    "chance": 0.0032,
                    "quantity": 1
                },
                {
                    "name": "crabcake",
                    "chance": 0.0036,
                    "quantity": 1
                },
                {
                    "name": "babaHour",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "Boss2A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestA2",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(7, <SubTableModel>{
            "name": "DropTable7",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "shovelR",
                    "chance": 0.0032,
                    "quantity": 1
                },
                {
                    "name": "coconut",
                    "chance": 0.0032,
                    "quantity": 1
                },
                {
                    "name": "sandcastle",
                    "chance": 0.0035,
                    "quantity": 1
                },
                {
                    "name": "pincermin",
                    "chance": 0.0037,
                    "quantity": 1
                },
                {
                    "name": "potato",
                    "chance": 0.0039,
                    "quantity": 1
                },
                {
                    "name": "Boss2A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss2B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestB2",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(8, <SubTableModel>{
            "name": "DropTable8",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.4,
                    "quantity": 1
                },
                {
                    "name": "steak",
                    "chance": 0.0032,
                    "quantity": 1
                },
                {
                    "name": "moonman",
                    "chance": 0.0035,
                    "quantity": 1
                },
                {
                    "name": "sandgiant",
                    "chance": 0.0037,
                    "quantity": 1
                },
                {
                    "name": "snailZ",
                    "chance": 0.0039,
                    "quantity": 1
                },
                {
                    "name": "Boss2A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss2B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss2C",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestC2",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(9, <SubTableModel>{
            "name": "DropTable9",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.6,
                    "quantity": 1
                },
                {
                    "name": "FishSmall",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "FishMed",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "FishBig",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "FishEquinox",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish1",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish2",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish3",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish4",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish5",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish6",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish7",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish8",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish9",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish10",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish11",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish12",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish13",
                    "chance": 0.012,
                    "quantity": 1
                },
                {
                    "name": "Fish14",
                    "chance": 0.012,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(10, <SubTableModel>{
            "name": "DropTable11",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "PalmTree",
                    "chance": 0.015,
                    "quantity": 2
                }
            ]
        }),
        new SubTableBase(11, <SubTableModel>{
            "name": "DropTable5c",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 1,
                    "quantity": 3
                }
            ]
        }),
        new SubTableBase(12, <SubTableModel>{
            "name": "DropTable14",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.6,
                    "quantity": 1
                },
                {
                    "name": "sheep",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "flake",
                    "chance": 0.0028,
                    "quantity": 1
                },
                {
                    "name": "stache",
                    "chance": 0.0031,
                    "quantity": 1
                },
                {
                    "name": "skele",
                    "chance": 0.01,
                    "quantity": 1
                },
                {
                    "name": "Boss3A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestA3",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(13, <SubTableModel>{
            "name": "DropTable15",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "bloque",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "mamoth",
                    "chance": 0.0027,
                    "quantity": 1
                },
                {
                    "name": "snowball",
                    "chance": 0.0029,
                    "quantity": 1
                },
                {
                    "name": "penguin",
                    "chance": 0.0031,
                    "quantity": 1
                },
                {
                    "name": "thermostat",
                    "chance": 0.0033,
                    "quantity": 1
                },
                {
                    "name": "Boss3A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss3B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestB3",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(14, <SubTableModel>{
            "name": "DropTable16",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.4,
                    "quantity": 1
                },
                {
                    "name": "ram",
                    "chance": 0.0034,
                    "quantity": 1
                },
                {
                    "name": "glass",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "snakeB",
                    "chance": 0.0028,
                    "quantity": 1
                },
                {
                    "name": "speaker",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "eye",
                    "chance": 0.0032,
                    "quantity": 1
                },
                {
                    "name": "skele2",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "Boss3A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss3B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss3C",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestC3",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(15, <SubTableModel>{
            "name": "DropTable17",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.6,
                    "quantity": 1
                },
                {
                    "name": "SaharanFoal",
                    "chance": 0.0089,
                    "quantity": 1
                },
                {
                    "name": "Tree7",
                    "chance": 0.0089,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(16, <SubTableModel>{
            "name": "DropTable18",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "Bug5",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug6",
                    "chance": 0.015,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(17, <SubTableModel>{
            "name": "DropTable19",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.6,
                    "quantity": 1
                },
                {
                    "name": "Boss4A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss4B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss4C",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "mushP",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w4a2",
                    "chance": 0.0028,
                    "quantity": 1
                },
                {
                    "name": "w4a3",
                    "chance": 0.0031,
                    "quantity": 1
                },
                {
                    "name": "demonP",
                    "chance": 0.0034,
                    "quantity": 1
                },
                {
                    "name": "ChestA4",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(18, <SubTableModel>{
            "name": "DropTable20",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "Boss4A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss4B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss4C",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "w4b2",
                    "chance": 0.0027,
                    "quantity": 1
                },
                {
                    "name": "w4b1",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w4b3",
                    "chance": 0.0029,
                    "quantity": 1
                },
                {
                    "name": "w4b4",
                    "chance": 0.0031,
                    "quantity": 1
                },
                {
                    "name": "w4b5",
                    "chance": 0.0033,
                    "quantity": 1
                },
                {
                    "name": "ChestB4",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(19, <SubTableModel>{
            "name": "DropTable21",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.4,
                    "quantity": 1
                },
                {
                    "name": "Boss4A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss4B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss4C",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "w4c1",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w4c2",
                    "chance": 0.0028,
                    "quantity": 1
                },
                {
                    "name": "w4c3",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "w4c4",
                    "chance": 0.0032,
                    "quantity": 1
                },
                {
                    "name": "ChestC4",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(20, <SubTableModel>{
            "name": "DropTable22",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.4,
                    "quantity": 1
                },
                {
                    "name": "AlienTree",
                    "chance": 0.00815,
                    "quantity": 2
                },
                {
                    "name": "Tree8",
                    "chance": 0.0089,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(21, <SubTableModel>{
            "name": "DropTable25",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.3,
                    "quantity": 1
                },
                {
                    "name": "w5a1",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w5a2",
                    "chance": 0.0028,
                    "quantity": 1
                },
                {
                    "name": "w5a3",
                    "chance": 0.0031,
                    "quantity": 1
                },
                {
                    "name": "w5a4",
                    "chance": 0.0034,
                    "quantity": 1
                },
                {
                    "name": "w5a5",
                    "chance": 0.0037,
                    "quantity": 1
                },
                {
                    "name": "Boss5A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss5B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss5C",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestA5",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(22, <SubTableModel>{
            "name": "DropTable26",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.2,
                    "quantity": 1
                },
                {
                    "name": "w5b1",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w5b2",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w5b3",
                    "chance": 0.0029,
                    "quantity": 1
                },
                {
                    "name": "w5b4",
                    "chance": 0.0031,
                    "quantity": 1
                },
                {
                    "name": "w5b5",
                    "chance": 0.0033,
                    "quantity": 1
                },
                {
                    "name": "w5b6",
                    "chance": 0.0035,
                    "quantity": 1
                },
                {
                    "name": "Boss5A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss5B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestB5",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(23, <SubTableModel>{
            "name": "DropTable27",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.17,
                    "quantity": 1
                },
                {
                    "name": "w5c1",
                    "chance": 0.0028,
                    "quantity": 1
                },
                {
                    "name": "w5c2",
                    "chance": 0.0035,
                    "quantity": 1
                },
                {
                    "name": "Boss5A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss5B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "ChestC5",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(24, <SubTableModel>{
            "name": "DropTable28",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.17,
                    "quantity": 1
                },
                {
                    "name": "Tree10",
                    "chance": 0.0089,
                    "quantity": 1
                },
                {
                    "name": "Tree11",
                    "chance": 0.0089,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(25, <SubTableModel>{
            "name": "DropTable29",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.3,
                    "quantity": 1
                },
                {
                    "name": "w6a1",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w6a2",
                    "chance": 0.0028,
                    "quantity": 1
                },
                {
                    "name": "w6a3",
                    "chance": 0.0031,
                    "quantity": 1
                },
                {
                    "name": "w6a4",
                    "chance": 0.0034,
                    "quantity": 1
                },
                {
                    "name": "w6a5",
                    "chance": 0.0037,
                    "quantity": 1
                },
                {
                    "name": "ChestA6",
                    "chance": 1,
                    "quantity": 1
                },
                {
                    "name": "ChestB6",
                    "chance": 1,
                    "quantity": 1
                },
                {
                    "name": "ChestC6",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(26, <SubTableModel>{
            "name": "DropTable30",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.2,
                    "quantity": 1
                },
                {
                    "name": "w6b1",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w6b2",
                    "chance": 0.0025,
                    "quantity": 1
                },
                {
                    "name": "w6b3",
                    "chance": 0.0029,
                    "quantity": 1
                },
                {
                    "name": "w6b4",
                    "chance": 0.0031,
                    "quantity": 1
                },
                {
                    "name": "Boss6",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6C",
                    "chance": 1,
                    "quantity": 2
                }
            ]
        }),
        new SubTableBase(27, <SubTableModel>{
            "name": "DropTable31",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.17,
                    "quantity": 1
                },
                {
                    "name": "w6c1",
                    "chance": 0.0033,
                    "quantity": 1
                },
                {
                    "name": "w6c2",
                    "chance": 0.0035,
                    "quantity": 1
                },
                {
                    "name": "Boss6",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6C",
                    "chance": 1,
                    "quantity": 2
                }
            ]
        }),
        new SubTableBase(28, <SubTableModel>{
            "name": "DropTable32",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.17,
                    "quantity": 1
                },
                {
                    "name": "w6d1",
                    "chance": 0.0028,
                    "quantity": 1
                },
                {
                    "name": "w6d2",
                    "chance": 0.0035,
                    "quantity": 1
                },
                {
                    "name": "w6d3",
                    "chance": 0.0035,
                    "quantity": 1
                },
                {
                    "name": "Boss6",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6A",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6B",
                    "chance": 1,
                    "quantity": 2
                },
                {
                    "name": "Boss6C",
                    "chance": 1,
                    "quantity": 2
                }
            ]
        }),
        new SubTableBase(29, <SubTableModel>{
            "name": "DropTable33",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.17,
                    "quantity": 1
                },
                {
                    "name": "Tree12",
                    "chance": 0.0089,
                    "quantity": 1
                },
                {
                    "name": "Tree13",
                    "chance": 0.0089,
                    "quantity": 1
                },
                {
                    "name": "Tree14",
                    "chance": 0.0089,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(30, <SubTableModel>{
            "name": "DropTable34",
            "sources": [
                {
                    "name": "Crystal6",
                    "chance": 0.01,
                    "quantity": 1
                },
                {
                    "name": "w7a1",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a2",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a3",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a4",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a5",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a7",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a8",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a9",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a10",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a11",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7a12",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b1",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b2",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b3",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b4",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b5",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b6",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b7",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b8",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b9",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b10",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b11",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7b12",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w7d1",
                    "chance": 0.0025,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(31, <SubTableModel>{
            "name": "DropTable3c",
            "sources": [
                {
                    "name": "mushW",
                    "chance": 0.007,
                    "quantity": 1
                },
                {
                    "name": "branch",
                    "chance": 0.0057,
                    "quantity": 1
                },
                {
                    "name": "acorn",
                    "chance": 0.0065,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(32, <SubTableModel>{
            "name": "DropTable3b",
            "sources": [
                {
                    "name": "poopSmall",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "ratB",
                    "chance": 0.006,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(33, <SubTableModel>{
            "name": "DropTable13",
            "sources": [
                {
                    "name": "babaHour",
                    "chance": 0.4,
                    "quantity": 1
                },
                {
                    "name": "babaMummy",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "mini3a",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "mini4a",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "mini5a",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "mini6a",
                    "chance": 0.5,
                    "quantity": 1
                },
                {
                    "name": "GiantMobzz69",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(34, <SubTableModel>{
            "name": "DropTable39",
            "sources": [
                {
                    "name": "caveD",
                    "chance": 1,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(35, <SubTableModel>{
            "name": "DropTable12",
            "sources": [
                {
                    "name": "Bug1",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug2",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug3",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug4",
                    "chance": 0.015,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(36, <SubTableModel>{
            "name": "DropTable23",
            "sources": [
                {
                    "name": "Bug7",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug8",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug9",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug10",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug11",
                    "chance": 1e-08,
                    "quantity": 1
                },
                {
                    "name": "Bug12",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug13",
                    "chance": 0.015,
                    "quantity": 1
                },
                {
                    "name": "Bug15",
                    "chance": 0.015,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(37, <SubTableModel>{
            "name": "SuperDropTable1",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.0024,
                    "quantity": 1
                },
                {
                    "name": "mushG",
                    "chance": 1.2e-05,
                    "quantity": 1
                },
                {
                    "name": "mushR",
                    "chance": 2.08e-05,
                    "quantity": 1
                },
                {
                    "name": "frogG",
                    "chance": 1.52e-05,
                    "quantity": 1
                },
                {
                    "name": "beanG",
                    "chance": 1.8e-05,
                    "quantity": 1
                },
                {
                    "name": "babayaga",
                    "chance": 0.004,
                    "quantity": 2
                },
                {
                    "name": "wolfA",
                    "chance": 0.004,
                    "quantity": 2
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 0.004,
                    "quantity": 2
                },
                {
                    "name": "wolfB",
                    "chance": 0.004,
                    "quantity": 4
                },
                {
                    "name": "ChestA1",
                    "chance": 0.004,
                    "quantity": 1
                },
                {
                    "name": "Crystal0",
                    "chance": 0.00225,
                    "quantity": 1
                },
                {
                    "name": "slimeG",
                    "chance": 1.8e-05,
                    "quantity": 1
                },
                {
                    "name": "snakeG",
                    "chance": 2.2499999999999998e-05,
                    "quantity": 1
                },
                {
                    "name": "carrotO",
                    "chance": 2.7e-05,
                    "quantity": 1
                },
                {
                    "name": "babayaga",
                    "chance": 0.0045,
                    "quantity": 1
                },
                {
                    "name": "wolfA",
                    "chance": 0.0045,
                    "quantity": 2
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 0.0045,
                    "quantity": 2
                },
                {
                    "name": "wolfB",
                    "chance": 0.0045,
                    "quantity": 4
                },
                {
                    "name": "ChestB1",
                    "chance": 0.0045,
                    "quantity": 1
                },
                {
                    "name": "Crystal0",
                    "chance": 0.002,
                    "quantity": 1
                },
                {
                    "name": "goblinG",
                    "chance": 2e-05,
                    "quantity": 1
                },
                {
                    "name": "plank",
                    "chance": 2.2499999999999998e-05,
                    "quantity": 1
                },
                {
                    "name": "frogBIG",
                    "chance": 2.5e-05,
                    "quantity": 1
                },
                {
                    "name": "babayaga",
                    "chance": 0.005,
                    "quantity": 0.5
                },
                {
                    "name": "poopBig",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "slimeB",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "wolfA",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "wolfB",
                    "chance": 0.005,
                    "quantity": 4
                },
                {
                    "name": "wolfC",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "ChestC1",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "poopSmall",
                    "chance": 3.2999999999999996e-05,
                    "quantity": 1
                },
                {
                    "name": "ratB",
                    "chance": 3.2999999999999996e-05,
                    "quantity": 1
                },
                {
                    "name": "mushW",
                    "chance": 3.85e-05,
                    "quantity": 1
                },
                {
                    "name": "branch",
                    "chance": 3.1349999999999996e-05,
                    "quantity": 1
                },
                {
                    "name": "acorn",
                    "chance": 3.5749999999999995e-05,
                    "quantity": 1
                },
                {
                    "name": "Crystal0",
                    "chance": 0.0036,
                    "quantity": 1
                },
                {
                    "name": "Copper",
                    "chance": 3.9e-05,
                    "quantity": 1
                },
                {
                    "name": "Iron",
                    "chance": 4.2000000000000004e-05,
                    "quantity": 1
                },
                {
                    "name": "Gold",
                    "chance": 4.4999999999999996e-05,
                    "quantity": 1
                },
                {
                    "name": "Plat",
                    "chance": 4.6200000000000005e-05,
                    "quantity": 1
                },
                {
                    "name": "Dementia",
                    "chance": 4.92e-05,
                    "quantity": 1
                },
                {
                    "name": "Void",
                    "chance": 5.4e-05,
                    "quantity": 2
                },
                {
                    "name": "Lustre",
                    "chance": 5.7e-05,
                    "quantity": 2
                },
                {
                    "name": "Starfire",
                    "chance": 6.599999999999999e-05,
                    "quantity": 2
                },
                {
                    "name": "Dreadlo",
                    "chance": 7.8e-05,
                    "quantity": 2
                },
                {
                    "name": "Marble",
                    "chance": 8.400000000000001e-05,
                    "quantity": 2
                },
                {
                    "name": "Godshard",
                    "chance": 8.999999999999999e-05,
                    "quantity": 2
                },
                {
                    "name": "Prehistrium",
                    "chance": 8.999999999999999e-05,
                    "quantity": 2
                },
                {
                    "name": "Motherlode",
                    "chance": 6e-11,
                    "quantity": 2
                },
                {
                    "name": "Bug14",
                    "chance": 6e-11,
                    "quantity": 2
                },
                {
                    "name": "MotherlodeTREE",
                    "chance": 6e-11,
                    "quantity": 2
                },
                {
                    "name": "MotherlodeFISH",
                    "chance": 6e-11,
                    "quantity": 2
                },
                {
                    "name": "Spelunking0",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking1",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking2",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking3",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking4",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Spelunking5",
                    "chance": 0,
                    "quantity": 1
                },
                {
                    "name": "Crystal0",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "OakTree",
                    "chance": 4.8e-05,
                    "quantity": 1
                },
                {
                    "name": "BirchTree",
                    "chance": 5.1000000000000006e-05,
                    "quantity": 1
                },
                {
                    "name": "JungleTree",
                    "chance": 5.4e-05,
                    "quantity": 1
                },
                {
                    "name": "ForestTree",
                    "chance": 5.7e-05,
                    "quantity": 1
                },
                {
                    "name": "StumpTree",
                    "chance": 6.120000000000001e-05,
                    "quantity": 1
                },
                {
                    "name": "ToiletTree",
                    "chance": 6.36e-05,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(38, <SubTableModel>{
            "name": "SuperDropTable2",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.0036,
                    "quantity": 1
                },
                {
                    "name": "jarSand",
                    "chance": 1.8e-05,
                    "quantity": 1
                },
                {
                    "name": "mimicA",
                    "chance": 1.9200000000000003e-05,
                    "quantity": 1
                },
                {
                    "name": "crabcake",
                    "chance": 2.16e-05,
                    "quantity": 1
                },
                {
                    "name": "babaHour",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "Boss2A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "ChestA2",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal1",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "shovelR",
                    "chance": 1.9200000000000003e-05,
                    "quantity": 1
                },
                {
                    "name": "coconut",
                    "chance": 1.9200000000000003e-05,
                    "quantity": 1
                },
                {
                    "name": "sandcastle",
                    "chance": 2.1000000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "pincermin",
                    "chance": 2.22e-05,
                    "quantity": 1
                },
                {
                    "name": "potato",
                    "chance": 2.34e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss2A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss2B",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "ChestB2",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal1",
                    "chance": 0.0024000000000000002,
                    "quantity": 1
                },
                {
                    "name": "steak",
                    "chance": 1.9200000000000003e-05,
                    "quantity": 1
                },
                {
                    "name": "moonman",
                    "chance": 2.1000000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "sandgiant",
                    "chance": 2.22e-05,
                    "quantity": 1
                },
                {
                    "name": "snailZ",
                    "chance": 2.34e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss2A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss2B",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss2C",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "ChestC2",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal1",
                    "chance": 0.0036,
                    "quantity": 1
                },
                {
                    "name": "FishSmall",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "FishMed",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "FishBig",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "FishEquinox",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish1",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish2",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish3",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish4",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish5",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish6",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish7",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish8",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish9",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish10",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish11",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish12",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish13",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Fish14",
                    "chance": 7.2e-05,
                    "quantity": 1
                },
                {
                    "name": "Crystal1",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "PalmTree",
                    "chance": 8.999999999999999e-05,
                    "quantity": 2
                },
                {
                    "name": "Bug1",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug2",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug3",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug4",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(39, <SubTableModel>{
            "name": "SuperDropTable3",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.0036,
                    "quantity": 1
                },
                {
                    "name": "sheep",
                    "chance": 1.5e-05,
                    "quantity": 1
                },
                {
                    "name": "flake",
                    "chance": 1.6800000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "stache",
                    "chance": 1.8599999999999998e-05,
                    "quantity": 1
                },
                {
                    "name": "skele",
                    "chance": 6e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss3A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "ChestA3",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal2",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "bloque",
                    "chance": 1.5e-05,
                    "quantity": 1
                },
                {
                    "name": "mamoth",
                    "chance": 1.62e-05,
                    "quantity": 1
                },
                {
                    "name": "snowball",
                    "chance": 1.74e-05,
                    "quantity": 1
                },
                {
                    "name": "penguin",
                    "chance": 1.8599999999999998e-05,
                    "quantity": 1
                },
                {
                    "name": "thermostat",
                    "chance": 1.98e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss3A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss3B",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "ChestB3",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal2",
                    "chance": 0.0024000000000000002,
                    "quantity": 1
                },
                {
                    "name": "ram",
                    "chance": 2.0399999999999998e-05,
                    "quantity": 1
                },
                {
                    "name": "glass",
                    "chance": 1.5e-05,
                    "quantity": 1
                },
                {
                    "name": "snakeB",
                    "chance": 1.6800000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "speaker",
                    "chance": 1.8e-05,
                    "quantity": 1
                },
                {
                    "name": "eye",
                    "chance": 1.9200000000000003e-05,
                    "quantity": 1
                },
                {
                    "name": "skele2",
                    "chance": 3e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss3A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss3B",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss3C",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "ChestC3",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal2",
                    "chance": 0.0036,
                    "quantity": 1
                },
                {
                    "name": "SaharanFoal",
                    "chance": 5.3400000000000004e-05,
                    "quantity": 1
                },
                {
                    "name": "Tree7",
                    "chance": 5.3400000000000004e-05,
                    "quantity": 1
                },
                {
                    "name": "Crystal2",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "Bug5",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug6",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(40, <SubTableModel>{
            "name": "SuperDropTable4",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.0036,
                    "quantity": 1
                },
                {
                    "name": "Boss4A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss4B",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss4C",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "mushP",
                    "chance": 1.5e-05,
                    "quantity": 1
                },
                {
                    "name": "w4a2",
                    "chance": 1.6800000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "w4a3",
                    "chance": 1.8599999999999998e-05,
                    "quantity": 1
                },
                {
                    "name": "demonP",
                    "chance": 2.0399999999999998e-05,
                    "quantity": 1
                },
                {
                    "name": "ChestA4",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal3",
                    "chance": 0.003,
                    "quantity": 1
                },
                {
                    "name": "Boss4A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss4B",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss4C",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "w4b2",
                    "chance": 1.62e-05,
                    "quantity": 1
                },
                {
                    "name": "w4b1",
                    "chance": 1.5e-05,
                    "quantity": 1
                },
                {
                    "name": "w4b3",
                    "chance": 1.74e-05,
                    "quantity": 1
                },
                {
                    "name": "w4b4",
                    "chance": 1.8599999999999998e-05,
                    "quantity": 1
                },
                {
                    "name": "w4b5",
                    "chance": 1.98e-05,
                    "quantity": 1
                },
                {
                    "name": "ChestB4",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal3",
                    "chance": 0.0024000000000000002,
                    "quantity": 1
                },
                {
                    "name": "Boss4A",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss4B",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "Boss4C",
                    "chance": 0.006,
                    "quantity": 2
                },
                {
                    "name": "w4c1",
                    "chance": 1.5e-05,
                    "quantity": 1
                },
                {
                    "name": "w4c2",
                    "chance": 1.6800000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "w4c3",
                    "chance": 1.8e-05,
                    "quantity": 1
                },
                {
                    "name": "w4c4",
                    "chance": 1.9200000000000003e-05,
                    "quantity": 1
                },
                {
                    "name": "ChestC4",
                    "chance": 0.006,
                    "quantity": 1
                },
                {
                    "name": "Crystal3",
                    "chance": 0.0024000000000000002,
                    "quantity": 1
                },
                {
                    "name": "AlienTree",
                    "chance": 4.8899999999999996e-05,
                    "quantity": 2
                },
                {
                    "name": "Tree8",
                    "chance": 5.3400000000000004e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug7",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug8",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug9",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug10",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug11",
                    "chance": 6e-11,
                    "quantity": 1
                },
                {
                    "name": "Bug12",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug13",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                },
                {
                    "name": "Bug15",
                    "chance": 8.999999999999999e-05,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(41, <SubTableModel>{
            "name": "SuperDropTable5",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.0015,
                    "quantity": 1
                },
                {
                    "name": "w5a1",
                    "chance": 1.25e-05,
                    "quantity": 1
                },
                {
                    "name": "w5a2",
                    "chance": 1.4e-05,
                    "quantity": 1
                },
                {
                    "name": "w5a3",
                    "chance": 1.55e-05,
                    "quantity": 1
                },
                {
                    "name": "w5a4",
                    "chance": 1.7e-05,
                    "quantity": 1
                },
                {
                    "name": "w5a5",
                    "chance": 1.8500000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss5A",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss5B",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss5C",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "ChestA5",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "Crystal4",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w5b1",
                    "chance": 1.25e-05,
                    "quantity": 1
                },
                {
                    "name": "w5b2",
                    "chance": 1.25e-05,
                    "quantity": 1
                },
                {
                    "name": "w5b3",
                    "chance": 1.45e-05,
                    "quantity": 1
                },
                {
                    "name": "w5b4",
                    "chance": 1.55e-05,
                    "quantity": 1
                },
                {
                    "name": "w5b5",
                    "chance": 1.65e-05,
                    "quantity": 1
                },
                {
                    "name": "w5b6",
                    "chance": 1.7500000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss5A",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss5B",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "ChestB5",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "Crystal4",
                    "chance": 0.0008500000000000001,
                    "quantity": 1
                },
                {
                    "name": "w5c1",
                    "chance": 1.4e-05,
                    "quantity": 1
                },
                {
                    "name": "w5c2",
                    "chance": 1.7500000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss5A",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss5B",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "ChestC5",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "Crystal4",
                    "chance": 0.00102,
                    "quantity": 1
                },
                {
                    "name": "Tree10",
                    "chance": 5.3400000000000004e-05,
                    "quantity": 1
                },
                {
                    "name": "Tree11",
                    "chance": 5.3400000000000004e-05,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(42, <SubTableModel>{
            "name": "SuperDropTable6",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.0015,
                    "quantity": 1
                },
                {
                    "name": "w6a1",
                    "chance": 1.25e-05,
                    "quantity": 1
                },
                {
                    "name": "w6a2",
                    "chance": 1.4e-05,
                    "quantity": 1
                },
                {
                    "name": "w6a3",
                    "chance": 1.55e-05,
                    "quantity": 1
                },
                {
                    "name": "w6a4",
                    "chance": 1.7e-05,
                    "quantity": 1
                },
                {
                    "name": "w6a5",
                    "chance": 1.8500000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "ChestA6",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "ChestB6",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "ChestC6",
                    "chance": 0.005,
                    "quantity": 1
                },
                {
                    "name": "Crystal5",
                    "chance": 0.001,
                    "quantity": 1
                },
                {
                    "name": "w6b1",
                    "chance": 1.25e-05,
                    "quantity": 1
                },
                {
                    "name": "w6b2",
                    "chance": 1.25e-05,
                    "quantity": 1
                },
                {
                    "name": "w6b3",
                    "chance": 1.45e-05,
                    "quantity": 1
                },
                {
                    "name": "w6b4",
                    "chance": 1.55e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss6",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6A",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6B",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6C",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Crystal5",
                    "chance": 0.0008500000000000001,
                    "quantity": 1
                },
                {
                    "name": "w6c1",
                    "chance": 1.65e-05,
                    "quantity": 1
                },
                {
                    "name": "w6c2",
                    "chance": 1.7500000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss6",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6A",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6B",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6C",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Crystal5",
                    "chance": 0.0008500000000000001,
                    "quantity": 1
                },
                {
                    "name": "w6d1",
                    "chance": 1.4e-05,
                    "quantity": 1
                },
                {
                    "name": "w6d2",
                    "chance": 1.7500000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "w6d3",
                    "chance": 1.7500000000000002e-05,
                    "quantity": 1
                },
                {
                    "name": "Boss6",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6A",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6B",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Boss6C",
                    "chance": 0.005,
                    "quantity": 2
                },
                {
                    "name": "Crystal5",
                    "chance": 0.00102,
                    "quantity": 1
                },
                {
                    "name": "Tree12",
                    "chance": 5.3400000000000004e-05,
                    "quantity": 1
                },
                {
                    "name": "Tree13",
                    "chance": 5.3400000000000004e-05,
                    "quantity": 1
                },
                {
                    "name": "Tree14",
                    "chance": 5.3400000000000004e-05,
                    "quantity": 1
                }
            ]
        }),
        new SubTableBase(43, <SubTableModel>{
            "name": "SuperDropTable7",
            "sources": [
                {
                    "name": "Crystal6",
                    "chance": 5e-05,
                    "quantity": 1
                },
                {
                    "name": "w7a1",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a2",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a3",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a4",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a5",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a7",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a8",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a9",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a10",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a11",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7a12",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b1",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b2",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b3",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b4",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b5",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b6",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b7",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b8",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b9",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b10",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b11",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7b12",
                    "chance": 5e-06,
                    "quantity": 1
                },
                {
                    "name": "w7d1",
                    "chance": 1.25e-05,
                    "quantity": 1
                }
            ]
        })    
]
}
