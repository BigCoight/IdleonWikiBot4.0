import { GameText } from '../model/gameText';
import { SpelunkingTunnelModel } from '../model/spelunkingTunnelModel';

export class SpelunkingTunnelBase { constructor(public index: number, public data: SpelunkingTunnelModel) { } }



export const initSpelunkingTunnelRepo = () => {
    return [    
        new SpelunkingTunnelBase(0, <SpelunkingTunnelModel>{
            "index": 0,
            "name": new GameText("Pebble_Cove"),
            "bossDepth": 7,
            "loreBonus": new GameText("World's_End_island_&_Omnipotent_Artifact_tier_unlocked_in_Sailing!"),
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
            "name": new GameText("Sedimeadow"),
            "bossDepth": 11,
            "loreBonus": new GameText("Superbits_in_Gaming_now_has_a_2nd_page_full_of_new_upgrades!"),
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
            "name": new GameText("Rustbelt_03"),
            "bossDepth": 20,
            "loreBonus": new GameText("Cards_can_now_be_upgraded_to_6-Star_Majestic_quality!"),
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
            "name": new GameText("Blushpit"),
            "bossDepth": 30,
            "loreBonus": new GameText("Unlocks_the_Exotic_Market_tab_&_Medal_seed_type_in_Farming!"),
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
            "name": new GameText("Chucklemire"),
            "bossDepth": 40,
            "loreBonus": new GameText("Teal_Summoning_is_now_available,_with_new_upgrades_and_opponents!"),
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
            "name": new GameText("Lunarheim"),
            "bossDepth": 50,
            "loreBonus": new GameText("+30_Max_LV_for_Cooking_Meals!_@_+1_Super_Talent_PTS!_@_+2_Gallery_Slots!"),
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
            "name": new GameText("Bizarrio"),
            "bossDepth": 70,
            "loreBonus": new GameText("Sigils_can_be_upgraded_a_4th_time_to_Ethereal!_@_Each_one_also_gives_+0.2%_Prisma_Bubble_Multi!"),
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
            "name": new GameText("Glitter_End"),
            "bossDepth": 100,
            "loreBonus": new GameText("Get_a_brand_new_Shape_for_your_Research_Grid!"),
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
            "name": new GameText("Scoutpost"),
            "bossDepth": 115,
            "loreBonus": new GameText("Palette_Colours_now_give_1.50x_bonuses,_and_Palette_Luck_is_+4%_higher_per_Gaming_LV"),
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
            "name": new GameText("Exiled_Throne"),
            "bossDepth": 130,
            "loreBonus": new GameText("1.50x_chance_for_Marble_Drops_on_Royal_Guardians,_and_+50_Royal_Guardian_Talent_PTS!"),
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
            "name": new GameText("Name11"),
            "bossDepth": 65,
            "loreBonus": new GameText("10"),
            "discoveries": []
        }),
        new SpelunkingTunnelBase(11, <SpelunkingTunnelModel>{
            "index": 11,
            "name": new GameText("Name12"),
            "bossDepth": 70,
            "loreBonus": new GameText("11"),
            "discoveries": []
        }),
        new SpelunkingTunnelBase(12, <SpelunkingTunnelModel>{
            "index": 12,
            "name": new GameText("Name13"),
            "bossDepth": 80,
            "loreBonus": new GameText("12"),
            "discoveries": []
        }),
        new SpelunkingTunnelBase(13, <SpelunkingTunnelModel>{
            "index": 13,
            "name": new GameText("Name14"),
            "bossDepth": 101,
            "loreBonus": new GameText("13"),
            "discoveries": []
        }),
        new SpelunkingTunnelBase(14, <SpelunkingTunnelModel>{
            "index": 14,
            "name": new GameText("Name15"),
            "bossDepth": 121,
            "loreBonus": new GameText("14"),
            "discoveries": []
        })    
]
}
