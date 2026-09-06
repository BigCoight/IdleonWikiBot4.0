import { GameText } from '../model/gameText';
import { IslandInfoModel } from '../model/islandInfoModel';

export class IslandInfoBase { constructor(public index: number, public data: IslandInfoModel) { } }



export const initIslandInfoRepo = () => {
    return [    
        new IslandInfoBase(0, <IslandInfoModel>{
            "name": "Safari Island",
            "distance": 25,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 10,
            "x1": new GameText("1.2"),
            "position": new GameText("0,0"),
            "expPerTrip": 2,
            "artifacts": 4
        }),
        new IslandInfoBase(1, <IslandInfoModel>{
            "name": "Beachy Coast",
            "distance": 100,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 200,
            "x1": new GameText("3.5"),
            "position": new GameText("43,304"),
            "expPerTrip": 6,
            "artifacts": 3
        }),
        new IslandInfoBase(2, <IslandInfoModel>{
            "name": "Isolated Woods",
            "distance": 250,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 800,
            "x1": new GameText("4.6.3"),
            "position": new GameText("398,206"),
            "expPerTrip": 10,
            "artifacts": 2
        }),
        new IslandInfoBase(3, <IslandInfoModel>{
            "name": "Rocky Peaks",
            "distance": 1000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 6000,
            "x1": new GameText("5"),
            "position": new GameText("271,340"),
            "expPerTrip": 20,
            "artifacts": 3
        }),
        new IslandInfoBase(4, <IslandInfoModel>{
            "name": "Stormy North",
            "distance": 3000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 30000,
            "x1": new GameText("1"),
            "position": new GameText("426,69"),
            "expPerTrip": 30,
            "artifacts": 3
        }),
        new IslandInfoBase(5, <IslandInfoModel>{
            "name": "Snowy South",
            "distance": 10000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 120000,
            "x1": new GameText("7"),
            "position": new GameText("190,426"),
            "expPerTrip": 55,
            "artifacts": 2
        }),
        new IslandInfoBase(6, <IslandInfoModel>{
            "name": "Toxic Bay Inc",
            "distance": 25000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 400000,
            "x1": new GameText("7.8"),
            "position": new GameText("479,309"),
            "expPerTrip": 85,
            "artifacts": 2
        }),
        new IslandInfoBase(7, <IslandInfoModel>{
            "name": "Candied Island",
            "distance": 100000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 2000000,
            "x1": new GameText("10"),
            "position": new GameText("379,404"),
            "expPerTrip": 150,
            "artifacts": 2
        }),
        new IslandInfoBase(8, <IslandInfoModel>{
            "name": "Fungi Meadows",
            "distance": 300000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 8000000,
            "x1": new GameText("9.11"),
            "position": new GameText("625,219"),
            "expPerTrip": 300,
            "artifacts": 1
        }),
        new IslandInfoBase(9, <IslandInfoModel>{
            "name": "Cloudy Quay",
            "distance": 1000000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 30000000,
            "x1": new GameText("12"),
            "position": new GameText("635,113"),
            "expPerTrip": 600,
            "artifacts": 2
        }),
        new IslandInfoBase(10, <IslandInfoModel>{
            "name": "Dungeon Cove",
            "distance": 2000000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 60000000,
            "x1": new GameText("1"),
            "position": new GameText("542,426"),
            "expPerTrip": 900,
            "artifacts": 1
        }),
        new IslandInfoBase(11, <IslandInfoModel>{
            "name": "Crystal Enclave",
            "distance": 5000000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 120000000,
            "x1": new GameText("1"),
            "position": new GameText("645,354"),
            "expPerTrip": 1500,
            "artifacts": 1
        }),
        new IslandInfoBase(12, <IslandInfoModel>{
            "name": "Petulent Garage",
            "distance": 15000000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 400000000,
            "x1": new GameText("13"),
            "position": new GameText("826,74"),
            "expPerTrip": 3000,
            "artifacts": 1
        }),
        new IslandInfoBase(13, <IslandInfoModel>{
            "name": "Isle of Note",
            "distance": 40000000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 1200000000,
            "x1": new GameText("14"),
            "position": new GameText("840,243"),
            "expPerTrip": 5000,
            "artifacts": 2
        }),
        new IslandInfoBase(14, <IslandInfoModel>{
            "name": "The Edge",
            "distance": 100000000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 2000000000,
            "x1": new GameText("1"),
            "position": new GameText("764,426"),
            "expPerTrip": 10000,
            "artifacts": 1
        }),
        new IslandInfoBase(15, <IslandInfoModel>{
            "name": "World's End",
            "distance": 5000000000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 2000000000,
            "x1": new GameText("1"),
            "position": new GameText("764,426"),
            "expPerTrip": 100000,
            "artifacts": 4
        }),
        new IslandInfoBase(16, <IslandInfoModel>{
            "name": "Island 16",
            "distance": 200000000000,
            "relic1": 0,
            "relic2": -1,
            "relic3": -1,
            "unlockQuantity": 2000000000,
            "x1": new GameText("1"),
            "position": new GameText("764,426"),
            "expPerTrip": 250000,
            "artifacts": 4
        })    
]
}
