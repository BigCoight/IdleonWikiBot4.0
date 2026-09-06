import { CardDropChanceModel } from '../model/cardDropChanceModel';
import { GameText } from '../model/gameText';

export class CardDropChanceBase { constructor(public id: string, public data: CardDropChanceModel) { } }



export const initCardDropChanceRepo = () => {
    return [    
        new CardDropChanceBase("CardsZ27", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA14", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB13", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE15", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG14", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH14", <CardDropChanceModel>{
            "dropChance": 0.006,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI15", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ99", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA0", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": new GameText("CardsA0")
        }),
        new CardDropChanceBase("CardsA1", <CardDropChanceModel>{
            "dropChance": 0.1,
            "displayName": new GameText("CardsA1")
        }),
        new CardDropChanceBase("CardsA16", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA2", <CardDropChanceModel>{
            "dropChance": 0.007,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA3", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA4", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA5", <CardDropChanceModel>{
            "dropChance": 0.023,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA6", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA7", <CardDropChanceModel>{
            "dropChance": 0.018,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA8", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA9", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA12", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA13", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA10", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA11", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsA15", <CardDropChanceModel>{
            "dropChance": 0.0015,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ0", <CardDropChanceModel>{
            "dropChance": 0.03,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ1", <CardDropChanceModel>{
            "dropChance": 0.03,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ26", <CardDropChanceModel>{
            "dropChance": 0.99,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ2", <CardDropChanceModel>{
            "dropChance": 0.045,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ4", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ14", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB1", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB2", <CardDropChanceModel>{
            "dropChance": 0.009,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB3", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB12", <CardDropChanceModel>{
            "dropChance": 0.04,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB4", <CardDropChanceModel>{
            "dropChance": 0.007,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB5", <CardDropChanceModel>{
            "dropChance": 0.006,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB6", <CardDropChanceModel>{
            "dropChance": 0.005,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB7", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB8", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB9", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB10", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsB11", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ5", <CardDropChanceModel>{
            "dropChance": 0.024,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ6", <CardDropChanceModel>{
            "dropChance": 0.04,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ3", <CardDropChanceModel>{
            "dropChance": 0.025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ7", <CardDropChanceModel>{
            "dropChance": 0.016,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ15", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE0", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE1", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE2", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE14", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE3", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE4", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE5", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE6", <CardDropChanceModel>{
            "dropChance": 0.0003,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE7", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE8", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE9", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE10", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE11", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE12", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsE13", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ8", <CardDropChanceModel>{
            "dropChance": 0.007,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ9", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ16", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ12", <CardDropChanceModel>{
            "dropChance": 0.2,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ10", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ11", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ17", <CardDropChanceModel>{
            "dropChance": 0.003,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ13", <CardDropChanceModel>{
            "dropChance": 0.2,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ24", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ25", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG1", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG3", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG4", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG6", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG5", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG7", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG8", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG9", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG10", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG11", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG12", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsG13", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH1", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH3", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH4", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH5", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH6", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH7", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH8", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH9", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH10", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH11", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH12", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH13", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ18", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ19", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ20", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI1", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI3", <CardDropChanceModel>{
            "dropChance": 1.5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI4", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI5", <CardDropChanceModel>{
            "dropChance": 8e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI6", <CardDropChanceModel>{
            "dropChance": 6e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI7", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI8", <CardDropChanceModel>{
            "dropChance": 3e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI9", <CardDropChanceModel>{
            "dropChance": 2e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI10", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI11", <CardDropChanceModel>{
            "dropChance": 8e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI12", <CardDropChanceModel>{
            "dropChance": 6e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI13", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsI14", <CardDropChanceModel>{
            "dropChance": 4e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ21", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ22", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsZ23", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH15", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH16", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsH17", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ1", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ2", <CardDropChanceModel>{
            "dropChance": 6e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ3", <CardDropChanceModel>{
            "dropChance": 2.5e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ4", <CardDropChanceModel>{
            "dropChance": 1.5e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ5", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ6", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ7", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ8", <CardDropChanceModel>{
            "dropChance": 4e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ9", <CardDropChanceModel>{
            "dropChance": 3e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ10", <CardDropChanceModel>{
            "dropChance": 2e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ11", <CardDropChanceModel>{
            "dropChance": 1.5e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ12", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ13", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ14", <CardDropChanceModel>{
            "dropChance": 7e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ15", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ16", <CardDropChanceModel>{
            "dropChance": 3e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ17", <CardDropChanceModel>{
            "dropChance": 1.5e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ18", <CardDropChanceModel>{
            "dropChance": 7e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ19", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ20", <CardDropChanceModel>{
            "dropChance": 2e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ21", <CardDropChanceModel>{
            "dropChance": 1.5e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ22", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ23", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsJ24", <CardDropChanceModel>{
            "dropChance": 3e-08,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY0", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY21", <CardDropChanceModel>{
            "dropChance": 0,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY3", <CardDropChanceModel>{
            "dropChance": 0.085,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY6", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY7", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY10", <CardDropChanceModel>{
            "dropChance": 0.03,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY13", <CardDropChanceModel>{
            "dropChance": 0.03,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY11", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsY2", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC1", <CardDropChanceModel>{
            "dropChance": 0.0002,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC2", <CardDropChanceModel>{
            "dropChance": 0.00013,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC3", <CardDropChanceModel>{
            "dropChance": 0.00011,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD2", <CardDropChanceModel>{
            "dropChance": 8e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD1", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD3", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD4", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF16", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF29", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF39", <CardDropChanceModel>{
            "dropChance": 2e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF44", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC4", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC5", <CardDropChanceModel>{
            "dropChance": 0.00029,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC6", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC7", <CardDropChanceModel>{
            "dropChance": 0.00017,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD6", <CardDropChanceModel>{
            "dropChance": 0.00013,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD5", <CardDropChanceModel>{
            "dropChance": 0.00012,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD7", <CardDropChanceModel>{
            "dropChance": 0.00011,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD8", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF2", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF13", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF12", <CardDropChanceModel>{
            "dropChance": 4e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF24", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF25", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF34", <CardDropChanceModel>{
            "dropChance": 4e-08,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF35", <CardDropChanceModel>{
            "dropChance": 4e-08,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF40", <CardDropChanceModel>{
            "dropChance": 1e-08,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC11", <CardDropChanceModel>{
            "dropChance": 0.00042,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC12", <CardDropChanceModel>{
            "dropChance": 0.0003,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD10", <CardDropChanceModel>{
            "dropChance": 0.00028,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD9", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF8", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF9", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF14", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF15", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF26", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF27", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF37", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF38", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF46", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF41", <CardDropChanceModel>{
            "dropChance": 0.0002,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF42", <CardDropChanceModel>{
            "dropChance": 8e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF43", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF48", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF49", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF50", <CardDropChanceModel>{
            "dropChance": 3e-07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC8", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC9", <CardDropChanceModel>{
            "dropChance": 0.0018,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsC10", <CardDropChanceModel>{
            "dropChance": 0.0016,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsD11", <CardDropChanceModel>{
            "dropChance": 0.0014,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF20", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF21", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF22", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF23", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF30", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF31", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF32", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsF33", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX0", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX1", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX2", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX14", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX15", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX22", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX3", <CardDropChanceModel>{
            "dropChance": 0.04,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX6", <CardDropChanceModel>{
            "dropChance": 0.005,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX7", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX16", <CardDropChanceModel>{
            "dropChance": 0.07,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX9", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX8", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX10", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX11", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX18", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": new GameText("DONTFILL")
        }),
        new CardDropChanceBase("CardsX17", <CardDropChanceModel>{
            "dropChance": 0.017,
            "displayName": new GameText("DONTFILL")
        })    
]
}
