import { CardDropChanceModel } from '../model/cardDropChanceModel';

export class CardDropChanceBase { constructor(public id: string, public data: CardDropChanceModel) { } }



export const initCardDropChanceRepo = () => {
    return [    
        new CardDropChanceBase("CardsZ27", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "displayName": "Verminous Card"
        }),
        new CardDropChanceBase("CardsA14", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Crystal Carrot Card"
        }),
        new CardDropChanceBase("CardsB13", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": "Crystal Crabal Card"
        }),
        new CardDropChanceBase("CardsE15", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": "Crystal Cattle Card"
        }),
        new CardDropChanceBase("CardsG14", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": "Crystal Custard Card"
        }),
        new CardDropChanceBase("CardsH14", <CardDropChanceModel>{
            "dropChance": 0.006,
            "displayName": "Crystal Capybara Card"
        }),
        new CardDropChanceBase("CardsI15", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": "Crystal Candalight Card"
        }),
        new CardDropChanceBase("CardsJ99", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": "Crystal Cuttlefish Card"
        }),
        new CardDropChanceBase("CardsA0", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": "Green Mushroom Card"
        }),
        new CardDropChanceBase("CardsA1", <CardDropChanceModel>{
            "dropChance": 0.1,
            "displayName": "Red Mushroom Card"
        }),
        new CardDropChanceBase("CardsA16", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Wood Mushroom Card"
        }),
        new CardDropChanceBase("CardsA2", <CardDropChanceModel>{
            "dropChance": 0.007,
            "displayName": "Frog Card"
        }),
        new CardDropChanceBase("CardsA3", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": "Bored Bean Card"
        }),
        new CardDropChanceBase("CardsA4", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": "Slime Card"
        }),
        new CardDropChanceBase("CardsA5", <CardDropChanceModel>{
            "dropChance": 0.023,
            "displayName": "Baby Boa Card"
        }),
        new CardDropChanceBase("CardsA6", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": "Carrotman Card"
        }),
        new CardDropChanceBase("CardsA7", <CardDropChanceModel>{
            "dropChance": 0.018,
            "displayName": "Glublin Card"
        }),
        new CardDropChanceBase("CardsA8", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": "Wode Board Card"
        }),
        new CardDropChanceBase("CardsA9", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Gigafrog Card"
        }),
        new CardDropChanceBase("CardsA12", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": "Walking Stick Card"
        }),
        new CardDropChanceBase("CardsA13", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": "Nutto Card"
        }),
        new CardDropChanceBase("CardsA10", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": "Poop Card"
        }),
        new CardDropChanceBase("CardsA11", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": "Rat Card"
        }),
        new CardDropChanceBase("CardsA15", <CardDropChanceModel>{
            "dropChance": 0.0015,
            "displayName": "Boop Card"
        }),
        new CardDropChanceBase("CardsZ0", <CardDropChanceModel>{
            "dropChance": 0.03,
            "displayName": "Baba Yaga Card"
        }),
        new CardDropChanceBase("CardsZ1", <CardDropChanceModel>{
            "dropChance": 0.03,
            "displayName": "Dr Defecaus Card"
        }),
        new CardDropChanceBase("CardsZ26", <CardDropChanceModel>{
            "dropChance": 0.99,
            "displayName": "Glunko The Massive Card"
        }),
        new CardDropChanceBase("CardsZ2", <CardDropChanceModel>{
            "dropChance": 0.045,
            "displayName": "Amarok Card"
        }),
        new CardDropChanceBase("CardsZ4", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": "Chaotic Amarok Card"
        }),
        new CardDropChanceBase("CardsZ14", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": "Radiant Amarok Card"
        }),
        new CardDropChanceBase("CardsB1", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Sandy Pot Card"
        }),
        new CardDropChanceBase("CardsB2", <CardDropChanceModel>{
            "dropChance": 0.009,
            "displayName": "Mimic Card"
        }),
        new CardDropChanceBase("CardsB3", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": "Crabcake Card"
        }),
        new CardDropChanceBase("CardsB12", <CardDropChanceModel>{
            "dropChance": 0.04,
            "displayName": "Dig Doug Card"
        }),
        new CardDropChanceBase("CardsB4", <CardDropChanceModel>{
            "dropChance": 0.007,
            "displayName": "Mafioso Card"
        }),
        new CardDropChanceBase("CardsB5", <CardDropChanceModel>{
            "dropChance": 0.006,
            "displayName": "Sand Castle Card"
        }),
        new CardDropChanceBase("CardsB6", <CardDropChanceModel>{
            "dropChance": 0.005,
            "displayName": "Pincermin Card"
        }),
        new CardDropChanceBase("CardsB7", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": "Mashed Potato Card"
        }),
        new CardDropChanceBase("CardsB8", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": "Tyson Card"
        }),
        new CardDropChanceBase("CardsB9", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Moonmoon Card"
        }),
        new CardDropChanceBase("CardsB10", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Sand Giant Card"
        }),
        new CardDropChanceBase("CardsB11", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Snelbie Card"
        }),
        new CardDropChanceBase("CardsZ5", <CardDropChanceModel>{
            "dropChance": 0.024,
            "displayName": "Biggie Hours Card"
        }),
        new CardDropChanceBase("CardsZ6", <CardDropChanceModel>{
            "dropChance": 0.04,
            "displayName": "King Doot Card"
        }),
        new CardDropChanceBase("CardsZ3", <CardDropChanceModel>{
            "dropChance": 0.025,
            "displayName": "Efaunt Card"
        }),
        new CardDropChanceBase("CardsZ7", <CardDropChanceModel>{
            "dropChance": 0.016,
            "displayName": "Chaotic Efaunt Card"
        }),
        new CardDropChanceBase("CardsZ15", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": "Gilded Efaunt Card"
        }),
        new CardDropChanceBase("CardsE0", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Sheepie Card"
        }),
        new CardDropChanceBase("CardsE1", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Frost Flake Card"
        }),
        new CardDropChanceBase("CardsE2", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": "Sir Stache Card"
        }),
        new CardDropChanceBase("CardsE14", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Dedotated Ram Card"
        }),
        new CardDropChanceBase("CardsE3", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": "Bloque Card"
        }),
        new CardDropChanceBase("CardsE4", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Mamooth Card"
        }),
        new CardDropChanceBase("CardsE5", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Snowman Card"
        }),
        new CardDropChanceBase("CardsE6", <CardDropChanceModel>{
            "dropChance": 0.0003,
            "displayName": "Penguin Card"
        }),
        new CardDropChanceBase("CardsE7", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Thermister Card"
        }),
        new CardDropChanceBase("CardsE8", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Quenchie Card"
        }),
        new CardDropChanceBase("CardsE9", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Cryosnake Card"
        }),
        new CardDropChanceBase("CardsE10", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Bop Box Card"
        }),
        new CardDropChanceBase("CardsE11", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Neyeptune Card"
        }),
        new CardDropChanceBase("CardsE12", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Xylobone Card"
        }),
        new CardDropChanceBase("CardsE13", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Bloodbone Card"
        }),
        new CardDropChanceBase("CardsZ8", <CardDropChanceModel>{
            "dropChance": 0.007,
            "displayName": "Chizoar Card"
        }),
        new CardDropChanceBase("CardsZ9", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": "Chaotic Chizoar Card"
        }),
        new CardDropChanceBase("CardsZ16", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": "Blighted Chizoar Card"
        }),
        new CardDropChanceBase("CardsZ12", <CardDropChanceModel>{
            "dropChance": 0.2,
            "displayName": "Dilapidated Slush Card"
        }),
        new CardDropChanceBase("CardsZ10", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": "Massive Troll Card"
        }),
        new CardDropChanceBase("CardsZ11", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": "Chaotic Troll Card"
        }),
        new CardDropChanceBase("CardsZ17", <CardDropChanceModel>{
            "dropChance": 0.003,
            "displayName": "Blitzkrieg Troll Card"
        }),
        new CardDropChanceBase("CardsZ13", <CardDropChanceModel>{
            "dropChance": 0.2,
            "displayName": "Mutated Mush Card"
        }),
        new CardDropChanceBase("CardsZ24", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Domeo Magmus Card"
        }),
        new CardDropChanceBase("CardsZ25", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Demented Spiritlord Card"
        }),
        new CardDropChanceBase("CardsG1", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Purp Mushroom Card"
        }),
        new CardDropChanceBase("CardsG2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "TV Card"
        }),
        new CardDropChanceBase("CardsG3", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Donut Card"
        }),
        new CardDropChanceBase("CardsG4", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Demon Genie Card"
        }),
        new CardDropChanceBase("CardsG6", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Soda Can Card"
        }),
        new CardDropChanceBase("CardsG5", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Flying Worm Card"
        }),
        new CardDropChanceBase("CardsG7", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Gelatinous Cuboid Card"
        }),
        new CardDropChanceBase("CardsG8", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Choccie Card"
        }),
        new CardDropChanceBase("CardsG9", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Biggole Wurm Card"
        }),
        new CardDropChanceBase("CardsG10", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Clammie Card"
        }),
        new CardDropChanceBase("CardsG11", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Octodar Card"
        }),
        new CardDropChanceBase("CardsG12", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Flombeige Card"
        }),
        new CardDropChanceBase("CardsG13", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Stilted Seeker Card"
        }),
        new CardDropChanceBase("CardsH1", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Suggma Card"
        }),
        new CardDropChanceBase("CardsH2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Maccie Card"
        }),
        new CardDropChanceBase("CardsH3", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Mister Brightside Card"
        }),
        new CardDropChanceBase("CardsH4", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Cheese Nub Card"
        }),
        new CardDropChanceBase("CardsH5", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Stiltmole Card"
        }),
        new CardDropChanceBase("CardsH6", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Molti Card"
        }),
        new CardDropChanceBase("CardsH7", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Purgatory Stalker Card"
        }),
        new CardDropChanceBase("CardsH8", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Citringe Card"
        }),
        new CardDropChanceBase("CardsH9", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Lampar Card"
        }),
        new CardDropChanceBase("CardsH10", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Fire Spirit Card"
        }),
        new CardDropChanceBase("CardsH11", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Biggole Mole Card"
        }),
        new CardDropChanceBase("CardsH12", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Crawler Card"
        }),
        new CardDropChanceBase("CardsH13", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Tremor Wurm Card"
        }),
        new CardDropChanceBase("CardsZ18", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "displayName": "Kattlekruk Card"
        }),
        new CardDropChanceBase("CardsZ19", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "displayName": "Chaotic Kattlekruk Card"
        }),
        new CardDropChanceBase("CardsZ20", <CardDropChanceModel>{
            "dropChance": 0.0008,
            "displayName": "Sacrilegious Kattlekruk Card"
        }),
        new CardDropChanceBase("CardsI1", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "displayName": "Sprout Spirit Card"
        }),
        new CardDropChanceBase("CardsI2", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Ricecake Card"
        }),
        new CardDropChanceBase("CardsI3", <CardDropChanceModel>{
            "dropChance": 1.5e-05,
            "displayName": "River Spirit Card"
        }),
        new CardDropChanceBase("CardsI4", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": "Baby Troll Card"
        }),
        new CardDropChanceBase("CardsI5", <CardDropChanceModel>{
            "dropChance": 8e-06,
            "displayName": "Woodlin Spirit Card"
        }),
        new CardDropChanceBase("CardsI6", <CardDropChanceModel>{
            "dropChance": 6e-06,
            "displayName": "Bamboo Spirit Card"
        }),
        new CardDropChanceBase("CardsI7", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": "Lantern Spirit Card"
        }),
        new CardDropChanceBase("CardsI8", <CardDropChanceModel>{
            "dropChance": 3e-06,
            "displayName": "Mama Troll Card"
        }),
        new CardDropChanceBase("CardsI9", <CardDropChanceModel>{
            "dropChance": 2e-06,
            "displayName": "Leek Spirit Card"
        }),
        new CardDropChanceBase("CardsI10", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": "Ceramic Spirit Card"
        }),
        new CardDropChanceBase("CardsI11", <CardDropChanceModel>{
            "dropChance": 8e-07,
            "displayName": "Skydoggie Spirit Card"
        }),
        new CardDropChanceBase("CardsI12", <CardDropChanceModel>{
            "dropChance": 6e-07,
            "displayName": "Royal Egg Card"
        }),
        new CardDropChanceBase("CardsI13", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "displayName": "Minichief Spirit Card"
        }),
        new CardDropChanceBase("CardsI14", <CardDropChanceModel>{
            "dropChance": 4e-07,
            "displayName": "Samurai Guardian Card"
        }),
        new CardDropChanceBase("CardsZ21", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Emperor Card"
        }),
        new CardDropChanceBase("CardsZ22", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Chaotic Emperor Card"
        }),
        new CardDropChanceBase("CardsZ23", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Sovereign Emperor Card"
        }),
        new CardDropChanceBase("CardsH15", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": "Gloomie Mushroom Card"
        }),
        new CardDropChanceBase("CardsH16", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": "Ancient Golem Card"
        }),
        new CardDropChanceBase("CardsH17", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": "Crystal Glunko Card"
        }),
        new CardDropChanceBase("CardsJ1", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": "Equinox Broadbass Card"
        }),
        new CardDropChanceBase("CardsJ2", <CardDropChanceModel>{
            "dropChance": 6e-06,
            "displayName": "Doodlefish Card"
        }),
        new CardDropChanceBase("CardsJ3", <CardDropChanceModel>{
            "dropChance": 2.5e-06,
            "displayName": "Eamsy Earl Card"
        }),
        new CardDropChanceBase("CardsJ4", <CardDropChanceModel>{
            "dropChance": 1.5e-06,
            "displayName": "Shellslug Card"
        }),
        new CardDropChanceBase("CardsJ5", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": "Balloonfish Card"
        }),
        new CardDropChanceBase("CardsJ6", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": "Noble Clam Card"
        }),
        new CardDropChanceBase("CardsJ7", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "displayName": "Litterfish Card"
        }),
        new CardDropChanceBase("CardsJ8", <CardDropChanceModel>{
            "dropChance": 4e-07,
            "displayName": "Pufferblob Card"
        }),
        new CardDropChanceBase("CardsJ9", <CardDropChanceModel>{
            "dropChance": 3e-07,
            "displayName": "Demonblub Card"
        }),
        new CardDropChanceBase("CardsJ10", <CardDropChanceModel>{
            "dropChance": 2e-07,
            "displayName": "Spearfish Card"
        }),
        new CardDropChanceBase("CardsJ11", <CardDropChanceModel>{
            "dropChance": 1.5e-07,
            "displayName": "Coralcave Crab Card"
        }),
        new CardDropChanceBase("CardsJ12", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "displayName": "Coralcave Guardian Card"
        }),
        new CardDropChanceBase("CardsJ13", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": "Trench Fish Card"
        }),
        new CardDropChanceBase("CardsJ14", <CardDropChanceModel>{
            "dropChance": 7e-06,
            "displayName": "Boomy Mine Card"
        }),
        new CardDropChanceBase("CardsJ15", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": "Pirate Underling Card"
        }),
        new CardDropChanceBase("CardsJ16", <CardDropChanceModel>{
            "dropChance": 3e-06,
            "displayName": "Eggroll Card"
        }),
        new CardDropChanceBase("CardsJ17", <CardDropChanceModel>{
            "dropChance": 1.5e-06,
            "displayName": "Jellofish Card"
        }),
        new CardDropChanceBase("CardsJ18", <CardDropChanceModel>{
            "dropChance": 7e-07,
            "displayName": "Kelpfish Card"
        }),
        new CardDropChanceBase("CardsJ19", <CardDropChanceModel>{
            "dropChance": 5e-07,
            "displayName": "Mantaray Card"
        }),
        new CardDropChanceBase("CardsJ20", <CardDropChanceModel>{
            "dropChance": 2e-07,
            "displayName": "Glowfish Card"
        }),
        new CardDropChanceBase("CardsJ21", <CardDropChanceModel>{
            "dropChance": 1.5e-07,
            "displayName": "Ancientfish Card"
        }),
        new CardDropChanceBase("CardsJ22", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "displayName": "Magni Pufferfin Card"
        }),
        new CardDropChanceBase("CardsJ23", <CardDropChanceModel>{
            "dropChance": 1e-07,
            "displayName": "Pirate Deckhand Card"
        }),
        new CardDropChanceBase("CardsJ24", <CardDropChanceModel>{
            "dropChance": 3e-08,
            "displayName": "Dreadnaught Captain Card"
        }),
        new CardDropChanceBase("CardsY0", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": "Ghost Card"
        }),
        new CardDropChanceBase("CardsY21", <CardDropChanceModel>{
            "dropChance": 0,
            "displayName": "Big Ol Giftmas Box Card"
        }),
        new CardDropChanceBase("CardsY3", <CardDropChanceModel>{
            "dropChance": 0.085,
            "displayName": "Valenslime Card"
        }),
        new CardDropChanceBase("CardsY6", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": "Floofie Card"
        }),
        new CardDropChanceBase("CardsY7", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": "Shell Snake Card"
        }),
        new CardDropChanceBase("CardsY10", <CardDropChanceModel>{
            "dropChance": 0.03,
            "displayName": "Mr Blueberry Card"
        }),
        new CardDropChanceBase("CardsY13", <CardDropChanceModel>{
            "dropChance": 0.03,
            "displayName": "Plasti Doug Card"
        }),
        new CardDropChanceBase("CardsY11", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": "Coastiolyte Card"
        }),
        new CardDropChanceBase("CardsY2", <CardDropChanceModel>{
            "dropChance": 0.05,
            "displayName": "Meaning of Giftmas Card"
        }),
        new CardDropChanceBase("CardsC1", <CardDropChanceModel>{
            "dropChance": 0.0002,
            "displayName": "Copper Ore Card"
        }),
        new CardDropChanceBase("CardsC2", <CardDropChanceModel>{
            "dropChance": 0.00013,
            "displayName": "Iron Ore Card"
        }),
        new CardDropChanceBase("CardsC3", <CardDropChanceModel>{
            "dropChance": 0.00011,
            "displayName": "Gold Ore Card"
        }),
        new CardDropChanceBase("CardsD2", <CardDropChanceModel>{
            "dropChance": 8e-05,
            "displayName": "Platinum Ore Card"
        }),
        new CardDropChanceBase("CardsD1", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": "Dementia Ore Card"
        }),
        new CardDropChanceBase("CardsD3", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": "Void Ore Card"
        }),
        new CardDropChanceBase("CardsD4", <CardDropChanceModel>{
            "dropChance": 6e-05,
            "displayName": "Lustre Ore Card"
        }),
        new CardDropChanceBase("CardsF16", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "displayName": "Starfire Ore Card"
        }),
        new CardDropChanceBase("CardsF29", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "displayName": "Dreadlo Ore Card"
        }),
        new CardDropChanceBase("CardsF39", <CardDropChanceModel>{
            "dropChance": 2e-06,
            "displayName": "Godshard Ore Card"
        }),
        new CardDropChanceBase("CardsF44", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": "Prehistrium Ore Card"
        }),
        new CardDropChanceBase("CardsC4", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "displayName": "Oak Logs Card"
        }),
        new CardDropChanceBase("CardsC5", <CardDropChanceModel>{
            "dropChance": 0.00029,
            "displayName": "Bleach Logs Card"
        }),
        new CardDropChanceBase("CardsC6", <CardDropChanceModel>{
            "dropChance": 0.01,
            "displayName": "Jungle Logs Card"
        }),
        new CardDropChanceBase("CardsC7", <CardDropChanceModel>{
            "dropChance": 0.00017,
            "displayName": "Forest Fibres Card"
        }),
        new CardDropChanceBase("CardsD6", <CardDropChanceModel>{
            "dropChance": 0.00013,
            "displayName": "Veiny Logs Card"
        }),
        new CardDropChanceBase("CardsD5", <CardDropChanceModel>{
            "dropChance": 0.00012,
            "displayName": "Potty Rolls Card"
        }),
        new CardDropChanceBase("CardsD7", <CardDropChanceModel>{
            "dropChance": 0.00011,
            "displayName": "Tropilogs Card"
        }),
        new CardDropChanceBase("CardsD8", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Tundra Logs Card"
        }),
        new CardDropChanceBase("CardsF2", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Wispy Lumber Card"
        }),
        new CardDropChanceBase("CardsF13", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": "Alien Hive Chunk Card"
        }),
        new CardDropChanceBase("CardsF12", <CardDropChanceModel>{
            "dropChance": 4e-05,
            "displayName": "Cubed Logs Card"
        }),
        new CardDropChanceBase("CardsF24", <CardDropChanceModel>{
            "dropChance": 1e-05,
            "displayName": "Maple Logs Card"
        }),
        new CardDropChanceBase("CardsF25", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": "Dandielogs Card"
        }),
        new CardDropChanceBase("CardsF34", <CardDropChanceModel>{
            "dropChance": 4e-08,
            "displayName": "Bamboo Logs Card"
        }),
        new CardDropChanceBase("CardsF35", <CardDropChanceModel>{
            "dropChance": 4e-08,
            "displayName": "Effervescent Logs Card"
        }),
        new CardDropChanceBase("CardsF40", <CardDropChanceModel>{
            "dropChance": 1e-08,
            "displayName": "Seaweed Logs Card"
        }),
        new CardDropChanceBase("CardsC11", <CardDropChanceModel>{
            "dropChance": 0.00042,
            "displayName": "Fly Card"
        }),
        new CardDropChanceBase("CardsC12", <CardDropChanceModel>{
            "dropChance": 0.0003,
            "displayName": "Butterfly Card"
        }),
        new CardDropChanceBase("CardsD10", <CardDropChanceModel>{
            "dropChance": 0.00028,
            "displayName": "Sentient Cereal Card"
        }),
        new CardDropChanceBase("CardsD9", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "displayName": "Fruitfly Card"
        }),
        new CardDropChanceBase("CardsF8", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "displayName": "Mosquisnow Card"
        }),
        new CardDropChanceBase("CardsF9", <CardDropChanceModel>{
            "dropChance": 0.00025,
            "displayName": "Flycicle Card"
        }),
        new CardDropChanceBase("CardsF14", <CardDropChanceModel>{
            "dropChance": 5e-05,
            "displayName": "Worker Bee Card"
        }),
        new CardDropChanceBase("CardsF15", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Fairy Card"
        }),
        new CardDropChanceBase("CardsF26", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Scarab Card"
        }),
        new CardDropChanceBase("CardsF27", <CardDropChanceModel>{
            "dropChance": 2e-05,
            "displayName": "Dust Mote Card"
        }),
        new CardDropChanceBase("CardsF37", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": "Ladybug Card"
        }),
        new CardDropChanceBase("CardsF38", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": "Firefly Card"
        }),
        new CardDropChanceBase("CardsF46", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": "Fractal Fly Card"
        }),
        new CardDropChanceBase("CardsF41", <CardDropChanceModel>{
            "dropChance": 0.0002,
            "displayName": "Fearful Tunnel Card"
        }),
        new CardDropChanceBase("CardsF42", <CardDropChanceModel>{
            "dropChance": 8e-05,
            "displayName": "Decaying Crevasse Card"
        }),
        new CardDropChanceBase("CardsF43", <CardDropChanceModel>{
            "dropChance": 3e-05,
            "displayName": "Buried Church Card"
        }),
        new CardDropChanceBase("CardsF48", <CardDropChanceModel>{
            "dropChance": 5e-06,
            "displayName": "One Way Opening Card"
        }),
        new CardDropChanceBase("CardsF49", <CardDropChanceModel>{
            "dropChance": 1e-06,
            "displayName": "Plunder Cranny Card"
        }),
        new CardDropChanceBase("CardsF50", <CardDropChanceModel>{
            "dropChance": 3e-07,
            "displayName": "Kelp Forest Card"
        }),
        new CardDropChanceBase("CardsC8", <CardDropChanceModel>{
            "dropChance": 0.002,
            "displayName": "Goldfish Card"
        }),
        new CardDropChanceBase("CardsC9", <CardDropChanceModel>{
            "dropChance": 0.0018,
            "displayName": "Hermit Can Card"
        }),
        new CardDropChanceBase("CardsC10", <CardDropChanceModel>{
            "dropChance": 0.0016,
            "displayName": "Jellyfish Card"
        }),
        new CardDropChanceBase("CardsD11", <CardDropChanceModel>{
            "dropChance": 0.0014,
            "displayName": "Bloach Card"
        }),
        new CardDropChanceBase("CardsF20", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Skelefish Card"
        }),
        new CardDropChanceBase("CardsF21", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "displayName": "Sand Shark Card"
        }),
        new CardDropChanceBase("CardsF22", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Manta Ray Card"
        }),
        new CardDropChanceBase("CardsF23", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "displayName": "Kraken Card"
        }),
        new CardDropChanceBase("CardsF30", <CardDropChanceModel>{
            "dropChance": 0.001,
            "displayName": "Icefish Card"
        }),
        new CardDropChanceBase("CardsF31", <CardDropChanceModel>{
            "dropChance": 0.0004,
            "displayName": "Shellfish Card"
        }),
        new CardDropChanceBase("CardsF32", <CardDropChanceModel>{
            "dropChance": 0.0001,
            "displayName": "Jumbo Shrimp Card"
        }),
        new CardDropChanceBase("CardsF33", <CardDropChanceModel>{
            "dropChance": 2.5e-05,
            "displayName": "Caulifish Card"
        }),
        new CardDropChanceBase("CardsX0", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": "Poisonic Frog Card"
        }),
        new CardDropChanceBase("CardsX1", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": "Globohopper Card"
        }),
        new CardDropChanceBase("CardsX2", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": "King Frog Card"
        }),
        new CardDropChanceBase("CardsX14", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": "Lava Slimer Card"
        }),
        new CardDropChanceBase("CardsX15", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": "Chromatium Frog Card"
        }),
        new CardDropChanceBase("CardsX22", <CardDropChanceModel>{
            "dropChance": 0.004,
            "displayName": "Eldritch Croaker Card"
        }),
        new CardDropChanceBase("CardsX3", <CardDropChanceModel>{
            "dropChance": 0.04,
            "displayName": "Grandfrogger Card"
        }),
        new CardDropChanceBase("CardsX6", <CardDropChanceModel>{
            "dropChance": 0.005,
            "displayName": "Target Card"
        }),
        new CardDropChanceBase("CardsX7", <CardDropChanceModel>{
            "dropChance": 0.008,
            "displayName": "Grumblo Card"
        }),
        new CardDropChanceBase("CardsX16", <CardDropChanceModel>{
            "dropChance": 0.07,
            "displayName": "Lazlo Card"
        }),
        new CardDropChanceBase("CardsX9", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": "Beefie Card"
        }),
        new CardDropChanceBase("CardsX8", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": "Cactopunk Card"
        }),
        new CardDropChanceBase("CardsX10", <CardDropChanceModel>{
            "dropChance": 0.0025,
            "displayName": "Crescent Spud Card"
        }),
        new CardDropChanceBase("CardsX11", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": "Snakenhotep Card"
        }),
        new CardDropChanceBase("CardsX18", <CardDropChanceModel>{
            "dropChance": 0.02,
            "displayName": "Glaciaxus Card"
        }),
        new CardDropChanceBase("CardsX17", <CardDropChanceModel>{
            "dropChance": 0.017,
            "displayName": "Ice Guard Card"
        })    
]
}
