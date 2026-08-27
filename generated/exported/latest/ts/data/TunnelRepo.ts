import { SpelunkingTunnelModel } from '../model/spelunkingTunnelModel';

export class SpelunkingTunnelBase { constructor(public index: number, public data: SpelunkingTunnelModel) { } }



export const initTunnelRepo = () => {
    return [    
        new SpelunkingTunnelBase(0, <SpelunkingTunnelModel>{
            "index": 0,
            "name": "Pebble Cove",
            "bossDepth": 6,
            "loreBonus": "World's End island & Omnipotent Artifact tier unlocked in Sailing!",
            "discoveries": [
                "Smol Pebbles",
                "Smooth Rocks",
                "Big Stone",
                "Gravel Pile",
                "Granite Stack",
                "Stonespire",
                "Scoundrel Pommsie"
            ]
        }),
        new SpelunkingTunnelBase(1, <SpelunkingTunnelModel>{
            "index": 1,
            "name": "Sedimeadow",
            "bossDepth": 10,
            "loreBonus": "Superbits in Gaming now has a 2nd page full of new upgrades!",
            "discoveries": [
                "Stubby Coral",
                "Fuzzy Fungi",
                "Vibrant Coral",
                "Spikey Shell",
                "Seaweed Tuft",
                "Giant Conch",
                "Coralissimus",
                "Esquire Numbo"
            ]
        }),
        new SpelunkingTunnelBase(2, <SpelunkingTunnelModel>{
            "index": 2,
            "name": "Rustbelt 03",
            "bossDepth": 19,
            "loreBonus": "Cards can now be upgraded to 6-Star Majestic quality!",
            "discoveries": [
                "Sheet Metal",
                "CTR Television",
                "Rusted Girders",
                "Corroded Pipe",
                "Sign of Haltage",
                "E-Waste Pile",
                "Scrap Heap",
                "No Man's Crossroad",
                "Sentinelbot 447"
            ]
        }),
        new SpelunkingTunnelBase(3, <SpelunkingTunnelModel>{
            "index": 3,
            "name": "Blushpit",
            "bossDepth": 29,
            "loreBonus": "Unlocks the Exotic Market tab & Medal seed type in Farming!",
            "discoveries": [
                "Lil Shroomie",
                "Fly Amanita",
                "Toadstool Sprouts",
                "Fungi Trunk",
                "Tabletop Shroomie",
                "Speckled Amanita",
                "Toadshool Thicket",
                "Rotwood Colony",
                "Plurabella",
                "Greg"
            ]
        }),
        new SpelunkingTunnelBase(4, <SpelunkingTunnelModel>{
            "index": 4,
            "name": "Chucklemire",
            "bossDepth": 39,
            "loreBonus": "Teal Summoning is now available, with new upgrades and opponents!",
            "discoveries": [
                "Cotton Candy",
                "Tiny Teddy",
                "Nacho Box",
                "Milk Stack",
                "Stuffed Grizzly",
                "Discarded Popcorn",
                "Broken Horsey",
                "Broken Dispenser",
                "Knockdown Tower",
                "Forgotten Funhouse",
                "Blind Gallopera"
            ]
        }),
        new SpelunkingTunnelBase(5, <SpelunkingTunnelModel>{
            "index": 5,
            "name": "Lunarheim",
            "bossDepth": 49,
            "loreBonus": "+30 Max LV for Cooking Meals! @ +1 Super Talent PTS! @ +2 Gallery Slots!",
            "discoveries": [
                "Skull Pile",
                "Stuck Sword",
                "Proud Flag",
                "Old Bones",
                "Wall Remnants",
                "Heroic Remains",
                "Knightly Twohander",
                "Vacant Throne",
                "Kingdom Flags",
                "Fallen Castle",
                "Monolith",
                "Esquire Skuumbus"
            ]
        }),
        new SpelunkingTunnelBase(6, <SpelunkingTunnelModel>{
            "index": 6,
            "name": "Bizarrio",
            "bossDepth": 69,
            "loreBonus": "Sigils can be upgraded a 4th time to Ethereal! @ Each one also gives +0.2% Prisma Bubble Multi!",
            "discoveries": [
                "Lil Peeper",
                "Snoozebox",
                "Stuckstream",
                "Stacked Gaze",
                "Upstairs",
                "Oz Mirror",
                "Flowffee",
                "Ordinary Door",
                "Grandmother Clock",
                "Implausible Statue",
                "Robust Mirror",
                "Persisting Time",
                "Mister Jazzie"
            ]
        }),
        new SpelunkingTunnelBase(7, <SpelunkingTunnelModel>{
            "index": 7,
            "name": "Glitter End",
            "bossDepth": 99,
            "loreBonus": "Get a brand new Shape for your Research Grid!",
            "discoveries": [
                "Opie",
                "Bloo",
                "Onyx",
                "Merald",
                "Gumborox",
                "Beeg Rubee",
                "Chaomeraldi",
                "Ammatheist",
                "Solidary Pilar",
                "Supreme Onyx",
                "Spagettical",
                "Flaming Lavarock",
                "Magnum Opus",
                "Bah Dazzul"
            ]
        }),
        new SpelunkingTunnelBase(8, <SpelunkingTunnelModel>{
            "index": 8,
            "name": "Scoutpost",
            "bossDepth": 114,
            "loreBonus": "Palette Colours now give 1.50x bonuses, and Palette Luck is +4% higher per Gaming LV",
            "discoveries": [
                "Snow",
                "Keep Out",
                "Radi Ooze",
                "Smolman",
                "Dead Tree",
                "Barbed Wire",
                "Small Sonar",
                "Cherno Bile",
                "Incognisnow",
                "Labeled Waste",
                "Artificial Tree",
                "Contained Impurity",
                "Legrange Sonar",
                "DMK Snowgoon",
                "SCP 4745"
            ]
        }),
        new SpelunkingTunnelBase(9, <SpelunkingTunnelModel>{
            "index": 9,
            "name": "Exiled Throne",
            "bossDepth": 129,
            "loreBonus": "1.50x chance for Marble Drops on Royal Guardians, and +50 Royal Guardian Talent PTS!",
            "discoveries": [
                "Candles",
                "Lil Jar",
                "Wreath",
                "Stool",
                "Candlssimo",
                "Vase of Air",
                "Barrier Rope",
                "Vase of Thistle",
                "Chair",
                "Marble Urn",
                "Holy Visage",
                "Candelabra",
                "Squarelumn",
                "Crown Jewel",
                "Vase of Sanctimony",
                "Esquire Morose"
            ]
        }),
        new SpelunkingTunnelBase(10, <SpelunkingTunnelModel>{
            "index": 10,
            "name": "Name11",
            "bossDepth": 64,
            "loreBonus": "10",
            "discoveries": []
        }),
        new SpelunkingTunnelBase(11, <SpelunkingTunnelModel>{
            "index": 11,
            "name": "Name12",
            "bossDepth": 69,
            "loreBonus": "11",
            "discoveries": []
        }),
        new SpelunkingTunnelBase(12, <SpelunkingTunnelModel>{
            "index": 12,
            "name": "Name13",
            "bossDepth": 79,
            "loreBonus": "12",
            "discoveries": []
        }),
        new SpelunkingTunnelBase(13, <SpelunkingTunnelModel>{
            "index": 13,
            "name": "Name14",
            "bossDepth": 100,
            "loreBonus": "13",
            "discoveries": []
        }),
        new SpelunkingTunnelBase(14, <SpelunkingTunnelModel>{
            "index": 14,
            "name": "Name15",
            "bossDepth": 120,
            "loreBonus": "14",
            "discoveries": []
        })    
]
}
