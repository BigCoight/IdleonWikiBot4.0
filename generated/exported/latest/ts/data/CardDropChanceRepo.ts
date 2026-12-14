import { CardDropChanceModel } from '../model/cardDropChanceModel';

export class CardDropChanceBase { constructor(public id: string, public data: CardDropChanceModel) { } }



export const initCardDropChanceRepo = () => {
    return [    
        new CardDropChanceBase("CardsA0", <CardDropChanceModel>{
            "dropChance": 0.002,
            "source": "",
            "sourceKind": "",
            "displayName": "Green Mushroom Card"
        }),
        new CardDropChanceBase("CardsA1", <CardDropChanceModel>{
            "dropChance": 0.1,
            "source": "",
            "sourceKind": "",
            "displayName": "Red Mushroom Card"
        }),
        new CardDropChanceBase("CardsA10", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Poop Card"
        }),
        new CardDropChanceBase("CardsA11", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Rat Card"
        }),
        new CardDropChanceBase("CardsA12", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Walking Stick Card"
        }),
        new CardDropChanceBase("CardsA13", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Nutto Card"
        }),
        new CardDropChanceBase("CardsA14", <CardDropChanceModel>{
            "dropChance": 0.01,
            "source": "",
            "sourceKind": "",
            "displayName": "Crystal Carrot Card"
        }),
        new CardDropChanceBase("CardsA15", <CardDropChanceModel>{
            "dropChance": 0.0015,
            "source": "",
            "sourceKind": "",
            "displayName": "Boop Card"
        }),
        new CardDropChanceBase("CardsA16", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Wood Mushroom Card"
        }),
        new CardDropChanceBase("CardsA2", <CardDropChanceModel>{
            "dropChance": 0.003,
            "source": "",
            "sourceKind": "",
            "displayName": "Frog Card"
        }),
        new CardDropChanceBase("CardsA3", <CardDropChanceModel>{
            "dropChance": 0.004,
            "source": "",
            "sourceKind": "",
            "displayName": "Bored Bean Card"
        }),
        new CardDropChanceBase("CardsA4", <CardDropChanceModel>{
            "dropChance": 0.05,
            "source": "",
            "sourceKind": "",
            "displayName": "Slime Card"
        }),
        new CardDropChanceBase("CardsA5", <CardDropChanceModel>{
            "dropChance": 0.023,
            "source": "",
            "sourceKind": "",
            "displayName": "Baby Boa Card"
        }),
        new CardDropChanceBase("CardsA6", <CardDropChanceModel>{
            "dropChance": 0.02,
            "source": "",
            "sourceKind": "",
            "displayName": "Carrotman Card"
        }),
        new CardDropChanceBase("CardsA7", <CardDropChanceModel>{
            "dropChance": 0.018,
            "source": "",
            "sourceKind": "",
            "displayName": "Glublin Card"
        }),
        new CardDropChanceBase("CardsA8", <CardDropChanceModel>{
            "dropChance": 0.02,
            "source": "",
            "sourceKind": "",
            "displayName": "Wode Board Card"
        }),
        new CardDropChanceBase("CardsA9", <CardDropChanceModel>{
            "dropChance": 0.01,
            "source": "",
            "sourceKind": "",
            "displayName": "Gigafrog Card"
        }),
        new CardDropChanceBase("CardsB1", <CardDropChanceModel>{
            "dropChance": 0.01,
            "source": "",
            "sourceKind": "",
            "displayName": "Sandy Pot Card"
        }),
        new CardDropChanceBase("CardsB10", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "",
            "sourceKind": "",
            "displayName": "Sand Giant Card"
        }),
        new CardDropChanceBase("CardsB11", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "",
            "sourceKind": "",
            "displayName": "Snelbie Card"
        }),
        new CardDropChanceBase("CardsB12", <CardDropChanceModel>{
            "dropChance": 0.04,
            "source": "",
            "sourceKind": "",
            "displayName": "Dig Doug Card"
        }),
        new CardDropChanceBase("CardsB13", <CardDropChanceModel>{
            "dropChance": 0.008,
            "source": "",
            "sourceKind": "",
            "displayName": "Crystal Crabal Card"
        }),
        new CardDropChanceBase("CardsB2", <CardDropChanceModel>{
            "dropChance": 0.009,
            "source": "",
            "sourceKind": "",
            "displayName": "Mimic Card"
        }),
        new CardDropChanceBase("CardsB3", <CardDropChanceModel>{
            "dropChance": 0.008,
            "source": "",
            "sourceKind": "",
            "displayName": "Crabcake Card"
        }),
        new CardDropChanceBase("CardsB4", <CardDropChanceModel>{
            "dropChance": 0.007,
            "source": "",
            "sourceKind": "",
            "displayName": "Mafioso Card"
        }),
        new CardDropChanceBase("CardsB5", <CardDropChanceModel>{
            "dropChance": 0.006,
            "source": "",
            "sourceKind": "",
            "displayName": "Sand Castle Card"
        }),
        new CardDropChanceBase("CardsB6", <CardDropChanceModel>{
            "dropChance": 0.005,
            "source": "",
            "sourceKind": "",
            "displayName": "Pincermin Card"
        }),
        new CardDropChanceBase("CardsB7", <CardDropChanceModel>{
            "dropChance": 0.004,
            "source": "",
            "sourceKind": "",
            "displayName": "Mashed Potato Card"
        }),
        new CardDropChanceBase("CardsB8", <CardDropChanceModel>{
            "dropChance": 0.002,
            "source": "",
            "sourceKind": "",
            "displayName": "Tyson Card"
        }),
        new CardDropChanceBase("CardsB9", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "",
            "sourceKind": "",
            "displayName": "Moonmoon Card"
        }),
        new CardDropChanceBase("CardsC1", <CardDropChanceModel>{
            "dropChance": 0.0002,
            "source": "",
            "sourceKind": "",
            "displayName": "Copper Ore Card"
        }),
        new CardDropChanceBase("CardsC10", <CardDropChanceModel>{
            "dropChance": 0.0016,
            "source": "FishSmall",
            "sourceKind": "Drop",
            "displayName": "Jellyfish Card"
        }),
        new CardDropChanceBase("CardsC11", <CardDropChanceModel>{
            "dropChance": 0.00042,
            "source": "",
            "sourceKind": "",
            "displayName": "Fly Card"
        }),
        new CardDropChanceBase("CardsC12", <CardDropChanceModel>{
            "dropChance": 0.0003,
            "source": "",
            "sourceKind": "",
            "displayName": "Butterfly Card"
        }),
        new CardDropChanceBase("CardsC2", <CardDropChanceModel>{
            "dropChance": 0.00013,
            "source": "",
            "sourceKind": "",
            "displayName": "Iron Ore Card"
        }),
        new CardDropChanceBase("CardsC3", <CardDropChanceModel>{
            "dropChance": 0.00011,
            "source": "",
            "sourceKind": "",
            "displayName": "Gold Ore Card"
        }),
        new CardDropChanceBase("CardsC4", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "source": "",
            "sourceKind": "",
            "displayName": "Oak Logs Card"
        }),
        new CardDropChanceBase("CardsC5", <CardDropChanceModel>{
            "dropChance": 0.00029,
            "source": "",
            "sourceKind": "",
            "displayName": "Bleach Logs Card"
        }),
        new CardDropChanceBase("CardsC6", <CardDropChanceModel>{
            "dropChance": 0.00021,
            "source": "",
            "sourceKind": "",
            "displayName": "Jungle Logs Card"
        }),
        new CardDropChanceBase("CardsC7", <CardDropChanceModel>{
            "dropChance": 0.00017,
            "source": "",
            "sourceKind": "",
            "displayName": "Forest Fibres Card"
        }),
        new CardDropChanceBase("CardsC8", <CardDropChanceModel>{
            "dropChance": 0.002,
            "source": "FishSmall",
            "sourceKind": "Drop",
            "displayName": "Goldfish Card"
        }),
        new CardDropChanceBase("CardsC9", <CardDropChanceModel>{
            "dropChance": 0.0018,
            "source": "FishSmall",
            "sourceKind": "Drop",
            "displayName": "Hermit Can Card"
        }),
        new CardDropChanceBase("CardsD1", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Dementia Ore Card"
        }),
        new CardDropChanceBase("CardsD10", <CardDropChanceModel>{
            "dropChance": 0.00028,
            "source": "",
            "sourceKind": "",
            "displayName": "Sentient Cereal Card"
        }),
        new CardDropChanceBase("CardsD11", <CardDropChanceModel>{
            "dropChance": 0.0014,
            "source": "FishSmall",
            "sourceKind": "Drop",
            "displayName": "Bloach Card"
        }),
        new CardDropChanceBase("CardsD2", <CardDropChanceModel>{
            "dropChance": 8e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Platinum Ore Card"
        }),
        new CardDropChanceBase("CardsD3", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Void Ore Card"
        }),
        new CardDropChanceBase("CardsD4", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Lustre Ore Card"
        }),
        new CardDropChanceBase("CardsD5", <CardDropChanceModel>{
            "dropChance": 0.00012,
            "source": "",
            "sourceKind": "",
            "displayName": "Potty Rolls Card"
        }),
        new CardDropChanceBase("CardsD6", <CardDropChanceModel>{
            "dropChance": 0.00013,
            "source": "",
            "sourceKind": "",
            "displayName": "Veiny Logs Card"
        }),
        new CardDropChanceBase("CardsD7", <CardDropChanceModel>{
            "dropChance": 0.00011,
            "source": "",
            "sourceKind": "",
            "displayName": "Tropilogs Card"
        }),
        new CardDropChanceBase("CardsD8", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Tundra Logs Card"
        }),
        new CardDropChanceBase("CardsD9", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "source": "",
            "sourceKind": "",
            "displayName": "Fruitfly Card"
        }),
        new CardDropChanceBase("CardsE0", <CardDropChanceModel>{
            "dropChance": 0.01,
            "source": "",
            "sourceKind": "",
            "displayName": "Sheepie Card"
        }),
        new CardDropChanceBase("CardsE1", <CardDropChanceModel>{
            "dropChance": 0.008,
            "source": "",
            "sourceKind": "",
            "displayName": "Frost Flake Card"
        }),
        new CardDropChanceBase("CardsE10", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Bop Box Card"
        }),
        new CardDropChanceBase("CardsE11", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Neyeptune Card"
        }),
        new CardDropChanceBase("CardsE12", <CardDropChanceModel>{
            "dropChance": 0.01,
            "source": "",
            "sourceKind": "",
            "displayName": "Xylobone Card"
        }),
        new CardDropChanceBase("CardsE13", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Bloodbone Card"
        }),
        new CardDropChanceBase("CardsE14", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Dedotated Ram Card"
        }),
        new CardDropChanceBase("CardsE15", <CardDropChanceModel>{
            "dropChance": 0.008,
            "source": "",
            "sourceKind": "",
            "displayName": "Crystal Cattle Card"
        }),
        new CardDropChanceBase("CardsE2", <CardDropChanceModel>{
            "dropChance": 0.004,
            "source": "",
            "sourceKind": "",
            "displayName": "Sir Stache Card"
        }),
        new CardDropChanceBase("CardsE3", <CardDropChanceModel>{
            "dropChance": 0.002,
            "source": "",
            "sourceKind": "",
            "displayName": "Bloque Card"
        }),
        new CardDropChanceBase("CardsE4", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "",
            "sourceKind": "",
            "displayName": "Mamooth Card"
        }),
        new CardDropChanceBase("CardsE5", <CardDropChanceModel>{
            "dropChance": 0.0005,
            "source": "",
            "sourceKind": "",
            "displayName": "Snowman Card"
        }),
        new CardDropChanceBase("CardsE6", <CardDropChanceModel>{
            "dropChance": 0.0003,
            "source": "",
            "sourceKind": "",
            "displayName": "Penguin Card"
        }),
        new CardDropChanceBase("CardsE7", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Thermister Card"
        }),
        new CardDropChanceBase("CardsE8", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Quenchie Card"
        }),
        new CardDropChanceBase("CardsE9", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Cryosnake Card"
        }),
        new CardDropChanceBase("CardsF12", <CardDropChanceModel>{
            "dropChance": 4e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Cubed Logs Card"
        }),
        new CardDropChanceBase("CardsF13", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Alien Hive Chunk Card"
        }),
        new CardDropChanceBase("CardsF14", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Worker Bee Card"
        }),
        new CardDropChanceBase("CardsF15", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Fairy Card"
        }),
        new CardDropChanceBase("CardsF16", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Starfire Ore Card"
        }),
        new CardDropChanceBase("CardsF2", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "",
            "sourceKind": "",
            "displayName": "Wispy Lumber Card"
        }),
        new CardDropChanceBase("CardsF20", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "FishMed",
            "sourceKind": "Drop",
            "displayName": "Skelefish Card"
        }),
        new CardDropChanceBase("CardsF21", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "source": "FishMed",
            "sourceKind": "Drop",
            "displayName": "Sand Shark Card"
        }),
        new CardDropChanceBase("CardsF22", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "FishMed",
            "sourceKind": "Drop",
            "displayName": "Manta Ray Card"
        }),
        new CardDropChanceBase("CardsF23", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "source": "FishMed",
            "sourceKind": "Drop",
            "displayName": "Kraken Card"
        }),
        new CardDropChanceBase("CardsF24", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Maple Logs Card"
        }),
        new CardDropChanceBase("CardsF25", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Dandielogs Card"
        }),
        new CardDropChanceBase("CardsF26", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Scarab Card"
        }),
        new CardDropChanceBase("CardsF27", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Dust Mote Card"
        }),
        new CardDropChanceBase("CardsF29", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Dreadlo Ore Card"
        }),
        new CardDropChanceBase("CardsF30", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "FishBig",
            "sourceKind": "Drop",
            "displayName": "Icefish Card"
        }),
        new CardDropChanceBase("CardsF31", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "source": "FishBig",
            "sourceKind": "Drop",
            "displayName": "Shellfish Card"
        }),
        new CardDropChanceBase("CardsF32", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "FishBig",
            "sourceKind": "Drop",
            "displayName": "Jumbo Shrimp Card"
        }),
        new CardDropChanceBase("CardsF33", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "source": "FishBig",
            "sourceKind": "Drop",
            "displayName": "Caulifish Card"
        }),
        new CardDropChanceBase("CardsF34", <CardDropChanceModel>{
            "dropChance": 4e-08,
            "source": "",
            "sourceKind": "",
            "displayName": "Bamboo Logs Card"
        }),
        new CardDropChanceBase("CardsF35", <CardDropChanceModel>{
            "dropChance": 4e-08,
            "source": "",
            "sourceKind": "",
            "displayName": "Effervescent Logs Card"
        }),
        new CardDropChanceBase("CardsF37", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Ladybug Card"
        }),
        new CardDropChanceBase("CardsF38", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Firefly Card"
        }),
        new CardDropChanceBase("CardsF39", <CardDropChanceModel>{
            "dropChance": 2e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Godshard Ore Card"
        }),
        new CardDropChanceBase("CardsF40", <CardDropChanceModel>{
            "dropChance": 1e-08,
            "source": "",
            "sourceKind": "",
            "displayName": "Seaweed Logs Card"
        }),
        new CardDropChanceBase("CardsF41", <CardDropChanceModel>{
            "dropChance": 0.0002,
            "source": "Spelunking0",
            "sourceKind": "Drop",
            "displayName": "Fearful Tunnel Card"
        }),
        new CardDropChanceBase("CardsF42", <CardDropChanceModel>{
            "dropChance": 8e-05,
            "source": "Spelunking1",
            "sourceKind": "Drop",
            "displayName": "Decaying Crevasse Card"
        }),
        new CardDropChanceBase("CardsF43", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "source": "Spelunking2",
            "sourceKind": "Drop",
            "displayName": "Buried Church Card"
        }),
        new CardDropChanceBase("CardsF44", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Prehistrium Ore Card"
        }),
        new CardDropChanceBase("CardsF46", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "source": "Bug15",
            "sourceKind": "Drop",
            "displayName": "Fractal Fly Card"
        }),
        new CardDropChanceBase("CardsF48", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "source": "Spelunking3",
            "sourceKind": "Drop",
            "displayName": "One Way Opening Card"
        }),
        new CardDropChanceBase("CardsF49", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "source": "Spelunking4",
            "sourceKind": "Drop",
            "displayName": "Plunder Cranny Card"
        }),
        new CardDropChanceBase("CardsF50", <CardDropChanceModel>{
            "dropChance": 3e-07,
            "source": "Spelunking5",
            "sourceKind": "Drop",
            "displayName": "Kelp Forest Card"
        }),
        new CardDropChanceBase("CardsF51", <CardDropChanceModel>{
            "dropChance": 2e-07,
            "source": "Spelunking6",
            "sourceKind": "Drop",
            "displayName": "Burned Tunnel Card"
        }),
        new CardDropChanceBase("CardsF8", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "source": "",
            "sourceKind": "",
            "displayName": "Mosquisnow Card"
        }),
        new CardDropChanceBase("CardsF9", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "source": "",
            "sourceKind": "",
            "displayName": "Flycicle Card"
        }),
        new CardDropChanceBase("CardsG1", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Purp Mushroom Card"
        }),
        new CardDropChanceBase("CardsG10", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Clammie Card"
        }),
        new CardDropChanceBase("CardsG11", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Octodar Card"
        }),
        new CardDropChanceBase("CardsG12", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Flombeige Card"
        }),
        new CardDropChanceBase("CardsG13", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Stilted Seeker Card"
        }),
        new CardDropChanceBase("CardsG14", <CardDropChanceModel>{
            "dropChance": 0.008,
            "source": "",
            "sourceKind": "",
            "displayName": "Crystal Custard Card"
        }),
        new CardDropChanceBase("CardsG2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "TV Card"
        }),
        new CardDropChanceBase("CardsG3", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Donut Card"
        }),
        new CardDropChanceBase("CardsG4", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Demon Genie Card"
        }),
        new CardDropChanceBase("CardsG5", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Flying Worm Card"
        }),
        new CardDropChanceBase("CardsG6", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Soda Can Card"
        }),
        new CardDropChanceBase("CardsG7", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Gelatinous Cuboid Card"
        }),
        new CardDropChanceBase("CardsG8", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Choccie Card"
        }),
        new CardDropChanceBase("CardsG9", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Biggole Wurm Card"
        }),
        new CardDropChanceBase("CardsH1", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Suggma Card"
        }),
        new CardDropChanceBase("CardsH10", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Fire Spirit Card"
        }),
        new CardDropChanceBase("CardsH11", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Biggole Mole Card"
        }),
        new CardDropChanceBase("CardsH12", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Crawler Card"
        }),
        new CardDropChanceBase("CardsH13", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Tremor Wurm Card"
        }),
        new CardDropChanceBase("CardsH14", <CardDropChanceModel>{
            "dropChance": 0.006,
            "source": "",
            "sourceKind": "",
            "displayName": "Crystal Capybara Card"
        }),
        new CardDropChanceBase("CardsH15", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Gloomie Mushroom Card"
        }),
        new CardDropChanceBase("CardsH16", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Ancient Golem Card"
        }),
        new CardDropChanceBase("CardsH17", <CardDropChanceModel>{
            "dropChance": 0.05,
            "source": "",
            "sourceKind": "",
            "displayName": "Crystal Glunko Card"
        }),
        new CardDropChanceBase("CardsH2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Maccie Card"
        }),
        new CardDropChanceBase("CardsH3", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Mister Brightside Card"
        }),
        new CardDropChanceBase("CardsH4", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Cheese Nub Card"
        }),
        new CardDropChanceBase("CardsH5", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Stiltmole Card"
        }),
        new CardDropChanceBase("CardsH6", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Molti Card"
        }),
        new CardDropChanceBase("CardsH7", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Purgatory Stalker Card"
        }),
        new CardDropChanceBase("CardsH8", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Citringe Card"
        }),
        new CardDropChanceBase("CardsH9", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Lampar Card"
        }),
        new CardDropChanceBase("CardsI1", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Sprout Spirit Card"
        }),
        new CardDropChanceBase("CardsI10", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Ceramic Spirit Card"
        }),
        new CardDropChanceBase("CardsI11", <CardDropChanceModel>{
            "dropChance": 8e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Skydoggie Spirit Card"
        }),
        new CardDropChanceBase("CardsI12", <CardDropChanceModel>{
            "dropChance": 6e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Royal Egg Card"
        }),
        new CardDropChanceBase("CardsI13", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Minichief Spirit Card"
        }),
        new CardDropChanceBase("CardsI14", <CardDropChanceModel>{
            "dropChance": 4e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Samurai Guardian Card"
        }),
        new CardDropChanceBase("CardsI15", <CardDropChanceModel>{
            "dropChance": 0.002,
            "source": "",
            "sourceKind": "",
            "displayName": "Crystal Candalight Card"
        }),
        new CardDropChanceBase("CardsI2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Ricecake Card"
        }),
        new CardDropChanceBase("CardsI3", <CardDropChanceModel>{
            "dropChance": 1.5e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "River Spirit Card"
        }),
        new CardDropChanceBase("CardsI4", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Baby Troll Card"
        }),
        new CardDropChanceBase("CardsI5", <CardDropChanceModel>{
            "dropChance": 8e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Woodlin Spirit Card"
        }),
        new CardDropChanceBase("CardsI6", <CardDropChanceModel>{
            "dropChance": 6e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Bamboo Spirit Card"
        }),
        new CardDropChanceBase("CardsI7", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Lantern Spirit Card"
        }),
        new CardDropChanceBase("CardsI8", <CardDropChanceModel>{
            "dropChance": 3e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Mama Troll Card"
        }),
        new CardDropChanceBase("CardsI9", <CardDropChanceModel>{
            "dropChance": 2e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Leek Spirit Card"
        }),
        new CardDropChanceBase("CardsJ1", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Equinox Broadbass Card"
        }),
        new CardDropChanceBase("CardsJ10", <CardDropChanceModel>{
            "dropChance": 2e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Spearfish Card"
        }),
        new CardDropChanceBase("CardsJ11", <CardDropChanceModel>{
            "dropChance": 1.5e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Coralcave Crab Card"
        }),
        new CardDropChanceBase("CardsJ12", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Coralcave Guardian Card"
        }),
        new CardDropChanceBase("CardsJ13", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Trench Fish Card"
        }),
        new CardDropChanceBase("CardsJ14", <CardDropChanceModel>{
            "dropChance": 7e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Boomy Mine Card"
        }),
        new CardDropChanceBase("CardsJ15", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Pirate Underling Card"
        }),
        new CardDropChanceBase("CardsJ16", <CardDropChanceModel>{
            "dropChance": 3e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Eggroll Card"
        }),
        new CardDropChanceBase("CardsJ17", <CardDropChanceModel>{
            "dropChance": 1.5e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Jellofish Card"
        }),
        new CardDropChanceBase("CardsJ18", <CardDropChanceModel>{
            "dropChance": 7e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Kelpfish Card"
        }),
        new CardDropChanceBase("CardsJ19", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Mantaray Card"
        }),
        new CardDropChanceBase("CardsJ2", <CardDropChanceModel>{
            "dropChance": 6e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Doodlefish Card"
        }),
        new CardDropChanceBase("CardsJ20", <CardDropChanceModel>{
            "dropChance": 2e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Glowfish Card"
        }),
        new CardDropChanceBase("CardsJ21", <CardDropChanceModel>{
            "dropChance": 1.5e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Ancientfish Card"
        }),
        new CardDropChanceBase("CardsJ22", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Magni Pufferfin Card"
        }),
        new CardDropChanceBase("CardsJ23", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Pirate Deckhand Card"
        }),
        new CardDropChanceBase("CardsJ24", <CardDropChanceModel>{
            "dropChance": 3e-08,
            "source": "",
            "sourceKind": "",
            "displayName": "Dreadnaught Captain Card"
        }),
        new CardDropChanceBase("CardsJ3", <CardDropChanceModel>{
            "dropChance": 2.5e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Eamsy Earl Card"
        }),
        new CardDropChanceBase("CardsJ4", <CardDropChanceModel>{
            "dropChance": 1.5e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Shellslug Card"
        }),
        new CardDropChanceBase("CardsJ5", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Balloonfish Card"
        }),
        new CardDropChanceBase("CardsJ6", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "source": "",
            "sourceKind": "",
            "displayName": "Noble Clam Card"
        }),
        new CardDropChanceBase("CardsJ7", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Litterfish Card"
        }),
        new CardDropChanceBase("CardsJ8", <CardDropChanceModel>{
            "dropChance": 4e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Pufferblob Card"
        }),
        new CardDropChanceBase("CardsJ9", <CardDropChanceModel>{
            "dropChance": 3e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Demonblub Card"
        }),
        new CardDropChanceBase("CardsJ99", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "source": "",
            "sourceKind": "",
            "displayName": "Crystal Cuttlefish Card"
        }),
        new CardDropChanceBase("CardsK1", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Sparkie Ore Card"
        }),
        new CardDropChanceBase("CardsK10", <CardDropChanceModel>{
            "dropChance": 1e-10,
            "source": "",
            "sourceKind": "",
            "displayName": "Bauble Ore Card"
        }),
        new CardDropChanceBase("CardsK11", <CardDropChanceModel>{
            "dropChance": 2e-11,
            "source": "",
            "sourceKind": "",
            "displayName": "Gemerald Ore Card"
        }),
        new CardDropChanceBase("CardsK12", <CardDropChanceModel>{
            "dropChance": 1e-11,
            "source": "",
            "sourceKind": "",
            "displayName": "Topazium Ore Card"
        }),
        new CardDropChanceBase("CardsK13", <CardDropChanceModel>{
            "dropChance": 7e-12,
            "source": "",
            "sourceKind": "",
            "displayName": "Quartz Ore Card"
        }),
        new CardDropChanceBase("CardsK14", <CardDropChanceModel>{
            "dropChance": 3e-12,
            "source": "",
            "sourceKind": "",
            "displayName": "Behemoure Ore Card"
        }),
        new CardDropChanceBase("CardsK2", <CardDropChanceModel>{
            "dropChance": 6e-08,
            "source": "",
            "sourceKind": "",
            "displayName": "Flintil Ore Card"
        }),
        new CardDropChanceBase("CardsK3", <CardDropChanceModel>{
            "dropChance": 4e-08,
            "source": "",
            "sourceKind": "",
            "displayName": "Lunarite Ore Card"
        }),
        new CardDropChanceBase("CardsK4", <CardDropChanceModel>{
            "dropChance": 2e-08,
            "source": "",
            "sourceKind": "",
            "displayName": "Celestium Ore Card"
        }),
        new CardDropChanceBase("CardsK5", <CardDropChanceModel>{
            "dropChance": 1e-08,
            "source": "",
            "sourceKind": "",
            "displayName": "Faberge Ore Card"
        }),
        new CardDropChanceBase("CardsK6", <CardDropChanceModel>{
            "dropChance": 5e-09,
            "source": "",
            "sourceKind": "",
            "displayName": "Vampirium Ore Card"
        }),
        new CardDropChanceBase("CardsK7", <CardDropChanceModel>{
            "dropChance": 2e-09,
            "source": "",
            "sourceKind": "",
            "displayName": "Glausse Ore Card"
        }),
        new CardDropChanceBase("CardsK8", <CardDropChanceModel>{
            "dropChance": 8e-10,
            "source": "",
            "sourceKind": "",
            "displayName": "Evermere Ore Card"
        }),
        new CardDropChanceBase("CardsK9", <CardDropChanceModel>{
            "dropChance": 5e-10,
            "source": "",
            "sourceKind": "",
            "displayName": "Molt Ore Card"
        }),
        new CardDropChanceBase("CardsX0", <CardDropChanceModel>{
            "dropChance": 0.004,
            "source": "frogP",
            "sourceKind": "Dungeon",
            "displayName": "Poisonic Frog Card"
        }),
        new CardDropChanceBase("CardsX1", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "source": "frogD",
            "sourceKind": "Dungeon",
            "displayName": "Globohopper Card"
        }),
        new CardDropChanceBase("CardsX10", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "source": "potatoB",
            "sourceKind": "Dungeon",
            "displayName": "Crescent Spud Card"
        }),
        new CardDropChanceBase("CardsX11", <CardDropChanceModel>{
            "dropChance": 0.02,
            "source": "snakeZ",
            "sourceKind": "Dungeon",
            "displayName": "Snakenhotep Card"
        }),
        new CardDropChanceBase("CardsX14", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "source": "frogR",
            "sourceKind": "Dungeon",
            "displayName": "Lava Slimer Card"
        }),
        new CardDropChanceBase("CardsX15", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "source": "frogW",
            "sourceKind": "Dungeon",
            "displayName": "Chromatium Frog Card"
        }),
        new CardDropChanceBase("CardsX16", <CardDropChanceModel>{
            "dropChance": 0.07,
            "source": "totem",
            "sourceKind": "Dungeon",
            "displayName": "Lazlo Card"
        }),
        new CardDropChanceBase("CardsX17", <CardDropChanceModel>{
            "dropChance": 0.017,
            "source": "iceknight",
            "sourceKind": "Dungeon",
            "displayName": "Ice Guard Card"
        }),
        new CardDropChanceBase("CardsX18", <CardDropChanceModel>{
            "dropChance": 0.02,
            "source": "iceBossZ",
            "sourceKind": "Dungeon",
            "displayName": "Glaciaxus Card"
        }),
        new CardDropChanceBase("CardsX2", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "source": "frogY",
            "sourceKind": "Dungeon",
            "displayName": "King Frog Card"
        }),
        new CardDropChanceBase("CardsX22", <CardDropChanceModel>{
            "dropChance": 0.004,
            "source": "frogGG",
            "sourceKind": "Dungeon",
            "displayName": "Eldritch Croaker Card"
        }),
        new CardDropChanceBase("CardsX3", <CardDropChanceModel>{
            "dropChance": 0.04,
            "source": "frogGR",
            "sourceKind": "Dungeon",
            "displayName": "Grandfrogger Card"
        }),
        new CardDropChanceBase("CardsX6", <CardDropChanceModel>{
            "dropChance": 0.005,
            "source": "target",
            "sourceKind": "Dungeon",
            "displayName": "Target Card"
        }),
        new CardDropChanceBase("CardsX7", <CardDropChanceModel>{
            "dropChance": 0.008,
            "source": "rocky",
            "sourceKind": "Dungeon",
            "displayName": "Grumblo Card"
        }),
        new CardDropChanceBase("CardsX8", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "source": "cactus",
            "sourceKind": "Dungeon",
            "displayName": "Cactopunk Card"
        }),
        new CardDropChanceBase("CardsX9", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "source": "steakR",
            "sourceKind": "Dungeon",
            "displayName": "Beefie Card"
        }),
        new CardDropChanceBase("CardsY0", <CardDropChanceModel>{
            "dropChance": 0.05,
            "source": "",
            "sourceKind": "",
            "displayName": "Ghost Card"
        }),
        new CardDropChanceBase("CardsY10", <CardDropChanceModel>{
            "dropChance": 0.03,
            "source": "",
            "sourceKind": "",
            "displayName": "Mr Blueberry Card"
        }),
        new CardDropChanceBase("CardsY11", <CardDropChanceModel>{
            "dropChance": 0.05,
            "source": "",
            "sourceKind": "",
            "displayName": "Coastiolyte Card"
        }),
        new CardDropChanceBase("CardsY13", <CardDropChanceModel>{
            "dropChance": 0.03,
            "source": "",
            "sourceKind": "",
            "displayName": "Plasti Doug Card"
        }),
        new CardDropChanceBase("CardsY2", <CardDropChanceModel>{
            "dropChance": 0.05,
            "source": "SummerEvent2",
            "sourceKind": "Drop",
            "displayName": "Meaning of Giftmas Card"
        }),
        new CardDropChanceBase("CardsY3", <CardDropChanceModel>{
            "dropChance": 0.085,
            "source": "",
            "sourceKind": "",
            "displayName": "Valenslime Card"
        }),
        new CardDropChanceBase("CardsY6", <CardDropChanceModel>{
            "dropChance": 0.05,
            "source": "",
            "sourceKind": "",
            "displayName": "Floofie Card"
        }),
        new CardDropChanceBase("CardsY7", <CardDropChanceModel>{
            "dropChance": 0.05,
            "source": "",
            "sourceKind": "",
            "displayName": "Shell Snake Card"
        }),
        new CardDropChanceBase("CardsZ0", <CardDropChanceModel>{
            "dropChance": 0.03,
            "source": "",
            "sourceKind": "",
            "displayName": "Baba Yaga Card"
        }),
        new CardDropChanceBase("CardsZ1", <CardDropChanceModel>{
            "dropChance": 0.03,
            "source": "",
            "sourceKind": "",
            "displayName": "Dr Defecaus Card"
        }),
        new CardDropChanceBase("CardsZ10", <CardDropChanceModel>{
            "dropChance": 0.004,
            "source": "",
            "sourceKind": "",
            "displayName": "Massive Troll Card"
        }),
        new CardDropChanceBase("CardsZ11", <CardDropChanceModel>{
            "dropChance": 0.002,
            "source": "",
            "sourceKind": "",
            "displayName": "Chaotic Troll Card"
        }),
        new CardDropChanceBase("CardsZ12", <CardDropChanceModel>{
            "dropChance": 0.2,
            "source": "",
            "sourceKind": "",
            "displayName": "Dilapidated Slush Card"
        }),
        new CardDropChanceBase("CardsZ13", <CardDropChanceModel>{
            "dropChance": 0.2,
            "source": "",
            "sourceKind": "",
            "displayName": "Mutated Mush Card"
        }),
        new CardDropChanceBase("CardsZ14", <CardDropChanceModel>{
            "dropChance": 0.02,
            "source": "",
            "sourceKind": "",
            "displayName": "Radiant Amarok Card"
        }),
        new CardDropChanceBase("CardsZ15", <CardDropChanceModel>{
            "dropChance": 0.02,
            "source": "",
            "sourceKind": "",
            "displayName": "Gilded Efaunt Card"
        }),
        new CardDropChanceBase("CardsZ16", <CardDropChanceModel>{
            "dropChance": 0.002,
            "source": "",
            "sourceKind": "",
            "displayName": "Blighted Chizoar Card"
        }),
        new CardDropChanceBase("CardsZ17", <CardDropChanceModel>{
            "dropChance": 0.003,
            "source": "",
            "sourceKind": "",
            "displayName": "Blitzkrieg Troll Card"
        }),
        new CardDropChanceBase("CardsZ18", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "source": "",
            "sourceKind": "",
            "displayName": "Kattlekruk Card"
        }),
        new CardDropChanceBase("CardsZ19", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "source": "",
            "sourceKind": "",
            "displayName": "Chaotic Kattlekruk Card"
        }),
        new CardDropChanceBase("CardsZ2", <CardDropChanceModel>{
            "dropChance": 0.04,
            "source": "",
            "sourceKind": "",
            "displayName": "Amarok Card"
        }),
        new CardDropChanceBase("CardsZ20", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "source": "",
            "sourceKind": "",
            "displayName": "Sacrilegious Kattlekruk Card"
        }),
        new CardDropChanceBase("CardsZ21", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "",
            "sourceKind": "",
            "displayName": "Emperor Card"
        }),
        new CardDropChanceBase("CardsZ22", <CardDropChanceModel>{
            "dropChance": 0.0005,
            "source": "Boss6A",
            "sourceKind": "Drop",
            "displayName": "Chaotic Emperor Card"
        }),
        new CardDropChanceBase("CardsZ23", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "source": "Boss6A",
            "sourceKind": "Drop",
            "displayName": "Sovereign Emperor Card"
        }),
        new CardDropChanceBase("CardsZ24", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "",
            "sourceKind": "",
            "displayName": "Domeo Magmus Card"
        }),
        new CardDropChanceBase("CardsZ25", <CardDropChanceModel>{
            "dropChance": 0.001,
            "source": "",
            "sourceKind": "",
            "displayName": "Demented Spiritlord Card"
        }),
        new CardDropChanceBase("CardsZ26", <CardDropChanceModel>{
            "dropChance": 0.99,
            "source": "",
            "sourceKind": "",
            "displayName": "Glunko The Massive Card"
        }),
        new CardDropChanceBase("CardsZ27", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "source": "",
            "sourceKind": "",
            "displayName": "Verminous Card"
        }),
        new CardDropChanceBase("CardsZ3", <CardDropChanceModel>{
            "dropChance": 0.025,
            "source": "",
            "sourceKind": "",
            "displayName": "Efaunt Card"
        }),
        new CardDropChanceBase("CardsZ4", <CardDropChanceModel>{
            "dropChance": 0.02,
            "source": "",
            "sourceKind": "",
            "displayName": "Chaotic Amarok Card"
        }),
        new CardDropChanceBase("CardsZ5", <CardDropChanceModel>{
            "dropChance": 0.024,
            "source": "",
            "sourceKind": "",
            "displayName": "Biggie Hours Card"
        }),
        new CardDropChanceBase("CardsZ6", <CardDropChanceModel>{
            "dropChance": 0.04,
            "source": "",
            "sourceKind": "",
            "displayName": "King Doot Card"
        }),
        new CardDropChanceBase("CardsZ7", <CardDropChanceModel>{
            "dropChance": 0.016,
            "source": "",
            "sourceKind": "",
            "displayName": "Chaotic Efaunt Card"
        }),
        new CardDropChanceBase("CardsZ8", <CardDropChanceModel>{
            "dropChance": 0.007,
            "source": "",
            "sourceKind": "",
            "displayName": "Chizoar Card"
        }),
        new CardDropChanceBase("CardsZ9", <CardDropChanceModel>{
            "dropChance": 0.004,
            "source": "",
            "sourceKind": "",
            "displayName": "Chaotic Chizoar Card"
        })    
]
}
