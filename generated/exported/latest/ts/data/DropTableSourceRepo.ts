import { DropTableSourceEntryModel } from '../model/dropTableSourceEntryModel';
import { DropTableSourceModel } from '../model/dropTableSourceModel';

export class DropTableSourceBase { constructor(public index: number, public data: DropTableSourceModel) { } }



export const initDropTableSourceRepo = () => {
    return [    
        new DropTableSourceBase(0, <DropTableSourceModel>{
            "name": "DropTable1",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.6,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "mushG",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "mushR",
                    "chance": 0.0052,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "frogG",
                    "chance": 0.0038,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "beanG",
                    "chance": 0.0045,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "babayaga",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable1"
                },
                {
                    "name": "wolfA",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable1"
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable1"
                },
                {
                    "name": "wolfB",
                    "chance": 1,
                    "rolls": 4,
                    "through": "DropTable1"
                },
                {
                    "name": "ChestA1",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable1"
                }
            ]
        }),
        new DropTableSourceBase(1, <DropTableSourceModel>{
            "name": "DropTable2",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "slimeG",
                    "chance": 0.004,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "snakeG",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "carrotO",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "babayaga",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "wolfA",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable2"
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable2"
                },
                {
                    "name": "wolfB",
                    "chance": 1,
                    "rolls": 4,
                    "through": "DropTable2"
                },
                {
                    "name": "ChestB1",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable2"
                }
            ]
        }),
        new DropTableSourceBase(2, <DropTableSourceModel>{
            "name": "DropTable3",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.4,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "goblinG",
                    "chance": 0.004,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "plank",
                    "chance": 0.0045,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "frogBIG",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "babayaga",
                    "chance": 1,
                    "rolls": 0.5,
                    "through": "DropTable3"
                },
                {
                    "name": "poopBig",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "slimeB",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "wolfA",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "wolfB",
                    "chance": 1,
                    "rolls": 4,
                    "through": "DropTable3"
                },
                {
                    "name": "wolfC",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "ChestC1",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable3"
                }
            ]
        }),
        new DropTableSourceBase(3, <DropTableSourceModel>{
            "name": "DropTable4",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.6,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Copper",
                    "chance": 0.0065,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Iron",
                    "chance": 0.007,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Gold",
                    "chance": 0.0075,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Plat",
                    "chance": 0.0077,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Dementia",
                    "chance": 0.0082,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Void",
                    "chance": 0.009,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Lustre",
                    "chance": 0.0095,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Starfire",
                    "chance": 0.011,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Dreadlo",
                    "chance": 0.013,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Marble",
                    "chance": 0.014,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Godshard",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Prehistrium",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore1",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore2",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore3",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore4",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore5",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore6",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore7",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore8",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore9",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore10",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore11",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore12",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore13",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore14",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Motherlode",
                    "chance": 1e-08,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Bug14",
                    "chance": 1e-08,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "MotherlodeTREE",
                    "chance": 1e-08,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "MotherlodeFISH",
                    "chance": 1e-08,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking0",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking1",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking2",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking3",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking4",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking5",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking6",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                }
            ]
        }),
        new DropTableSourceBase(4, <DropTableSourceModel>{
            "name": "DropTable5",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "OakTree",
                    "chance": 0.008,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "BirchTree",
                    "chance": 0.0085,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "JungleTree",
                    "chance": 0.009,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "ForestTree",
                    "chance": 0.0095,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "StumpTree",
                    "chance": 0.0102,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "ToiletTree",
                    "chance": 0.0106,
                    "rolls": 1,
                    "through": "DropTable5"
                }
            ]
        }),
        new DropTableSourceBase(5, <DropTableSourceModel>{
            "name": "DropTable5b",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable5b"
                },
                {
                    "name": "Crystal2",
                    "chance": 1,
                    "rolls": 3,
                    "through": "DropTable5b"
                },
                {
                    "name": "mushW",
                    "chance": 0.002,
                    "rolls": 1,
                    "through": "DropTable5b"
                }
            ]
        }),
        new DropTableSourceBase(6, <DropTableSourceModel>{
            "name": "DropTable6",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.6,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "jarSand",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "mimicA",
                    "chance": 0.0032,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "crabcake",
                    "chance": 0.0036,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "babaHour",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "Boss2A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable6"
                },
                {
                    "name": "ChestA2",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable6"
                }
            ]
        }),
        new DropTableSourceBase(7, <DropTableSourceModel>{
            "name": "DropTable7",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "shovelR",
                    "chance": 0.0032,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "coconut",
                    "chance": 0.0032,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "sandcastle",
                    "chance": 0.0035,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "pincermin",
                    "chance": 0.0037,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "potato",
                    "chance": 0.0039,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "Boss2A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable7"
                },
                {
                    "name": "Boss2B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable7"
                },
                {
                    "name": "ChestB2",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable7"
                }
            ]
        }),
        new DropTableSourceBase(8, <DropTableSourceModel>{
            "name": "DropTable8",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.4,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "steak",
                    "chance": 0.0032,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "moonman",
                    "chance": 0.0035,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "sandgiant",
                    "chance": 0.0037,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "snailZ",
                    "chance": 0.0039,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "Boss2A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable8"
                },
                {
                    "name": "Boss2B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable8"
                },
                {
                    "name": "Boss2C",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable8"
                },
                {
                    "name": "ChestC2",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable8"
                }
            ]
        }),
        new DropTableSourceBase(9, <DropTableSourceModel>{
            "name": "DropTable9",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.6,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "FishSmall",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "FishMed",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "FishBig",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "FishEquinox",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish1",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish2",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish3",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish4",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish5",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish6",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish7",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish8",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish9",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish10",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish11",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish12",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish13",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish14",
                    "chance": 0.012,
                    "rolls": 1,
                    "through": "DropTable9"
                }
            ]
        }),
        new DropTableSourceBase(10, <DropTableSourceModel>{
            "name": "DropTable11",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable11"
                },
                {
                    "name": "PalmTree",
                    "chance": 0.015,
                    "rolls": 2,
                    "through": "DropTable11"
                }
            ]
        }),
        new DropTableSourceBase(11, <DropTableSourceModel>{
            "name": "DropTable5c",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 1,
                    "rolls": 3,
                    "through": "DropTable5c"
                }
            ]
        }),
        new DropTableSourceBase(12, <DropTableSourceModel>{
            "name": "DropTable14",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.6,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "sheep",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "flake",
                    "chance": 0.0028,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "stache",
                    "chance": 0.0031,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "skele",
                    "chance": 0.01,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "Boss3A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable14"
                },
                {
                    "name": "ChestA3",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable14"
                }
            ]
        }),
        new DropTableSourceBase(13, <DropTableSourceModel>{
            "name": "DropTable15",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "bloque",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "mamoth",
                    "chance": 0.0027,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "snowball",
                    "chance": 0.0029,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "penguin",
                    "chance": 0.0031,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "thermostat",
                    "chance": 0.0033,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "Boss3A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable15"
                },
                {
                    "name": "Boss3B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable15"
                },
                {
                    "name": "ChestB3",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable15"
                }
            ]
        }),
        new DropTableSourceBase(14, <DropTableSourceModel>{
            "name": "DropTable16",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.4,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "ram",
                    "chance": 0.0034,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "glass",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "snakeB",
                    "chance": 0.0028,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "speaker",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "eye",
                    "chance": 0.0032,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "skele2",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "Boss3A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable16"
                },
                {
                    "name": "Boss3B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable16"
                },
                {
                    "name": "Boss3C",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable16"
                },
                {
                    "name": "ChestC3",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable16"
                }
            ]
        }),
        new DropTableSourceBase(15, <DropTableSourceModel>{
            "name": "DropTable17",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.6,
                    "rolls": 1,
                    "through": "DropTable17"
                },
                {
                    "name": "SaharanFoal",
                    "chance": 0.0089,
                    "rolls": 1,
                    "through": "DropTable17"
                },
                {
                    "name": "Tree7",
                    "chance": 0.0089,
                    "rolls": 1,
                    "through": "DropTable17"
                }
            ]
        }),
        new DropTableSourceBase(16, <DropTableSourceModel>{
            "name": "DropTable18",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable18"
                },
                {
                    "name": "Bug5",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable18"
                },
                {
                    "name": "Bug6",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable18"
                }
            ]
        }),
        new DropTableSourceBase(17, <DropTableSourceModel>{
            "name": "DropTable19",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.6,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "Boss4A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable19"
                },
                {
                    "name": "Boss4B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable19"
                },
                {
                    "name": "Boss4C",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable19"
                },
                {
                    "name": "mushP",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "w4a2",
                    "chance": 0.0028,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "w4a3",
                    "chance": 0.0031,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "demonP",
                    "chance": 0.0034,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "ChestA4",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable19"
                }
            ]
        }),
        new DropTableSourceBase(18, <DropTableSourceModel>{
            "name": "DropTable20",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "Boss4A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable20"
                },
                {
                    "name": "Boss4B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable20"
                },
                {
                    "name": "Boss4C",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b2",
                    "chance": 0.0027,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b1",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b3",
                    "chance": 0.0029,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b4",
                    "chance": 0.0031,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b5",
                    "chance": 0.0033,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "ChestB4",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable20"
                }
            ]
        }),
        new DropTableSourceBase(19, <DropTableSourceModel>{
            "name": "DropTable21",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.4,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "Boss4A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable21"
                },
                {
                    "name": "Boss4B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable21"
                },
                {
                    "name": "Boss4C",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable21"
                },
                {
                    "name": "w4c1",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "w4c2",
                    "chance": 0.0028,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "w4c3",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "w4c4",
                    "chance": 0.0032,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "ChestC4",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable21"
                }
            ]
        }),
        new DropTableSourceBase(20, <DropTableSourceModel>{
            "name": "DropTable22",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.4,
                    "rolls": 1,
                    "through": "DropTable22"
                },
                {
                    "name": "AlienTree",
                    "chance": 0.00815,
                    "rolls": 2,
                    "through": "DropTable22"
                },
                {
                    "name": "Tree8",
                    "chance": 0.0089,
                    "rolls": 1,
                    "through": "DropTable22"
                }
            ]
        }),
        new DropTableSourceBase(21, <DropTableSourceModel>{
            "name": "DropTable25",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.3,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a1",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a2",
                    "chance": 0.0028,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a3",
                    "chance": 0.0031,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a4",
                    "chance": 0.0034,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a5",
                    "chance": 0.0037,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "Boss5A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable25"
                },
                {
                    "name": "Boss5B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable25"
                },
                {
                    "name": "Boss5C",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable25"
                },
                {
                    "name": "ChestA5",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable25"
                }
            ]
        }),
        new DropTableSourceBase(22, <DropTableSourceModel>{
            "name": "DropTable26",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.2,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b1",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b2",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b3",
                    "chance": 0.0029,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b4",
                    "chance": 0.0031,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b5",
                    "chance": 0.0033,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b6",
                    "chance": 0.0035,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "Boss5A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable26"
                },
                {
                    "name": "Boss5B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable26"
                },
                {
                    "name": "ChestB5",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable26"
                }
            ]
        }),
        new DropTableSourceBase(23, <DropTableSourceModel>{
            "name": "DropTable27",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.17,
                    "rolls": 1,
                    "through": "DropTable27"
                },
                {
                    "name": "w5c1",
                    "chance": 0.0028,
                    "rolls": 1,
                    "through": "DropTable27"
                },
                {
                    "name": "w5c2",
                    "chance": 0.0035,
                    "rolls": 1,
                    "through": "DropTable27"
                },
                {
                    "name": "Boss5A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable27"
                },
                {
                    "name": "Boss5B",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable27"
                },
                {
                    "name": "ChestC5",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable27"
                }
            ]
        }),
        new DropTableSourceBase(24, <DropTableSourceModel>{
            "name": "DropTable28",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.17,
                    "rolls": 1,
                    "through": "DropTable28"
                },
                {
                    "name": "Tree10",
                    "chance": 0.0089,
                    "rolls": 1,
                    "through": "DropTable28"
                },
                {
                    "name": "Tree11",
                    "chance": 0.0089,
                    "rolls": 1,
                    "through": "DropTable28"
                }
            ]
        }),
        new DropTableSourceBase(25, <DropTableSourceModel>{
            "name": "DropTable29",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.3,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a1",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a2",
                    "chance": 0.0028,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a3",
                    "chance": 0.0031,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a4",
                    "chance": 0.0034,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a5",
                    "chance": 0.0037,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "ChestA6",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "ChestB6",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "ChestC6",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable29"
                }
            ]
        }),
        new DropTableSourceBase(26, <DropTableSourceModel>{
            "name": "DropTable30",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.2,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "w6b1",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "w6b2",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "w6b3",
                    "chance": 0.0029,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "w6b4",
                    "chance": 0.0031,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "Boss6A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable30"
                }
            ]
        }),
        new DropTableSourceBase(27, <DropTableSourceModel>{
            "name": "DropTable31",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.17,
                    "rolls": 1,
                    "through": "DropTable31"
                },
                {
                    "name": "w6c1",
                    "chance": 0.0033,
                    "rolls": 1,
                    "through": "DropTable31"
                },
                {
                    "name": "w6c2",
                    "chance": 0.0035,
                    "rolls": 1,
                    "through": "DropTable31"
                },
                {
                    "name": "Boss6A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable31"
                }
            ]
        }),
        new DropTableSourceBase(28, <DropTableSourceModel>{
            "name": "DropTable32",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.17,
                    "rolls": 1,
                    "through": "DropTable32"
                },
                {
                    "name": "w6d1",
                    "chance": 0.0028,
                    "rolls": 1,
                    "through": "DropTable32"
                },
                {
                    "name": "w6d2",
                    "chance": 0.0035,
                    "rolls": 1,
                    "through": "DropTable32"
                },
                {
                    "name": "w6d3",
                    "chance": 0.0035,
                    "rolls": 1,
                    "through": "DropTable32"
                },
                {
                    "name": "Boss6A",
                    "chance": 1,
                    "rolls": 2,
                    "through": "DropTable32"
                }
            ]
        }),
        new DropTableSourceBase(29, <DropTableSourceModel>{
            "name": "DropTable33",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.17,
                    "rolls": 1,
                    "through": "DropTable33"
                },
                {
                    "name": "Tree12",
                    "chance": 0.0089,
                    "rolls": 1,
                    "through": "DropTable33"
                },
                {
                    "name": "Tree13",
                    "chance": 0.0089,
                    "rolls": 1,
                    "through": "DropTable33"
                },
                {
                    "name": "Tree14",
                    "chance": 0.0089,
                    "rolls": 1,
                    "through": "DropTable33"
                }
            ]
        }),
        new DropTableSourceBase(30, <DropTableSourceModel>{
            "name": "DropTable34",
            "sources": [
                {
                    "name": "Crystal6",
                    "chance": 0.01,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a1",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a2",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a3",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a4",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a5",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a7",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a8",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a9",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a10",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a11",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a12",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b1",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b2",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b3",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b4",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b5",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b6",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b7",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b8",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b9",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b10",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b11",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b12",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7c3",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7d1",
                    "chance": 0.0025,
                    "rolls": 1,
                    "through": "DropTable34"
                }
            ]
        }),
        new DropTableSourceBase(31, <DropTableSourceModel>{
            "name": "DropTable3c",
            "sources": [
                {
                    "name": "mushW",
                    "chance": 0.007,
                    "rolls": 1,
                    "through": "DropTable3c"
                },
                {
                    "name": "branch",
                    "chance": 0.0057,
                    "rolls": 1,
                    "through": "DropTable3c"
                },
                {
                    "name": "acorn",
                    "chance": 0.0065,
                    "rolls": 1,
                    "through": "DropTable3c"
                }
            ]
        }),
        new DropTableSourceBase(32, <DropTableSourceModel>{
            "name": "DropTable3b",
            "sources": [
                {
                    "name": "poopSmall",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable3b"
                },
                {
                    "name": "ratB",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable3b"
                }
            ]
        }),
        new DropTableSourceBase(33, <DropTableSourceModel>{
            "name": "DropTable13",
            "sources": [
                {
                    "name": "babaHour",
                    "chance": 0.4,
                    "rolls": 1,
                    "through": "DropTable13"
                },
                {
                    "name": "babaMummy",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable13"
                },
                {
                    "name": "mini3a",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable13"
                },
                {
                    "name": "mini4a",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable13"
                },
                {
                    "name": "mini5a",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable13"
                },
                {
                    "name": "mini6a",
                    "chance": 0.5,
                    "rolls": 1,
                    "through": "DropTable13"
                },
                {
                    "name": "GiantMobzz69",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable13"
                }
            ]
        }),
        new DropTableSourceBase(34, <DropTableSourceModel>{
            "name": "DropTable39",
            "sources": [
                {
                    "name": "caveD",
                    "chance": 1,
                    "rolls": 1,
                    "through": "DropTable39"
                }
            ]
        }),
        new DropTableSourceBase(35, <DropTableSourceModel>{
            "name": "DropTable12",
            "sources": [
                {
                    "name": "Bug1",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable12"
                },
                {
                    "name": "Bug2",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable12"
                },
                {
                    "name": "Bug3",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable12"
                },
                {
                    "name": "Bug4",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable12"
                }
            ]
        }),
        new DropTableSourceBase(36, <DropTableSourceModel>{
            "name": "DropTable23",
            "sources": [
                {
                    "name": "Bug7",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug8",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug9",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug10",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug11",
                    "chance": 1e-08,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug12",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug13",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug15",
                    "chance": 0.015,
                    "rolls": 1,
                    "through": "DropTable23"
                }
            ]
        }),
        new DropTableSourceBase(37, <DropTableSourceModel>{
            "name": "SuperDropTable1",
            "sources": [
                {
                    "name": "Crystal0",
                    "chance": 0.0024,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "mushG",
                    "chance": 1.2e-05,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "mushR",
                    "chance": 2.08e-05,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "frogG",
                    "chance": 1.52e-05,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "beanG",
                    "chance": 1.8e-05,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "babayaga",
                    "chance": 0.004,
                    "rolls": 2,
                    "through": "DropTable1"
                },
                {
                    "name": "wolfA",
                    "chance": 0.004,
                    "rolls": 2,
                    "through": "DropTable1"
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 0.004,
                    "rolls": 2,
                    "through": "DropTable1"
                },
                {
                    "name": "wolfB",
                    "chance": 0.004,
                    "rolls": 4,
                    "through": "DropTable1"
                },
                {
                    "name": "ChestA1",
                    "chance": 0.004,
                    "rolls": 1,
                    "through": "DropTable1"
                },
                {
                    "name": "Crystal0",
                    "chance": 0.00225,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "slimeG",
                    "chance": 1.8e-05,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "snakeG",
                    "chance": 2.2499999999999998e-05,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "carrotO",
                    "chance": 2.7e-05,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "babayaga",
                    "chance": 0.0045,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "wolfA",
                    "chance": 0.0045,
                    "rolls": 2,
                    "through": "DropTable2"
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 0.0045,
                    "rolls": 2,
                    "through": "DropTable2"
                },
                {
                    "name": "wolfB",
                    "chance": 0.0045,
                    "rolls": 4,
                    "through": "DropTable2"
                },
                {
                    "name": "ChestB1",
                    "chance": 0.0045,
                    "rolls": 1,
                    "through": "DropTable2"
                },
                {
                    "name": "Crystal0",
                    "chance": 0.002,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "goblinG",
                    "chance": 2e-05,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "plank",
                    "chance": 2.2499999999999998e-05,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "frogBIG",
                    "chance": 2.5e-05,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "babayaga",
                    "chance": 0.005,
                    "rolls": 0.5,
                    "through": "DropTable3"
                },
                {
                    "name": "poopBig",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "slimeB",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "wolfA",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "GrasslandsBoss",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "wolfB",
                    "chance": 0.005,
                    "rolls": 4,
                    "through": "DropTable3"
                },
                {
                    "name": "wolfC",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable3"
                },
                {
                    "name": "ChestC1",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable3"
                },
                {
                    "name": "poopSmall",
                    "chance": 3.2999999999999996e-05,
                    "rolls": 1,
                    "through": "DropTable3b"
                },
                {
                    "name": "ratB",
                    "chance": 3.2999999999999996e-05,
                    "rolls": 1,
                    "through": "DropTable3b"
                },
                {
                    "name": "mushW",
                    "chance": 3.85e-05,
                    "rolls": 1,
                    "through": "DropTable3c"
                },
                {
                    "name": "branch",
                    "chance": 3.1349999999999996e-05,
                    "rolls": 1,
                    "through": "DropTable3c"
                },
                {
                    "name": "acorn",
                    "chance": 3.5749999999999995e-05,
                    "rolls": 1,
                    "through": "DropTable3c"
                },
                {
                    "name": "Crystal0",
                    "chance": 0.0036,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Copper",
                    "chance": 3.9e-05,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Iron",
                    "chance": 4.2000000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Gold",
                    "chance": 4.4999999999999996e-05,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Plat",
                    "chance": 4.6200000000000005e-05,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Dementia",
                    "chance": 4.92e-05,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Void",
                    "chance": 5.4e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Lustre",
                    "chance": 5.7e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Starfire",
                    "chance": 6.599999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Dreadlo",
                    "chance": 7.8e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Marble",
                    "chance": 8.400000000000001e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Godshard",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Prehistrium",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore1",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore2",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore3",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore4",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore5",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore6",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore7",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore8",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore9",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore10",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore11",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore12",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore13",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Ore14",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Motherlode",
                    "chance": 6e-11,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Bug14",
                    "chance": 6e-11,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "MotherlodeTREE",
                    "chance": 6e-11,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "MotherlodeFISH",
                    "chance": 6e-11,
                    "rolls": 2,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking0",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking1",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking2",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking3",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking4",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking5",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Spelunking6",
                    "chance": 0,
                    "rolls": 1,
                    "through": "DropTable4"
                },
                {
                    "name": "Crystal0",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "OakTree",
                    "chance": 4.8e-05,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "BirchTree",
                    "chance": 5.1000000000000006e-05,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "JungleTree",
                    "chance": 5.4e-05,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "ForestTree",
                    "chance": 5.7e-05,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "StumpTree",
                    "chance": 6.120000000000001e-05,
                    "rolls": 1,
                    "through": "DropTable5"
                },
                {
                    "name": "ToiletTree",
                    "chance": 6.36e-05,
                    "rolls": 1,
                    "through": "DropTable5"
                }
            ]
        }),
        new DropTableSourceBase(38, <DropTableSourceModel>{
            "name": "SuperDropTable2",
            "sources": [
                {
                    "name": "Crystal1",
                    "chance": 0.0036,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "jarSand",
                    "chance": 1.8e-05,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "mimicA",
                    "chance": 1.9200000000000003e-05,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "crabcake",
                    "chance": 2.16e-05,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "babaHour",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "Boss2A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable6"
                },
                {
                    "name": "ChestA2",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable6"
                },
                {
                    "name": "Crystal1",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "shovelR",
                    "chance": 1.9200000000000003e-05,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "coconut",
                    "chance": 1.9200000000000003e-05,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "sandcastle",
                    "chance": 2.1000000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "pincermin",
                    "chance": 2.22e-05,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "potato",
                    "chance": 2.34e-05,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "Boss2A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable7"
                },
                {
                    "name": "Boss2B",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable7"
                },
                {
                    "name": "ChestB2",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable7"
                },
                {
                    "name": "Crystal1",
                    "chance": 0.0024000000000000002,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "steak",
                    "chance": 1.9200000000000003e-05,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "moonman",
                    "chance": 2.1000000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "sandgiant",
                    "chance": 2.22e-05,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "snailZ",
                    "chance": 2.34e-05,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "Boss2A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable8"
                },
                {
                    "name": "Boss2B",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable8"
                },
                {
                    "name": "Boss2C",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable8"
                },
                {
                    "name": "ChestC2",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable8"
                },
                {
                    "name": "Crystal1",
                    "chance": 0.0036,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "FishSmall",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "FishMed",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "FishBig",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "FishEquinox",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish1",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish2",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish3",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish4",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish5",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish6",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish7",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish8",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish9",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish10",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish11",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish12",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish13",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Fish14",
                    "chance": 7.2e-05,
                    "rolls": 1,
                    "through": "DropTable9"
                },
                {
                    "name": "Crystal1",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable11"
                },
                {
                    "name": "PalmTree",
                    "chance": 8.999999999999999e-05,
                    "rolls": 2,
                    "through": "DropTable11"
                },
                {
                    "name": "Bug1",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable12"
                },
                {
                    "name": "Bug2",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable12"
                },
                {
                    "name": "Bug3",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable12"
                },
                {
                    "name": "Bug4",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable12"
                }
            ]
        }),
        new DropTableSourceBase(39, <DropTableSourceModel>{
            "name": "SuperDropTable3",
            "sources": [
                {
                    "name": "Crystal2",
                    "chance": 0.0036,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "sheep",
                    "chance": 1.5e-05,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "flake",
                    "chance": 1.6800000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "stache",
                    "chance": 1.8599999999999998e-05,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "skele",
                    "chance": 6e-05,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "Boss3A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable14"
                },
                {
                    "name": "ChestA3",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable14"
                },
                {
                    "name": "Crystal2",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "bloque",
                    "chance": 1.5e-05,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "mamoth",
                    "chance": 1.62e-05,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "snowball",
                    "chance": 1.74e-05,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "penguin",
                    "chance": 1.8599999999999998e-05,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "thermostat",
                    "chance": 1.98e-05,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "Boss3A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable15"
                },
                {
                    "name": "Boss3B",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable15"
                },
                {
                    "name": "ChestB3",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable15"
                },
                {
                    "name": "Crystal2",
                    "chance": 0.0024000000000000002,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "ram",
                    "chance": 2.0399999999999998e-05,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "glass",
                    "chance": 1.5e-05,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "snakeB",
                    "chance": 1.6800000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "speaker",
                    "chance": 1.8e-05,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "eye",
                    "chance": 1.9200000000000003e-05,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "skele2",
                    "chance": 3e-05,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "Boss3A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable16"
                },
                {
                    "name": "Boss3B",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable16"
                },
                {
                    "name": "Boss3C",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable16"
                },
                {
                    "name": "ChestC3",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable16"
                },
                {
                    "name": "Crystal2",
                    "chance": 0.0036,
                    "rolls": 1,
                    "through": "DropTable17"
                },
                {
                    "name": "SaharanFoal",
                    "chance": 5.3400000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable17"
                },
                {
                    "name": "Tree7",
                    "chance": 5.3400000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable17"
                },
                {
                    "name": "Crystal2",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable18"
                },
                {
                    "name": "Bug5",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable18"
                },
                {
                    "name": "Bug6",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable18"
                }
            ]
        }),
        new DropTableSourceBase(40, <DropTableSourceModel>{
            "name": "SuperDropTable4",
            "sources": [
                {
                    "name": "Crystal3",
                    "chance": 0.0036,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "Boss4A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable19"
                },
                {
                    "name": "Boss4B",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable19"
                },
                {
                    "name": "Boss4C",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable19"
                },
                {
                    "name": "mushP",
                    "chance": 1.5e-05,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "w4a2",
                    "chance": 1.6800000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "w4a3",
                    "chance": 1.8599999999999998e-05,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "demonP",
                    "chance": 2.0399999999999998e-05,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "ChestA4",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable19"
                },
                {
                    "name": "Crystal3",
                    "chance": 0.003,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "Boss4A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable20"
                },
                {
                    "name": "Boss4B",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable20"
                },
                {
                    "name": "Boss4C",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b2",
                    "chance": 1.62e-05,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b1",
                    "chance": 1.5e-05,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b3",
                    "chance": 1.74e-05,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b4",
                    "chance": 1.8599999999999998e-05,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "w4b5",
                    "chance": 1.98e-05,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "ChestB4",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable20"
                },
                {
                    "name": "Crystal3",
                    "chance": 0.0024000000000000002,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "Boss4A",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable21"
                },
                {
                    "name": "Boss4B",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable21"
                },
                {
                    "name": "Boss4C",
                    "chance": 0.006,
                    "rolls": 2,
                    "through": "DropTable21"
                },
                {
                    "name": "w4c1",
                    "chance": 1.5e-05,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "w4c2",
                    "chance": 1.6800000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "w4c3",
                    "chance": 1.8e-05,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "w4c4",
                    "chance": 1.9200000000000003e-05,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "ChestC4",
                    "chance": 0.006,
                    "rolls": 1,
                    "through": "DropTable21"
                },
                {
                    "name": "Crystal3",
                    "chance": 0.0024000000000000002,
                    "rolls": 1,
                    "through": "DropTable22"
                },
                {
                    "name": "AlienTree",
                    "chance": 4.8899999999999996e-05,
                    "rolls": 2,
                    "through": "DropTable22"
                },
                {
                    "name": "Tree8",
                    "chance": 5.3400000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable22"
                },
                {
                    "name": "Bug7",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug8",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug9",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug10",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug11",
                    "chance": 6e-11,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug12",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug13",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable23"
                },
                {
                    "name": "Bug15",
                    "chance": 8.999999999999999e-05,
                    "rolls": 1,
                    "through": "DropTable23"
                }
            ]
        }),
        new DropTableSourceBase(41, <DropTableSourceModel>{
            "name": "SuperDropTable5",
            "sources": [
                {
                    "name": "Crystal4",
                    "chance": 0.0015,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a1",
                    "chance": 1.25e-05,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a2",
                    "chance": 1.4e-05,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a3",
                    "chance": 1.55e-05,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a4",
                    "chance": 1.7e-05,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "w5a5",
                    "chance": 1.8500000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "Boss5A",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable25"
                },
                {
                    "name": "Boss5B",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable25"
                },
                {
                    "name": "Boss5C",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable25"
                },
                {
                    "name": "ChestA5",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable25"
                },
                {
                    "name": "Crystal4",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b1",
                    "chance": 1.25e-05,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b2",
                    "chance": 1.25e-05,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b3",
                    "chance": 1.45e-05,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b4",
                    "chance": 1.55e-05,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b5",
                    "chance": 1.65e-05,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "w5b6",
                    "chance": 1.7500000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "Boss5A",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable26"
                },
                {
                    "name": "Boss5B",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable26"
                },
                {
                    "name": "ChestB5",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable26"
                },
                {
                    "name": "Crystal4",
                    "chance": 0.0008500000000000001,
                    "rolls": 1,
                    "through": "DropTable27"
                },
                {
                    "name": "w5c1",
                    "chance": 1.4e-05,
                    "rolls": 1,
                    "through": "DropTable27"
                },
                {
                    "name": "w5c2",
                    "chance": 1.7500000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable27"
                },
                {
                    "name": "Boss5A",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable27"
                },
                {
                    "name": "Boss5B",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable27"
                },
                {
                    "name": "ChestC5",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable27"
                },
                {
                    "name": "Crystal4",
                    "chance": 0.00102,
                    "rolls": 1,
                    "through": "DropTable28"
                },
                {
                    "name": "Tree10",
                    "chance": 5.3400000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable28"
                },
                {
                    "name": "Tree11",
                    "chance": 5.3400000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable28"
                }
            ]
        }),
        new DropTableSourceBase(42, <DropTableSourceModel>{
            "name": "SuperDropTable6",
            "sources": [
                {
                    "name": "Crystal5",
                    "chance": 0.0015,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a1",
                    "chance": 1.25e-05,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a2",
                    "chance": 1.4e-05,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a3",
                    "chance": 1.55e-05,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a4",
                    "chance": 1.7e-05,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "w6a5",
                    "chance": 1.8500000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "ChestA6",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "ChestB6",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "ChestC6",
                    "chance": 0.005,
                    "rolls": 1,
                    "through": "DropTable29"
                },
                {
                    "name": "Crystal5",
                    "chance": 0.001,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "w6b1",
                    "chance": 1.25e-05,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "w6b2",
                    "chance": 1.25e-05,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "w6b3",
                    "chance": 1.45e-05,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "w6b4",
                    "chance": 1.55e-05,
                    "rolls": 1,
                    "through": "DropTable30"
                },
                {
                    "name": "Boss6A",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable30"
                },
                {
                    "name": "Crystal5",
                    "chance": 0.0008500000000000001,
                    "rolls": 1,
                    "through": "DropTable31"
                },
                {
                    "name": "w6c1",
                    "chance": 1.65e-05,
                    "rolls": 1,
                    "through": "DropTable31"
                },
                {
                    "name": "w6c2",
                    "chance": 1.7500000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable31"
                },
                {
                    "name": "Boss6A",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable31"
                },
                {
                    "name": "Crystal5",
                    "chance": 0.0008500000000000001,
                    "rolls": 1,
                    "through": "DropTable32"
                },
                {
                    "name": "w6d1",
                    "chance": 1.4e-05,
                    "rolls": 1,
                    "through": "DropTable32"
                },
                {
                    "name": "w6d2",
                    "chance": 1.7500000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable32"
                },
                {
                    "name": "w6d3",
                    "chance": 1.7500000000000002e-05,
                    "rolls": 1,
                    "through": "DropTable32"
                },
                {
                    "name": "Boss6A",
                    "chance": 0.005,
                    "rolls": 2,
                    "through": "DropTable32"
                },
                {
                    "name": "Crystal5",
                    "chance": 0.00102,
                    "rolls": 1,
                    "through": "DropTable33"
                },
                {
                    "name": "Tree12",
                    "chance": 5.3400000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable33"
                },
                {
                    "name": "Tree13",
                    "chance": 5.3400000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable33"
                },
                {
                    "name": "Tree14",
                    "chance": 5.3400000000000004e-05,
                    "rolls": 1,
                    "through": "DropTable33"
                }
            ]
        }),
        new DropTableSourceBase(43, <DropTableSourceModel>{
            "name": "SuperDropTable7",
            "sources": [
                {
                    "name": "Crystal6",
                    "chance": 5e-05,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a1",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a2",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a3",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a4",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a5",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a7",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a8",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a9",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a10",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a11",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7a12",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b1",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b2",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b3",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b4",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b5",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b6",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b7",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b8",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b9",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b10",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b11",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7b12",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7c3",
                    "chance": 5e-06,
                    "rolls": 1,
                    "through": "DropTable34"
                },
                {
                    "name": "w7d1",
                    "chance": 1.25e-05,
                    "rolls": 1,
                    "through": "DropTable34"
                }
            ]
        })    
]
}
