import { GameText } from '../model/gameText';
import { SlabItemModel } from '../model/slabItemModel';

export class SlabItemBase { constructor(public index: number, public data: SlabItemModel) { } }



export const initSlabItemSortRepo = () => {
    return [    
        new SlabItemBase(0, <SlabItemModel>{
            "order": 0,
            "internalName": "Copper",
            "displayName": new GameText("Copper_Ore")
        }),
        new SlabItemBase(1, <SlabItemModel>{
            "order": 1,
            "internalName": "Iron",
            "displayName": new GameText("Iron_Ore")
        }),
        new SlabItemBase(2, <SlabItemModel>{
            "order": 2,
            "internalName": "Gold",
            "displayName": new GameText("Gold_Ore")
        }),
        new SlabItemBase(3, <SlabItemModel>{
            "order": 3,
            "internalName": "Plat",
            "displayName": new GameText("Platinum_Ore")
        }),
        new SlabItemBase(4, <SlabItemModel>{
            "order": 4,
            "internalName": "Dementia",
            "displayName": new GameText("Dementia_Ore")
        }),
        new SlabItemBase(5, <SlabItemModel>{
            "order": 5,
            "internalName": "Void",
            "displayName": new GameText("Void_Ore")
        }),
        new SlabItemBase(6, <SlabItemModel>{
            "order": 6,
            "internalName": "Lustre",
            "displayName": new GameText("Lustre_Ore")
        }),
        new SlabItemBase(7, <SlabItemModel>{
            "order": 7,
            "internalName": "Starfire",
            "displayName": new GameText("Starfire_Ore")
        }),
        new SlabItemBase(8, <SlabItemModel>{
            "order": 8,
            "internalName": "Marble",
            "displayName": new GameText("Marble_Ore")
        }),
        new SlabItemBase(9, <SlabItemModel>{
            "order": 9,
            "internalName": "Motherlode",
            "displayName": new GameText("Motherlode_Ore")
        }),
        new SlabItemBase(10, <SlabItemModel>{
            "order": 10,
            "internalName": "Dreadlo",
            "displayName": new GameText("Dreadlo_Ore")
        }),
        new SlabItemBase(11, <SlabItemModel>{
            "order": 11,
            "internalName": "Godshard",
            "displayName": new GameText("Godshard_Ore")
        }),
        new SlabItemBase(12, <SlabItemModel>{
            "order": 12,
            "internalName": "Prehistrium",
            "displayName": new GameText("Prehistrium_Ore")
        }),
        new SlabItemBase(13, <SlabItemModel>{
            "order": 13,
            "internalName": "CopperBar",
            "displayName": new GameText("Copper_Bar")
        }),
        new SlabItemBase(14, <SlabItemModel>{
            "order": 14,
            "internalName": "IronBar",
            "displayName": new GameText("Iron_Bar")
        }),
        new SlabItemBase(15, <SlabItemModel>{
            "order": 15,
            "internalName": "GoldBar",
            "displayName": new GameText("Gold_Bar")
        }),
        new SlabItemBase(16, <SlabItemModel>{
            "order": 16,
            "internalName": "PlatBar",
            "displayName": new GameText("Platinum_Bar")
        }),
        new SlabItemBase(17, <SlabItemModel>{
            "order": 17,
            "internalName": "DementiaBar",
            "displayName": new GameText("Dementia_Bar")
        }),
        new SlabItemBase(18, <SlabItemModel>{
            "order": 18,
            "internalName": "VoidBar",
            "displayName": new GameText("Void_Bar")
        }),
        new SlabItemBase(19, <SlabItemModel>{
            "order": 19,
            "internalName": "LustreBar",
            "displayName": new GameText("Lustre_Bar")
        }),
        new SlabItemBase(20, <SlabItemModel>{
            "order": 20,
            "internalName": "StarfireBar",
            "displayName": new GameText("Starfire_Bar")
        }),
        new SlabItemBase(21, <SlabItemModel>{
            "order": 21,
            "internalName": "MarbleBar",
            "displayName": new GameText("Marble_Bar")
        }),
        new SlabItemBase(22, <SlabItemModel>{
            "order": 22,
            "internalName": "DreadloBar",
            "displayName": new GameText("Dreadlo_Bar")
        }),
        new SlabItemBase(23, <SlabItemModel>{
            "order": 23,
            "internalName": "GodshardBar",
            "displayName": new GameText("Godshard_Bar")
        }),
        new SlabItemBase(24, <SlabItemModel>{
            "order": 24,
            "internalName": "PrehistriumBar",
            "displayName": new GameText("Prehistrium_Bar")
        }),
        new SlabItemBase(25, <SlabItemModel>{
            "order": 25,
            "internalName": "OakTree",
            "displayName": new GameText("Oak_Logs")
        }),
        new SlabItemBase(26, <SlabItemModel>{
            "order": 26,
            "internalName": "BirchTree",
            "displayName": new GameText("Bleach_Logs")
        }),
        new SlabItemBase(27, <SlabItemModel>{
            "order": 27,
            "internalName": "JungleTree",
            "displayName": new GameText("Jungle_Logs")
        }),
        new SlabItemBase(28, <SlabItemModel>{
            "order": 28,
            "internalName": "ForestTree",
            "displayName": new GameText("Forest_Fibres")
        }),
        new SlabItemBase(29, <SlabItemModel>{
            "order": 29,
            "internalName": "ToiletTree",
            "displayName": new GameText("Potty_Rolls")
        }),
        new SlabItemBase(30, <SlabItemModel>{
            "order": 30,
            "internalName": "PalmTree",
            "displayName": new GameText("Tropilogs")
        }),
        new SlabItemBase(31, <SlabItemModel>{
            "order": 31,
            "internalName": "StumpTree",
            "displayName": new GameText("Veiny_Logs")
        }),
        new SlabItemBase(32, <SlabItemModel>{
            "order": 32,
            "internalName": "SaharanFoal",
            "displayName": new GameText("Tundra_Logs")
        }),
        new SlabItemBase(33, <SlabItemModel>{
            "order": 33,
            "internalName": "Tree7",
            "displayName": new GameText("Wispy_Lumber")
        }),
        new SlabItemBase(34, <SlabItemModel>{
            "order": 34,
            "internalName": "AlienTree",
            "displayName": new GameText("Alien_Hive_Chunk")
        }),
        new SlabItemBase(35, <SlabItemModel>{
            "order": 35,
            "internalName": "Tree8",
            "displayName": new GameText("Cubed_Logs")
        }),
        new SlabItemBase(36, <SlabItemModel>{
            "order": 36,
            "internalName": "Tree9",
            "displayName": new GameText("Maple_Logs")
        }),
        new SlabItemBase(37, <SlabItemModel>{
            "order": 37,
            "internalName": "Tree11",
            "displayName": new GameText("Willow_Logs")
        }),
        new SlabItemBase(38, <SlabItemModel>{
            "order": 38,
            "internalName": "Tree10",
            "displayName": new GameText("Dandielogs")
        }),
        new SlabItemBase(39, <SlabItemModel>{
            "order": 39,
            "internalName": "Tree12",
            "displayName": new GameText("Bamboo_Logs")
        }),
        new SlabItemBase(40, <SlabItemModel>{
            "order": 40,
            "internalName": "Tree13",
            "displayName": new GameText("Effervescent_Logs")
        }),
        new SlabItemBase(41, <SlabItemModel>{
            "order": 41,
            "internalName": "Tree14",
            "displayName": new GameText("Seaweed_Logs")
        }),
        new SlabItemBase(42, <SlabItemModel>{
            "order": 42,
            "internalName": "MotherlodeTREE",
            "displayName": new GameText("Everlog")
        }),
        new SlabItemBase(43, <SlabItemModel>{
            "order": 43,
            "internalName": "Leaf1",
            "displayName": new GameText("Grass_Leaf")
        }),
        new SlabItemBase(44, <SlabItemModel>{
            "order": 44,
            "internalName": "Leaf2",
            "displayName": new GameText("Twisty_Leaf")
        }),
        new SlabItemBase(45, <SlabItemModel>{
            "order": 45,
            "internalName": "Leaf3",
            "displayName": new GameText("Arctic_Leaf")
        }),
        new SlabItemBase(46, <SlabItemModel>{
            "order": 46,
            "internalName": "Leaf4",
            "displayName": new GameText("Galactic_Leaf")
        }),
        new SlabItemBase(47, <SlabItemModel>{
            "order": 47,
            "internalName": "Leaf5",
            "displayName": new GameText("Magma_Leaf")
        }),
        new SlabItemBase(48, <SlabItemModel>{
            "order": 48,
            "internalName": "Leaf6",
            "displayName": new GameText("Spirit_Leaf")
        }),
        new SlabItemBase(49, <SlabItemModel>{
            "order": 49,
            "internalName": "Fish1",
            "displayName": new GameText("Goldfish")
        }),
        new SlabItemBase(50, <SlabItemModel>{
            "order": 50,
            "internalName": "Fish2",
            "displayName": new GameText("Hermit_Can")
        }),
        new SlabItemBase(51, <SlabItemModel>{
            "order": 51,
            "internalName": "Fish3",
            "displayName": new GameText("Jellyfish")
        }),
        new SlabItemBase(52, <SlabItemModel>{
            "order": 52,
            "internalName": "Fish4",
            "displayName": new GameText("Bloach")
        }),
        new SlabItemBase(53, <SlabItemModel>{
            "order": 53,
            "internalName": "Fish5",
            "displayName": new GameText("Skelefish")
        }),
        new SlabItemBase(54, <SlabItemModel>{
            "order": 54,
            "internalName": "Fish6",
            "displayName": new GameText("Sand_Shark")
        }),
        new SlabItemBase(55, <SlabItemModel>{
            "order": 55,
            "internalName": "Fish7",
            "displayName": new GameText("Manta_Ray")
        }),
        new SlabItemBase(56, <SlabItemModel>{
            "order": 56,
            "internalName": "Fish8",
            "displayName": new GameText("Kraken")
        }),
        new SlabItemBase(57, <SlabItemModel>{
            "order": 57,
            "internalName": "Fish9",
            "displayName": new GameText("Icefish")
        }),
        new SlabItemBase(58, <SlabItemModel>{
            "order": 58,
            "internalName": "Fish10",
            "displayName": new GameText("Shellfish")
        }),
        new SlabItemBase(59, <SlabItemModel>{
            "order": 59,
            "internalName": "Fish11",
            "displayName": new GameText("Jumbo_Shrimp")
        }),
        new SlabItemBase(60, <SlabItemModel>{
            "order": 60,
            "internalName": "Fish12",
            "displayName": new GameText("Caulifish")
        }),
        new SlabItemBase(61, <SlabItemModel>{
            "order": 61,
            "internalName": "Fish13",
            "displayName": new GameText("Equinox_Fish")
        }),
        new SlabItemBase(62, <SlabItemModel>{
            "order": 62,
            "internalName": "Fish14",
            "displayName": new GameText("Trench_fish")
        }),
        new SlabItemBase(63, <SlabItemModel>{
            "order": 63,
            "internalName": "Bug1",
            "displayName": new GameText("Fly")
        }),
        new SlabItemBase(64, <SlabItemModel>{
            "order": 64,
            "internalName": "Bug2",
            "displayName": new GameText("Butterfly")
        }),
        new SlabItemBase(65, <SlabItemModel>{
            "order": 65,
            "internalName": "Bug3",
            "displayName": new GameText("Sentient_Cereal")
        }),
        new SlabItemBase(66, <SlabItemModel>{
            "order": 66,
            "internalName": "Bug4",
            "displayName": new GameText("Fruitfly")
        }),
        new SlabItemBase(67, <SlabItemModel>{
            "order": 67,
            "internalName": "Bug5",
            "displayName": new GameText("Mosquisnow")
        }),
        new SlabItemBase(68, <SlabItemModel>{
            "order": 68,
            "internalName": "Bug6",
            "displayName": new GameText("Flycicle")
        }),
        new SlabItemBase(69, <SlabItemModel>{
            "order": 69,
            "internalName": "Bug7",
            "displayName": new GameText("Worker_Bee")
        }),
        new SlabItemBase(70, <SlabItemModel>{
            "order": 70,
            "internalName": "Bug8",
            "displayName": new GameText("Fairy")
        }),
        new SlabItemBase(71, <SlabItemModel>{
            "order": 71,
            "internalName": "Bug9",
            "displayName": new GameText("Scarab")
        }),
        new SlabItemBase(72, <SlabItemModel>{
            "order": 72,
            "internalName": "Bug11",
            "displayName": new GameText("Dream_Particulate")
        }),
        new SlabItemBase(73, <SlabItemModel>{
            "order": 73,
            "internalName": "Bug10",
            "displayName": new GameText("Dust_Mote")
        }),
        new SlabItemBase(74, <SlabItemModel>{
            "order": 74,
            "internalName": "Bug12",
            "displayName": new GameText("Ladybug")
        }),
        new SlabItemBase(75, <SlabItemModel>{
            "order": 75,
            "internalName": "Bug13",
            "displayName": new GameText("Firefly")
        }),
        new SlabItemBase(76, <SlabItemModel>{
            "order": 76,
            "internalName": "Bug14",
            "displayName": new GameText("Fractal_Fly")
        }),
        new SlabItemBase(77, <SlabItemModel>{
            "order": 77,
            "internalName": "Bug15",
            "displayName": new GameText("Litterbug")
        }),
        new SlabItemBase(78, <SlabItemModel>{
            "order": 78,
            "internalName": "Critter1",
            "displayName": new GameText("Froge")
        }),
        new SlabItemBase(79, <SlabItemModel>{
            "order": 79,
            "internalName": "Critter1A",
            "displayName": new GameText("Poison_Froge")
        }),
        new SlabItemBase(80, <SlabItemModel>{
            "order": 80,
            "internalName": "Critter2",
            "displayName": new GameText("Crabbo")
        }),
        new SlabItemBase(81, <SlabItemModel>{
            "order": 81,
            "internalName": "Critter2A",
            "displayName": new GameText("Mutant_Crabbo")
        }),
        new SlabItemBase(82, <SlabItemModel>{
            "order": 82,
            "internalName": "Critter3",
            "displayName": new GameText("Scorpie")
        }),
        new SlabItemBase(83, <SlabItemModel>{
            "order": 83,
            "internalName": "Critter3A",
            "displayName": new GameText("Crescent_Scorpie")
        }),
        new SlabItemBase(84, <SlabItemModel>{
            "order": 84,
            "internalName": "Critter4",
            "displayName": new GameText("Mousey")
        }),
        new SlabItemBase(85, <SlabItemModel>{
            "order": 85,
            "internalName": "Critter4A",
            "displayName": new GameText("Nakeo_Moleo")
        }),
        new SlabItemBase(86, <SlabItemModel>{
            "order": 86,
            "internalName": "Critter5",
            "displayName": new GameText("Owlio")
        }),
        new SlabItemBase(87, <SlabItemModel>{
            "order": 87,
            "internalName": "Critter5A",
            "displayName": new GameText("Minervowl")
        }),
        new SlabItemBase(88, <SlabItemModel>{
            "order": 88,
            "internalName": "Critter6",
            "displayName": new GameText("Pingy")
        }),
        new SlabItemBase(89, <SlabItemModel>{
            "order": 89,
            "internalName": "Critter6A",
            "displayName": new GameText("Eternal_Lord_of|The_Undying_Ember")
        }),
        new SlabItemBase(90, <SlabItemModel>{
            "order": 90,
            "internalName": "Critter7",
            "displayName": new GameText("Bunny")
        }),
        new SlabItemBase(91, <SlabItemModel>{
            "order": 91,
            "internalName": "Critter7A",
            "displayName": new GameText("Purbunni")
        }),
        new SlabItemBase(92, <SlabItemModel>{
            "order": 92,
            "internalName": "Critter8",
            "displayName": new GameText("Dung_Beat")
        }),
        new SlabItemBase(93, <SlabItemModel>{
            "order": 93,
            "internalName": "Critter8A",
            "displayName": new GameText("Jade_Scarab")
        }),
        new SlabItemBase(94, <SlabItemModel>{
            "order": 94,
            "internalName": "Critter9",
            "displayName": new GameText("Honker")
        }),
        new SlabItemBase(95, <SlabItemModel>{
            "order": 95,
            "internalName": "Critter9A",
            "displayName": new GameText("Diamond_Duck")
        }),
        new SlabItemBase(96, <SlabItemModel>{
            "order": 96,
            "internalName": "Critter10",
            "displayName": new GameText("Blobfish")
        }),
        new SlabItemBase(97, <SlabItemModel>{
            "order": 97,
            "internalName": "Critter10A",
            "displayName": new GameText("Voodofish")
        }),
        new SlabItemBase(98, <SlabItemModel>{
            "order": 98,
            "internalName": "Critter11",
            "displayName": new GameText("Tuttle")
        }),
        new SlabItemBase(99, <SlabItemModel>{
            "order": 99,
            "internalName": "Critter11A",
            "displayName": new GameText("Tottoise")
        }),
        new SlabItemBase(100, <SlabItemModel>{
            "order": 100,
            "internalName": "Soul1",
            "displayName": new GameText("Forest_Soul")
        }),
        new SlabItemBase(101, <SlabItemModel>{
            "order": 101,
            "internalName": "Soul2",
            "displayName": new GameText("Dune_Soul")
        }),
        new SlabItemBase(102, <SlabItemModel>{
            "order": 102,
            "internalName": "Soul3",
            "displayName": new GameText("Rooted_Soul")
        }),
        new SlabItemBase(103, <SlabItemModel>{
            "order": 103,
            "internalName": "Soul4",
            "displayName": new GameText("Frigid_Soul")
        }),
        new SlabItemBase(104, <SlabItemModel>{
            "order": 104,
            "internalName": "Soul5",
            "displayName": new GameText("Squishy_Soul")
        }),
        new SlabItemBase(105, <SlabItemModel>{
            "order": 105,
            "internalName": "Soul6",
            "displayName": new GameText("Oozie_Soul")
        }),
        new SlabItemBase(106, <SlabItemModel>{
            "order": 106,
            "internalName": "Soul7",
            "displayName": new GameText("Breezy_Soul")
        }),
        new SlabItemBase(107, <SlabItemModel>{
            "order": 107,
            "internalName": "Soul8",
            "displayName": new GameText("Deepsea_Soul")
        }),
        new SlabItemBase(108, <SlabItemModel>{
            "order": 108,
            "internalName": "Spelunking0",
            "displayName": new GameText("Chapter_One|'The_Fear_Within'")
        }),
        new SlabItemBase(109, <SlabItemModel>{
            "order": 109,
            "internalName": "Spelunking1",
            "displayName": new GameText("Chapter_Two|'Decay_Surrounds'")
        }),
        new SlabItemBase(110, <SlabItemModel>{
            "order": 110,
            "internalName": "Spelunking2",
            "displayName": new GameText("Chapter_Three|'This_is_Gospel'")
        }),
        new SlabItemBase(111, <SlabItemModel>{
            "order": 111,
            "internalName": "Spelunking3",
            "displayName": new GameText("Chapter_Four|'No_Escape'")
        }),
        new SlabItemBase(112, <SlabItemModel>{
            "order": 112,
            "internalName": "Spelunking4",
            "displayName": new GameText("Chapter_Five|'Sunken_Plunder'")
        }),
        new SlabItemBase(113, <SlabItemModel>{
            "order": 113,
            "internalName": "Spelunking5",
            "displayName": new GameText("Chapter_Six|'Kelp_Primeval'")
        }),
        new SlabItemBase(114, <SlabItemModel>{
            "order": 114,
            "internalName": "Refinery1",
            "displayName": new GameText("Redox_Salts")
        }),
        new SlabItemBase(115, <SlabItemModel>{
            "order": 115,
            "internalName": "Refinery2",
            "displayName": new GameText("Explosive_Salts")
        }),
        new SlabItemBase(116, <SlabItemModel>{
            "order": 116,
            "internalName": "Refinery3",
            "displayName": new GameText("Spontaneity_Salts")
        }),
        new SlabItemBase(117, <SlabItemModel>{
            "order": 117,
            "internalName": "Refinery4",
            "displayName": new GameText("Dioxide_Synthesis")
        }),
        new SlabItemBase(118, <SlabItemModel>{
            "order": 118,
            "internalName": "Refinery5",
            "displayName": new GameText("Purple_Salt")
        }),
        new SlabItemBase(119, <SlabItemModel>{
            "order": 119,
            "internalName": "Refinery6",
            "displayName": new GameText("Nullo_Salt")
        }),
        new SlabItemBase(120, <SlabItemModel>{
            "order": 120,
            "internalName": "Refinery7",
            "displayName": new GameText("Crosslink_Salt")
        }),
        new SlabItemBase(121, <SlabItemModel>{
            "order": 121,
            "internalName": "Refinery8",
            "displayName": new GameText("Propagated_Salt")
        }),
        new SlabItemBase(122, <SlabItemModel>{
            "order": 122,
            "internalName": "Refinery9",
            "displayName": new GameText("Anionic_Salt")
        }),
        new SlabItemBase(123, <SlabItemModel>{
            "order": 123,
            "internalName": "CraftMat1",
            "displayName": new GameText("Thread")
        }),
        new SlabItemBase(124, <SlabItemModel>{
            "order": 124,
            "internalName": "CraftMat2",
            "displayName": new GameText("Crimson_String")
        }),
        new SlabItemBase(125, <SlabItemModel>{
            "order": 125,
            "internalName": "CraftMat3",
            "displayName": new GameText("Cue_Tape")
        }),
        new SlabItemBase(126, <SlabItemModel>{
            "order": 126,
            "internalName": "CraftMat5",
            "displayName": new GameText("Trusty_Nails")
        }),
        new SlabItemBase(127, <SlabItemModel>{
            "order": 127,
            "internalName": "CraftMat6",
            "displayName": new GameText("Boring_Brick")
        }),
        new SlabItemBase(128, <SlabItemModel>{
            "order": 128,
            "internalName": "CraftMat7",
            "displayName": new GameText("Chain_Link")
        }),
        new SlabItemBase(129, <SlabItemModel>{
            "order": 129,
            "internalName": "CraftMat9",
            "displayName": new GameText("Leather_Hide")
        }),
        new SlabItemBase(130, <SlabItemModel>{
            "order": 130,
            "internalName": "CraftMat8",
            "displayName": new GameText("Pinion_Spur")
        }),
        new SlabItemBase(131, <SlabItemModel>{
            "order": 131,
            "internalName": "CraftMat10",
            "displayName": new GameText("Lugi_Bracket")
        }),
        new SlabItemBase(132, <SlabItemModel>{
            "order": 132,
            "internalName": "CraftMat11",
            "displayName": new GameText("Purple_Screw")
        }),
        new SlabItemBase(133, <SlabItemModel>{
            "order": 133,
            "internalName": "CraftMat12",
            "displayName": new GameText("Thingymabob")
        }),
        new SlabItemBase(134, <SlabItemModel>{
            "order": 134,
            "internalName": "CraftMat13",
            "displayName": new GameText("Tangled_Cords")
        }),
        new SlabItemBase(135, <SlabItemModel>{
            "order": 135,
            "internalName": "CraftMat14",
            "displayName": new GameText("PVC_Pipe")
        }),
        new SlabItemBase(136, <SlabItemModel>{
            "order": 136,
            "internalName": "OilBarrel1",
            "displayName": new GameText("Crude_Oil")
        }),
        new SlabItemBase(137, <SlabItemModel>{
            "order": 137,
            "internalName": "OilBarrel2",
            "displayName": new GameText("Toxic_Sludge")
        }),
        new SlabItemBase(138, <SlabItemModel>{
            "order": 138,
            "internalName": "OilBarrel3",
            "displayName": new GameText("Radioactive_Waste")
        }),
        new SlabItemBase(139, <SlabItemModel>{
            "order": 139,
            "internalName": "OilBarrel4",
            "displayName": new GameText("Glumlee's_Special|Tutorial_Oil")
        }),
        new SlabItemBase(140, <SlabItemModel>{
            "order": 140,
            "internalName": "OilBarrel5",
            "displayName": new GameText("Eco_Friendly_Oil")
        }),
        new SlabItemBase(141, <SlabItemModel>{
            "order": 141,
            "internalName": "OilBarrel6",
            "displayName": new GameText("Magma_Barrel")
        }),
        new SlabItemBase(142, <SlabItemModel>{
            "order": 142,
            "internalName": "OilBarrel7",
            "displayName": new GameText("Plasma_Barrel")
        }),
        new SlabItemBase(143, <SlabItemModel>{
            "order": 143,
            "internalName": "PureWater",
            "displayName": new GameText("Distilled_Water")
        }),
        new SlabItemBase(144, <SlabItemModel>{
            "order": 144,
            "internalName": "PureWater2",
            "displayName": new GameText("Dense_Water")
        }),
        new SlabItemBase(145, <SlabItemModel>{
            "order": 145,
            "internalName": "Grasslands1",
            "displayName": new GameText("Spore_Cap")
        }),
        new SlabItemBase(146, <SlabItemModel>{
            "order": 146,
            "internalName": "Grasslands2",
            "displayName": new GameText("Frog_Leg")
        }),
        new SlabItemBase(147, <SlabItemModel>{
            "order": 147,
            "internalName": "Grasslands3",
            "displayName": new GameText("Bean_Slices")
        }),
        new SlabItemBase(148, <SlabItemModel>{
            "order": 148,
            "internalName": "Grasslands4",
            "displayName": new GameText("Red_Spore_Cap")
        }),
        new SlabItemBase(149, <SlabItemModel>{
            "order": 149,
            "internalName": "Jungle1",
            "displayName": new GameText("Slime_Sludge")
        }),
        new SlabItemBase(150, <SlabItemModel>{
            "order": 150,
            "internalName": "Jungle2",
            "displayName": new GameText("Snake_Skin")
        }),
        new SlabItemBase(151, <SlabItemModel>{
            "order": 151,
            "internalName": "Jungle3",
            "displayName": new GameText("Carrot_Cube")
        }),
        new SlabItemBase(152, <SlabItemModel>{
            "order": 152,
            "internalName": "Forest1",
            "displayName": new GameText("Glublin_Ear")
        }),
        new SlabItemBase(153, <SlabItemModel>{
            "order": 153,
            "internalName": "Forest2",
            "displayName": new GameText("Plank")
        }),
        new SlabItemBase(154, <SlabItemModel>{
            "order": 154,
            "internalName": "Forest3",
            "displayName": new GameText("Bullfrog_Horn")
        }),
        new SlabItemBase(155, <SlabItemModel>{
            "order": 155,
            "internalName": "Sewers1",
            "displayName": new GameText("Corn_Kernels")
        }),
        new SlabItemBase(156, <SlabItemModel>{
            "order": 156,
            "internalName": "Sewers1b",
            "displayName": new GameText("Golden_Plop")
        }),
        new SlabItemBase(157, <SlabItemModel>{
            "order": 157,
            "internalName": "Sewers2",
            "displayName": new GameText("Rats_Tail")
        }),
        new SlabItemBase(158, <SlabItemModel>{
            "order": 158,
            "internalName": "Sewers3",
            "displayName": new GameText("Bonemeal")
        }),
        new SlabItemBase(159, <SlabItemModel>{
            "order": 159,
            "internalName": "TreeInterior1",
            "displayName": new GameText("Stick")
        }),
        new SlabItemBase(160, <SlabItemModel>{
            "order": 160,
            "internalName": "TreeInterior1b",
            "displayName": new GameText("Woodular_Circle")
        }),
        new SlabItemBase(161, <SlabItemModel>{
            "order": 161,
            "internalName": "TreeInterior2",
            "displayName": new GameText("Acorn")
        }),
        new SlabItemBase(162, <SlabItemModel>{
            "order": 162,
            "internalName": "DesertA1",
            "displayName": new GameText("Pocket_Sand")
        }),
        new SlabItemBase(163, <SlabItemModel>{
            "order": 163,
            "internalName": "DesertA1b",
            "displayName": new GameText("Glass_Shard")
        }),
        new SlabItemBase(164, <SlabItemModel>{
            "order": 164,
            "internalName": "DesertA2",
            "displayName": new GameText("Megalodon_Tooth")
        }),
        new SlabItemBase(165, <SlabItemModel>{
            "order": 165,
            "internalName": "DesertA3",
            "displayName": new GameText("Crabby_Cakey")
        }),
        new SlabItemBase(166, <SlabItemModel>{
            "order": 166,
            "internalName": "DesertA3b",
            "displayName": new GameText("Nuget_Cake")
        }),
        new SlabItemBase(167, <SlabItemModel>{
            "order": 167,
            "internalName": "DesertB1",
            "displayName": new GameText("Coconotnotto")
        }),
        new SlabItemBase(168, <SlabItemModel>{
            "order": 168,
            "internalName": "DesertB2",
            "displayName": new GameText("Furled_Flag")
        }),
        new SlabItemBase(169, <SlabItemModel>{
            "order": 169,
            "internalName": "DesertB3",
            "displayName": new GameText("Pincer_Arm")
        }),
        new SlabItemBase(170, <SlabItemModel>{
            "order": 170,
            "internalName": "DesertB4",
            "displayName": new GameText("Potato_Remains")
        }),
        new SlabItemBase(171, <SlabItemModel>{
            "order": 171,
            "internalName": "DesertC1",
            "displayName": new GameText("High_Steaks")
        }),
        new SlabItemBase(172, <SlabItemModel>{
            "order": 172,
            "internalName": "DesertC2",
            "displayName": new GameText("Wakka_Cherry")
        }),
        new SlabItemBase(173, <SlabItemModel>{
            "order": 173,
            "internalName": "DesertC2b",
            "displayName": new GameText("Ghost")
        }),
        new SlabItemBase(174, <SlabItemModel>{
            "order": 174,
            "internalName": "DesertC3",
            "displayName": new GameText("Singlecle")
        }),
        new SlabItemBase(175, <SlabItemModel>{
            "order": 175,
            "internalName": "DesertC4",
            "displayName": new GameText("Shrapshell")
        }),
        new SlabItemBase(176, <SlabItemModel>{
            "order": 176,
            "internalName": "SnowA1",
            "displayName": new GameText("Floof_Ploof")
        }),
        new SlabItemBase(177, <SlabItemModel>{
            "order": 177,
            "internalName": "SnowA2",
            "displayName": new GameText("Melty_Cube")
        }),
        new SlabItemBase(178, <SlabItemModel>{
            "order": 178,
            "internalName": "SnowA2a",
            "displayName": new GameText("Yellow_Snowflake")
        }),
        new SlabItemBase(179, <SlabItemModel>{
            "order": 179,
            "internalName": "SnowA3",
            "displayName": new GameText("Moustache_Comb")
        }),
        new SlabItemBase(180, <SlabItemModel>{
            "order": 180,
            "internalName": "SnowA4",
            "displayName": new GameText("Ram_Wool")
        }),
        new SlabItemBase(181, <SlabItemModel>{
            "order": 181,
            "internalName": "SnowB1",
            "displayName": new GameText("Sticky_Stick")
        }),
        new SlabItemBase(182, <SlabItemModel>{
            "order": 182,
            "internalName": "SnowB2",
            "displayName": new GameText("Mamooth_Tusk")
        }),
        new SlabItemBase(183, <SlabItemModel>{
            "order": 183,
            "internalName": "SnowB2a",
            "displayName": new GameText("Ice_Age_3")
        }),
        new SlabItemBase(184, <SlabItemModel>{
            "order": 184,
            "internalName": "SnowB5",
            "displayName": new GameText("Snow_Ball")
        }),
        new SlabItemBase(185, <SlabItemModel>{
            "order": 185,
            "internalName": "SnowB3",
            "displayName": new GameText("Pen")
        }),
        new SlabItemBase(186, <SlabItemModel>{
            "order": 186,
            "internalName": "SnowB4",
            "displayName": new GameText("Cracked_Glass")
        }),
        new SlabItemBase(187, <SlabItemModel>{
            "order": 187,
            "internalName": "SnowC1",
            "displayName": new GameText("Sippy_Straw")
        }),
        new SlabItemBase(188, <SlabItemModel>{
            "order": 188,
            "internalName": "SnowC2",
            "displayName": new GameText("Cryosnake_Skin")
        }),
        new SlabItemBase(189, <SlabItemModel>{
            "order": 189,
            "internalName": "SnowC3",
            "displayName": new GameText("Audio_Cord")
        }),
        new SlabItemBase(190, <SlabItemModel>{
            "order": 190,
            "internalName": "SnowC4",
            "displayName": new GameText("Contact_Lense")
        }),
        new SlabItemBase(191, <SlabItemModel>{
            "order": 191,
            "internalName": "SnowC4a",
            "displayName": new GameText("Black_Lense")
        }),
        new SlabItemBase(192, <SlabItemModel>{
            "order": 192,
            "internalName": "SnowC5",
            "displayName": new GameText("Blood_Bone")
        }),
        new SlabItemBase(193, <SlabItemModel>{
            "order": 193,
            "internalName": "GalaxyA1",
            "displayName": new GameText("Purple_Mush_Cap")
        }),
        new SlabItemBase(194, <SlabItemModel>{
            "order": 194,
            "internalName": "GalaxyA2",
            "displayName": new GameText("TV_Remote")
        }),
        new SlabItemBase(195, <SlabItemModel>{
            "order": 195,
            "internalName": "GalaxyA2b",
            "displayName": new GameText("Lost_Batteries")
        }),
        new SlabItemBase(196, <SlabItemModel>{
            "order": 196,
            "internalName": "GalaxyA3",
            "displayName": new GameText("Half_Eaten_Donut")
        }),
        new SlabItemBase(197, <SlabItemModel>{
            "order": 197,
            "internalName": "GalaxyA4",
            "displayName": new GameText("Genie_Lamp")
        }),
        new SlabItemBase(198, <SlabItemModel>{
            "order": 198,
            "internalName": "GalaxyB1",
            "displayName": new GameText("Bottle_Cap")
        }),
        new SlabItemBase(199, <SlabItemModel>{
            "order": 199,
            "internalName": "GalaxyB2",
            "displayName": new GameText("Wurm_Tail")
        }),
        new SlabItemBase(200, <SlabItemModel>{
            "order": 200,
            "internalName": "GalaxyB3",
            "displayName": new GameText("Tongue_Bone")
        }),
        new SlabItemBase(201, <SlabItemModel>{
            "order": 201,
            "internalName": "GalaxyB4",
            "displayName": new GameText("Crumpled_Wrapper")
        }),
        new SlabItemBase(202, <SlabItemModel>{
            "order": 202,
            "internalName": "GalaxyB5",
            "displayName": new GameText("Smol_Worm")
        }),
        new SlabItemBase(203, <SlabItemModel>{
            "order": 203,
            "internalName": "GalaxyC1",
            "displayName": new GameText("Empty_Oyster|Shell")
        }),
        new SlabItemBase(204, <SlabItemModel>{
            "order": 204,
            "internalName": "GalaxyC1b",
            "displayName": new GameText("Pearler_Shell")
        }),
        new SlabItemBase(205, <SlabItemModel>{
            "order": 205,
            "internalName": "GalaxyC2",
            "displayName": new GameText("Wriggly_Ball")
        }),
        new SlabItemBase(206, <SlabItemModel>{
            "order": 206,
            "internalName": "GalaxyC3",
            "displayName": new GameText("Gel_Chunk")
        }),
        new SlabItemBase(207, <SlabItemModel>{
            "order": 207,
            "internalName": "GalaxyC4",
            "displayName": new GameText("Condensed_Zap")
        }),
        new SlabItemBase(208, <SlabItemModel>{
            "order": 208,
            "internalName": "LavaA1",
            "displayName": new GameText("Suggma_Ashes")
        }),
        new SlabItemBase(209, <SlabItemModel>{
            "order": 209,
            "internalName": "LavaA1b",
            "displayName": new GameText("Royal_Suggma_Urn")
        }),
        new SlabItemBase(210, <SlabItemModel>{
            "order": 210,
            "internalName": "LavaA2",
            "displayName": new GameText("Plated_Crumbs")
        }),
        new SlabItemBase(211, <SlabItemModel>{
            "order": 211,
            "internalName": "LavaA3",
            "displayName": new GameText("Sundried_Glass")
        }),
        new SlabItemBase(212, <SlabItemModel>{
            "order": 212,
            "internalName": "LavaA4",
            "displayName": new GameText("Cheesy_Crumbs")
        }),
        new SlabItemBase(213, <SlabItemModel>{
            "order": 213,
            "internalName": "LavaA5",
            "displayName": new GameText("Stilt_Pole")
        }),
        new SlabItemBase(214, <SlabItemModel>{
            "order": 214,
            "internalName": "LavaA5b",
            "displayName": new GameText("Hampter")
        }),
        new SlabItemBase(215, <SlabItemModel>{
            "order": 215,
            "internalName": "LavaB1",
            "displayName": new GameText("Meteorite")
        }),
        new SlabItemBase(216, <SlabItemModel>{
            "order": 216,
            "internalName": "LavaB2",
            "displayName": new GameText("Shattered_Skull")
        }),
        new SlabItemBase(217, <SlabItemModel>{
            "order": 217,
            "internalName": "LavaB3",
            "displayName": new GameText("Orange_Slice")
        }),
        new SlabItemBase(218, <SlabItemModel>{
            "order": 218,
            "internalName": "LavaB3b",
            "displayName": new GameText("OJ_Juice")
        }),
        new SlabItemBase(219, <SlabItemModel>{
            "order": 219,
            "internalName": "LavaB4",
            "displayName": new GameText("Molten_Lamp")
        }),
        new SlabItemBase(220, <SlabItemModel>{
            "order": 220,
            "internalName": "LavaB5",
            "displayName": new GameText("Spitfire")
        }),
        new SlabItemBase(221, <SlabItemModel>{
            "order": 221,
            "internalName": "LavaB6",
            "displayName": new GameText("Hard_Hat")
        }),
        new SlabItemBase(222, <SlabItemModel>{
            "order": 222,
            "internalName": "LavaC1",
            "displayName": new GameText("Wormie_Slices")
        }),
        new SlabItemBase(223, <SlabItemModel>{
            "order": 223,
            "internalName": "LavaC2",
            "displayName": new GameText("Mongo_Worm_Slices")
        }),
        new SlabItemBase(224, <SlabItemModel>{
            "order": 224,
            "internalName": "SpiA1",
            "displayName": new GameText("Leafy_Droplet")
        }),
        new SlabItemBase(225, <SlabItemModel>{
            "order": 225,
            "internalName": "SpiA2",
            "displayName": new GameText("Rice_Cake")
        }),
        new SlabItemBase(226, <SlabItemModel>{
            "order": 226,
            "internalName": "SpiA2b",
            "displayName": new GameText("Stacked_Rice_Cake")
        }),
        new SlabItemBase(227, <SlabItemModel>{
            "order": 227,
            "internalName": "SpiA3",
            "displayName": new GameText("Bamboo")
        }),
        new SlabItemBase(228, <SlabItemModel>{
            "order": 228,
            "internalName": "SpiA4",
            "displayName": new GameText("Leafy_Horn")
        }),
        new SlabItemBase(229, <SlabItemModel>{
            "order": 229,
            "internalName": "SpiA5",
            "displayName": new GameText("Wooden_Aortic|Mass")
        }),
        new SlabItemBase(230, <SlabItemModel>{
            "order": 230,
            "internalName": "SpiB1",
            "displayName": new GameText("Leafy_Branch")
        }),
        new SlabItemBase(231, <SlabItemModel>{
            "order": 231,
            "internalName": "SpiB2",
            "displayName": new GameText("Light_Lantern")
        }),
        new SlabItemBase(232, <SlabItemModel>{
            "order": 232,
            "internalName": "SpiB2b",
            "displayName": new GameText("Dark_Lantern")
        }),
        new SlabItemBase(233, <SlabItemModel>{
            "order": 233,
            "internalName": "SpiB3",
            "displayName": new GameText("Troll_Flower")
        }),
        new SlabItemBase(234, <SlabItemModel>{
            "order": 234,
            "internalName": "SpiB4",
            "displayName": new GameText("Chopped_Leek")
        }),
        new SlabItemBase(235, <SlabItemModel>{
            "order": 235,
            "internalName": "SpiC1",
            "displayName": new GameText("Shattered_Ceramic")
        }),
        new SlabItemBase(236, <SlabItemModel>{
            "order": 236,
            "internalName": "SpiC2",
            "displayName": new GameText("Eviscerated_Chunk")
        }),
        new SlabItemBase(237, <SlabItemModel>{
            "order": 237,
            "internalName": "SpiD1",
            "displayName": new GameText("Royal_Yolk")
        }),
        new SlabItemBase(238, <SlabItemModel>{
            "order": 238,
            "internalName": "SpiD2",
            "displayName": new GameText("Royal_Fabric")
        }),
        new SlabItemBase(239, <SlabItemModel>{
            "order": 239,
            "internalName": "SpiD3",
            "displayName": new GameText("Royal_Headpiece")
        }),
        new SlabItemBase(240, <SlabItemModel>{
            "order": 240,
            "internalName": "w7A1",
            "displayName": new GameText("Equinox_Flesh")
        }),
        new SlabItemBase(241, <SlabItemModel>{
            "order": 241,
            "internalName": "w7A2",
            "displayName": new GameText("Doodlefins")
        }),
        new SlabItemBase(242, <SlabItemModel>{
            "order": 242,
            "internalName": "w7A3",
            "displayName": new GameText("Earl_Tail")
        }),
        new SlabItemBase(243, <SlabItemModel>{
            "order": 243,
            "internalName": "w7A4",
            "displayName": new GameText("Cracked_Shell")
        }),
        new SlabItemBase(244, <SlabItemModel>{
            "order": 244,
            "internalName": "w7A5",
            "displayName": new GameText("Scaled_Fragment")
        }),
        new SlabItemBase(245, <SlabItemModel>{
            "order": 245,
            "internalName": "w7A6",
            "displayName": new GameText("Clammy_Chunk")
        }),
        new SlabItemBase(246, <SlabItemModel>{
            "order": 246,
            "internalName": "w7A7",
            "displayName": new GameText("Plastic_Litter")
        }),
        new SlabItemBase(247, <SlabItemModel>{
            "order": 247,
            "internalName": "w7A8",
            "displayName": new GameText("Pufferflesh")
        }),
        new SlabItemBase(248, <SlabItemModel>{
            "order": 248,
            "internalName": "w7A9",
            "displayName": new GameText("Demonflesh")
        }),
        new SlabItemBase(249, <SlabItemModel>{
            "order": 249,
            "internalName": "w7A10",
            "displayName": new GameText("Fishfork")
        }),
        new SlabItemBase(250, <SlabItemModel>{
            "order": 250,
            "internalName": "w7A11",
            "displayName": new GameText("Crabclaw")
        }),
        new SlabItemBase(251, <SlabItemModel>{
            "order": 251,
            "internalName": "w7A12",
            "displayName": new GameText("Guardian_Mace")
        }),
        new SlabItemBase(252, <SlabItemModel>{
            "order": 252,
            "internalName": "w7B1",
            "displayName": new GameText("Eye_of_Koi")
        }),
        new SlabItemBase(253, <SlabItemModel>{
            "order": 253,
            "internalName": "w7B1b",
            "displayName": new GameText("Immaculate_Eye")
        }),
        new SlabItemBase(254, <SlabItemModel>{
            "order": 254,
            "internalName": "w7B2",
            "displayName": new GameText("Bubble_N_Chains")
        }),
        new SlabItemBase(255, <SlabItemModel>{
            "order": 255,
            "internalName": "w7B3",
            "displayName": new GameText("Pirate_Emblem_I")
        }),
        new SlabItemBase(256, <SlabItemModel>{
            "order": 256,
            "internalName": "w7B4",
            "displayName": new GameText("Caviar")
        }),
        new SlabItemBase(257, <SlabItemModel>{
            "order": 257,
            "internalName": "w7B5",
            "displayName": new GameText("Jelly_Cube")
        }),
        new SlabItemBase(258, <SlabItemModel>{
            "order": 258,
            "internalName": "w7B6",
            "displayName": new GameText("Tuft_of_Kelp")
        }),
        new SlabItemBase(259, <SlabItemModel>{
            "order": 259,
            "internalName": "w7B7",
            "displayName": new GameText("Mantacakes")
        }),
        new SlabItemBase(260, <SlabItemModel>{
            "order": 260,
            "internalName": "w7B8",
            "displayName": new GameText("Glowfish_Tail")
        }),
        new SlabItemBase(261, <SlabItemModel>{
            "order": 261,
            "internalName": "w7B9",
            "displayName": new GameText("Ancient_Scales")
        }),
        new SlabItemBase(262, <SlabItemModel>{
            "order": 262,
            "internalName": "w7B10",
            "displayName": new GameText("Magmaspike")
        }),
        new SlabItemBase(263, <SlabItemModel>{
            "order": 263,
            "internalName": "w7B11",
            "displayName": new GameText("Pirate_Mark_II")
        }),
        new SlabItemBase(264, <SlabItemModel>{
            "order": 264,
            "internalName": "w7B11b",
            "displayName": new GameText("Pirate_Anchor")
        }),
        new SlabItemBase(265, <SlabItemModel>{
            "order": 265,
            "internalName": "w7B12",
            "displayName": new GameText("Pirate_Mark_III")
        }),
        new SlabItemBase(266, <SlabItemModel>{
            "order": 266,
            "internalName": "w7B12b",
            "displayName": new GameText("Pirate_Ship|Figurine")
        }),
        new SlabItemBase(267, <SlabItemModel>{
            "order": 267,
            "internalName": "BabaYagaETC",
            "displayName": new GameText("Baba_Yaga_Baby|Eggs")
        }),
        new SlabItemBase(268, <SlabItemModel>{
            "order": 268,
            "internalName": "Hgg",
            "displayName": new GameText("Minuteglass")
        }),
        new SlabItemBase(269, <SlabItemModel>{
            "order": 269,
            "internalName": "Quest17",
            "displayName": new GameText("Amarok_Slab")
        }),
        new SlabItemBase(270, <SlabItemModel>{
            "order": 270,
            "internalName": "Quest29",
            "displayName": new GameText("Chaotic_Amarok|Slab")
        }),
        new SlabItemBase(271, <SlabItemModel>{
            "order": 271,
            "internalName": "EfauntDrop1",
            "displayName": new GameText("Ripped_Tunic")
        }),
        new SlabItemBase(272, <SlabItemModel>{
            "order": 272,
            "internalName": "EfauntDrop2",
            "displayName": new GameText("Ribbed_Tunic")
        }),
        new SlabItemBase(273, <SlabItemModel>{
            "order": 273,
            "internalName": "Chiz0",
            "displayName": new GameText("Chizoar_Spike")
        }),
        new SlabItemBase(274, <SlabItemModel>{
            "order": 274,
            "internalName": "Chiz1",
            "displayName": new GameText("Chizoar_Stalagmite")
        }),
        new SlabItemBase(275, <SlabItemModel>{
            "order": 275,
            "internalName": "TrollPart",
            "displayName": new GameText("Troll_Scales")
        }),
        new SlabItemBase(276, <SlabItemModel>{
            "order": 276,
            "internalName": "KrukPart",
            "displayName": new GameText("Kruk_Tooth")
        }),
        new SlabItemBase(277, <SlabItemModel>{
            "order": 277,
            "internalName": "KrukPart2",
            "displayName": new GameText("Kruk_Cavity_Tooth")
        }),
        new SlabItemBase(278, <SlabItemModel>{
            "order": 278,
            "internalName": "EmpPart",
            "displayName": new GameText("Emperor_Ribbon")
        }),
        new SlabItemBase(279, <SlabItemModel>{
            "order": 279,
            "internalName": "EquipmentHats11",
            "displayName": new GameText("Grey_Beret")
        }),
        new SlabItemBase(280, <SlabItemModel>{
            "order": 280,
            "internalName": "EquipmentHats12",
            "displayName": new GameText("Traffic_Cone")
        }),
        new SlabItemBase(281, <SlabItemModel>{
            "order": 281,
            "internalName": "EquipmentHats13",
            "displayName": new GameText("Propeller_Cap")
        }),
        new SlabItemBase(282, <SlabItemModel>{
            "order": 282,
            "internalName": "EquipmentHats14",
            "displayName": new GameText("Baseball_Hat")
        }),
        new SlabItemBase(283, <SlabItemModel>{
            "order": 283,
            "internalName": "EquipmentHats1",
            "displayName": new GameText("Farmer_Brim")
        }),
        new SlabItemBase(284, <SlabItemModel>{
            "order": 284,
            "internalName": "EquipmentHats15",
            "displayName": new GameText("Leather_Cap")
        }),
        new SlabItemBase(285, <SlabItemModel>{
            "order": 285,
            "internalName": "EquipmentHats17",
            "displayName": new GameText("Copper_Helmet")
        }),
        new SlabItemBase(286, <SlabItemModel>{
            "order": 286,
            "internalName": "EquipmentHats20",
            "displayName": new GameText("Militia_Helm")
        }),
        new SlabItemBase(287, <SlabItemModel>{
            "order": 287,
            "internalName": "EquipmentHats3",
            "displayName": new GameText("Thief_Hood")
        }),
        new SlabItemBase(288, <SlabItemModel>{
            "order": 288,
            "internalName": "EquipmentHats16",
            "displayName": new GameText("Top_Hat")
        }),
        new SlabItemBase(289, <SlabItemModel>{
            "order": 289,
            "internalName": "EquipmentHats21",
            "displayName": new GameText("Birthday_Hat")
        }),
        new SlabItemBase(290, <SlabItemModel>{
            "order": 290,
            "internalName": "EquipmentHats18",
            "displayName": new GameText("Iron_Helmet")
        }),
        new SlabItemBase(291, <SlabItemModel>{
            "order": 291,
            "internalName": "EquipmentHats22",
            "displayName": new GameText("Amarok_Helmet")
        }),
        new SlabItemBase(292, <SlabItemModel>{
            "order": 292,
            "internalName": "EquipmentHats28",
            "displayName": new GameText("Gold_Helmet")
        }),
        new SlabItemBase(293, <SlabItemModel>{
            "order": 293,
            "internalName": "EquipmentHats19",
            "displayName": new GameText("Platinum_Helmet")
        }),
        new SlabItemBase(294, <SlabItemModel>{
            "order": 294,
            "internalName": "TestObj13",
            "displayName": new GameText("Viking_Cap")
        }),
        new SlabItemBase(295, <SlabItemModel>{
            "order": 295,
            "internalName": "EquipmentHats41",
            "displayName": new GameText("Sleek_Coif")
        }),
        new SlabItemBase(296, <SlabItemModel>{
            "order": 296,
            "internalName": "EquipmentHats26",
            "displayName": new GameText("Witch_Hat")
        }),
        new SlabItemBase(297, <SlabItemModel>{
            "order": 297,
            "internalName": "EquipmentHats52",
            "displayName": new GameText("Efaunt_Helmet")
        }),
        new SlabItemBase(298, <SlabItemModel>{
            "order": 298,
            "internalName": "EquipmentHats53",
            "displayName": new GameText("Dementia_Helmet")
        }),
        new SlabItemBase(299, <SlabItemModel>{
            "order": 299,
            "internalName": "EquipmentHats54",
            "displayName": new GameText("Void_Imperium|Helmet")
        }),
        new SlabItemBase(300, <SlabItemModel>{
            "order": 300,
            "internalName": "EquipmentHats61",
            "displayName": new GameText("Mark_of_Member")
        }),
        new SlabItemBase(301, <SlabItemModel>{
            "order": 301,
            "internalName": "EquipmentHats58",
            "displayName": new GameText("Murmillo_Helm")
        }),
        new SlabItemBase(302, <SlabItemModel>{
            "order": 302,
            "internalName": "EquipmentHats59",
            "displayName": new GameText("Conquistador|Plume")
        }),
        new SlabItemBase(303, <SlabItemModel>{
            "order": 303,
            "internalName": "EquipmentHats60",
            "displayName": new GameText("Adornment_of_the|High_Priest")
        }),
        new SlabItemBase(304, <SlabItemModel>{
            "order": 304,
            "internalName": "EquipmentHats68",
            "displayName": new GameText("Chizoar_Helmet")
        }),
        new SlabItemBase(305, <SlabItemModel>{
            "order": 305,
            "internalName": "EquipmentHats70",
            "displayName": new GameText("Lustre_Veil")
        }),
        new SlabItemBase(306, <SlabItemModel>{
            "order": 306,
            "internalName": "EquipmentHats71",
            "displayName": new GameText("Diabolical|Headcase")
        }),
        new SlabItemBase(307, <SlabItemModel>{
            "order": 307,
            "internalName": "EquipmentHats74",
            "displayName": new GameText("Thin_Veil_of|The_Troll")
        }),
        new SlabItemBase(308, <SlabItemModel>{
            "order": 308,
            "internalName": "EquipmentHats77",
            "displayName": new GameText("Magma_Core|Headdress")
        }),
        new SlabItemBase(309, <SlabItemModel>{
            "order": 309,
            "internalName": "EquipmentHats83",
            "displayName": new GameText("Skulled_Helmet|of_the_Divine")
        }),
        new SlabItemBase(310, <SlabItemModel>{
            "order": 310,
            "internalName": "EquipmentHats105",
            "displayName": new GameText("Marbiglass|Headdress")
        }),
        new SlabItemBase(311, <SlabItemModel>{
            "order": 311,
            "internalName": "EquipmentHats106",
            "displayName": new GameText("Crown_of_the_Gods")
        }),
        new SlabItemBase(312, <SlabItemModel>{
            "order": 312,
            "internalName": "EquipmentHats119",
            "displayName": new GameText("Emperor_Kabuto")
        }),
        new SlabItemBase(313, <SlabItemModel>{
            "order": 313,
            "internalName": "EquipmentHats123",
            "displayName": new GameText("Prehistoric|Battlehair")
        }),
        new SlabItemBase(314, <SlabItemModel>{
            "order": 314,
            "internalName": "EquipmentHats5",
            "displayName": new GameText("White_Headband")
        }),
        new SlabItemBase(315, <SlabItemModel>{
            "order": 315,
            "internalName": "EquipmentHats6",
            "displayName": new GameText("Green_Headband")
        }),
        new SlabItemBase(316, <SlabItemModel>{
            "order": 316,
            "internalName": "EquipmentHats7",
            "displayName": new GameText("Red_Headband")
        }),
        new SlabItemBase(317, <SlabItemModel>{
            "order": 317,
            "internalName": "EquipmentHats8",
            "displayName": new GameText("Purple_Tupacband")
        }),
        new SlabItemBase(318, <SlabItemModel>{
            "order": 318,
            "internalName": "EquipmentHats9",
            "displayName": new GameText("Yellow_Headband")
        }),
        new SlabItemBase(319, <SlabItemModel>{
            "order": 319,
            "internalName": "EquipmentHats10",
            "displayName": new GameText("Pink_Headband")
        }),
        new SlabItemBase(320, <SlabItemModel>{
            "order": 320,
            "internalName": "EquipmentHats4Choppin",
            "displayName": new GameText("Stump_Prop")
        }),
        new SlabItemBase(321, <SlabItemModel>{
            "order": 321,
            "internalName": "EquipmentHats25",
            "displayName": new GameText("Bored_Beanie")
        }),
        new SlabItemBase(322, <SlabItemModel>{
            "order": 322,
            "internalName": "EquipmentHats107",
            "displayName": new GameText("Shiny_Bored|Beanie")
        }),
        new SlabItemBase(323, <SlabItemModel>{
            "order": 323,
            "internalName": "EquipmentHats29",
            "displayName": new GameText("Alien_Headband")
        }),
        new SlabItemBase(324, <SlabItemModel>{
            "order": 324,
            "internalName": "EquipmentHats39",
            "displayName": new GameText("Grandma_Disguise")
        }),
        new SlabItemBase(325, <SlabItemModel>{
            "order": 325,
            "internalName": "EquipmentHats27",
            "displayName": new GameText("Paper_Boat")
        }),
        new SlabItemBase(326, <SlabItemModel>{
            "order": 326,
            "internalName": "EquipmentHats30",
            "displayName": new GameText("Cowbo_Galloneer")
        }),
        new SlabItemBase(327, <SlabItemModel>{
            "order": 327,
            "internalName": "EquipmentHats44",
            "displayName": new GameText("Jar")
        }),
        new SlabItemBase(328, <SlabItemModel>{
            "order": 328,
            "internalName": "EquipmentHats2",
            "displayName": new GameText("Royal_Turban")
        }),
        new SlabItemBase(329, <SlabItemModel>{
            "order": 329,
            "internalName": "EquipmentHats67",
            "displayName": new GameText("Acorn_Topper")
        }),
        new SlabItemBase(330, <SlabItemModel>{
            "order": 330,
            "internalName": "EquipmentHats64",
            "displayName": new GameText("Nuget_Cake_Fedora")
        }),
        new SlabItemBase(331, <SlabItemModel>{
            "order": 331,
            "internalName": "EquipmentHats66",
            "displayName": new GameText("Honker_Hat")
        }),
        new SlabItemBase(332, <SlabItemModel>{
            "order": 332,
            "internalName": "EquipmentHats79",
            "displayName": new GameText("Ice_Guard_Helmet")
        }),
        new SlabItemBase(333, <SlabItemModel>{
            "order": 333,
            "internalName": "EquipmentHats73",
            "displayName": new GameText("Real_Civil|Engineer_Helmet")
        }),
        new SlabItemBase(334, <SlabItemModel>{
            "order": 334,
            "internalName": "EquipmentHats51",
            "displayName": new GameText("Big_Pretty_Bow")
        }),
        new SlabItemBase(335, <SlabItemModel>{
            "order": 335,
            "internalName": "EquipmentHatsBeg1",
            "displayName": new GameText("Ice_Cream_Sundae")
        }),
        new SlabItemBase(336, <SlabItemModel>{
            "order": 336,
            "internalName": "EquipmentHats56",
            "displayName": new GameText("Bunny_Ears")
        }),
        new SlabItemBase(337, <SlabItemModel>{
            "order": 337,
            "internalName": "EquipmentHats63",
            "displayName": new GameText("Summer_Shell")
        }),
        new SlabItemBase(338, <SlabItemModel>{
            "order": 338,
            "internalName": "EquipmentHats85",
            "displayName": new GameText("Bedsheet_with|Holes")
        }),
        new SlabItemBase(339, <SlabItemModel>{
            "order": 339,
            "internalName": "EquipmentHats86",
            "displayName": new GameText("Carrotman_Mask")
        }),
        new SlabItemBase(340, <SlabItemModel>{
            "order": 340,
            "internalName": "EquipmentHats87",
            "displayName": new GameText("Glublin_Mask")
        }),
        new SlabItemBase(341, <SlabItemModel>{
            "order": 341,
            "internalName": "EquipmentHats88",
            "displayName": new GameText("Bloque_Mask")
        }),
        new SlabItemBase(342, <SlabItemModel>{
            "order": 342,
            "internalName": "EquipmentHats42",
            "displayName": new GameText("Santa_Hat")
        }),
        new SlabItemBase(343, <SlabItemModel>{
            "order": 343,
            "internalName": "EquipmentHats69",
            "displayName": new GameText("Giftmas_Snoozy|Cap")
        }),
        new SlabItemBase(344, <SlabItemModel>{
            "order": 344,
            "internalName": "EquipmentHats108",
            "displayName": new GameText("3rd_Anniversary|Ice_Cream_Topper")
        }),
        new SlabItemBase(345, <SlabItemModel>{
            "order": 345,
            "internalName": "EquipmentHats121",
            "displayName": new GameText("Bloo_Creamer")
        }),
        new SlabItemBase(346, <SlabItemModel>{
            "order": 346,
            "internalName": "EquipmentHats55",
            "displayName": new GameText("Steam_Cap")
        }),
        new SlabItemBase(347, <SlabItemModel>{
            "order": 347,
            "internalName": "EquipmentHats75",
            "displayName": new GameText("Apple_Launch_Hat")
        }),
        new SlabItemBase(348, <SlabItemModel>{
            "order": 348,
            "internalName": "EquipmentHats76",
            "displayName": new GameText("Funny_Hat")
        }),
        new SlabItemBase(349, <SlabItemModel>{
            "order": 349,
            "internalName": "EquipmentHats65",
            "displayName": new GameText("The_Red_Boaty")
        }),
        new SlabItemBase(350, <SlabItemModel>{
            "order": 350,
            "internalName": "EquipmentHats80",
            "displayName": new GameText("Corgi_Topper")
        }),
        new SlabItemBase(351, <SlabItemModel>{
            "order": 351,
            "internalName": "EquipmentHats81",
            "displayName": new GameText("Siege_Captain_Cap")
        }),
        new SlabItemBase(352, <SlabItemModel>{
            "order": 352,
            "internalName": "EquipmentHats82",
            "displayName": new GameText("Ele_Sorcerer|Pointed_Hat")
        }),
        new SlabItemBase(353, <SlabItemModel>{
            "order": 353,
            "internalName": "EquipmentHats78",
            "displayName": new GameText("Meteorhead")
        }),
        new SlabItemBase(354, <SlabItemModel>{
            "order": 354,
            "internalName": "EquipmentHats35",
            "displayName": new GameText("Diamond_Horns")
        }),
        new SlabItemBase(355, <SlabItemModel>{
            "order": 355,
            "internalName": "EquipmentHats38",
            "displayName": new GameText("Invisible_Hat")
        }),
        new SlabItemBase(356, <SlabItemModel>{
            "order": 356,
            "internalName": "EquipmentHats47",
            "displayName": new GameText("Pop_Cat")
        }),
        new SlabItemBase(357, <SlabItemModel>{
            "order": 357,
            "internalName": "EquipmentHats48",
            "displayName": new GameText("Dairy_Dunk")
        }),
        new SlabItemBase(358, <SlabItemModel>{
            "order": 358,
            "internalName": "EquipmentHats46",
            "displayName": new GameText("Strawbiggy")
        }),
        new SlabItemBase(359, <SlabItemModel>{
            "order": 359,
            "internalName": "EquipmentHats116",
            "displayName": new GameText("Goldberry")
        }),
        new SlabItemBase(360, <SlabItemModel>{
            "order": 360,
            "internalName": "EquipmentHats33",
            "displayName": new GameText("Paper_Bag")
        }),
        new SlabItemBase(361, <SlabItemModel>{
            "order": 361,
            "internalName": "EquipmentHats49",
            "displayName": new GameText("The_Classic")
        }),
        new SlabItemBase(362, <SlabItemModel>{
            "order": 362,
            "internalName": "EquipmentHats50",
            "displayName": new GameText("Green_Beanie")
        }),
        new SlabItemBase(363, <SlabItemModel>{
            "order": 363,
            "internalName": "EquipmentHats110",
            "displayName": new GameText("Yellow_Beanie")
        }),
        new SlabItemBase(364, <SlabItemModel>{
            "order": 364,
            "internalName": "EquipmentHats113",
            "displayName": new GameText("Pink_Beanie")
        }),
        new SlabItemBase(365, <SlabItemModel>{
            "order": 365,
            "internalName": "EquipmentHats117",
            "displayName": new GameText("Orange_Beanie")
        }),
        new SlabItemBase(366, <SlabItemModel>{
            "order": 366,
            "internalName": "EquipmentHats24",
            "displayName": new GameText("Farmer_Brimest")
        }),
        new SlabItemBase(367, <SlabItemModel>{
            "order": 367,
            "internalName": "EquipmentHats114",
            "displayName": new GameText("True_Crown")
        }),
        new SlabItemBase(368, <SlabItemModel>{
            "order": 368,
            "internalName": "EquipmentHats115",
            "displayName": new GameText("Celebration_Mane")
        }),
        new SlabItemBase(369, <SlabItemModel>{
            "order": 369,
            "internalName": "EquipmentHats120",
            "displayName": new GameText("Umbrella_Brim")
        }),
        new SlabItemBase(370, <SlabItemModel>{
            "order": 370,
            "internalName": "EquipmentHats57",
            "displayName": new GameText("Big_Bunny")
        }),
        new SlabItemBase(371, <SlabItemModel>{
            "order": 371,
            "internalName": "EquipmentHats45",
            "displayName": new GameText("Giftmas_Tree")
        }),
        new SlabItemBase(372, <SlabItemModel>{
            "order": 372,
            "internalName": "EquipmentHats62",
            "displayName": new GameText("Fluffy_Ramsy")
        }),
        new SlabItemBase(373, <SlabItemModel>{
            "order": 373,
            "internalName": "EquipmentHats32",
            "displayName": new GameText("Bandit_Bob_Mask")
        }),
        new SlabItemBase(374, <SlabItemModel>{
            "order": 374,
            "internalName": "EquipmentHats37",
            "displayName": new GameText("Hotdog_Hero")
        }),
        new SlabItemBase(375, <SlabItemModel>{
            "order": 375,
            "internalName": "EquipmentHats89",
            "displayName": new GameText("Borzoi_Topper")
        }),
        new SlabItemBase(376, <SlabItemModel>{
            "order": 376,
            "internalName": "EquipmentHats34",
            "displayName": new GameText("Parasite")
        }),
        new SlabItemBase(377, <SlabItemModel>{
            "order": 377,
            "internalName": "EquipmentHats109",
            "displayName": new GameText("Husky_Hat")
        }),
        new SlabItemBase(378, <SlabItemModel>{
            "order": 378,
            "internalName": "EquipmentHats84",
            "displayName": new GameText("The_Crow_Perch")
        }),
        new SlabItemBase(379, <SlabItemModel>{
            "order": 379,
            "internalName": "EquipmentHats31",
            "displayName": new GameText("Smitty's_Bubble|Blowing_Hat")
        }),
        new SlabItemBase(380, <SlabItemModel>{
            "order": 380,
            "internalName": "EquipmentHats111",
            "displayName": new GameText("Epic_Santa_Hat")
        }),
        new SlabItemBase(381, <SlabItemModel>{
            "order": 381,
            "internalName": "EquipmentHats124",
            "displayName": new GameText("Alpine_Beanie")
        }),
        new SlabItemBase(382, <SlabItemModel>{
            "order": 382,
            "internalName": "EquipmentHats125",
            "displayName": new GameText("Rudolph_Antlers")
        }),
        new SlabItemBase(383, <SlabItemModel>{
            "order": 383,
            "internalName": "EquipmentHats126",
            "displayName": new GameText("Helper_Elf_Hat")
        }),
        new SlabItemBase(384, <SlabItemModel>{
            "order": 384,
            "internalName": "EquipmentHats129",
            "displayName": new GameText("Polkadot_Beanie")
        }),
        new SlabItemBase(385, <SlabItemModel>{
            "order": 385,
            "internalName": "EquipmentHats128",
            "displayName": new GameText("Lovely_Top_Hat")
        }),
        new SlabItemBase(386, <SlabItemModel>{
            "order": 386,
            "internalName": "EquipmentHats130",
            "displayName": new GameText("Leprechaun_Hat")
        }),
        new SlabItemBase(387, <SlabItemModel>{
            "order": 387,
            "internalName": "EquipmentHats131",
            "displayName": new GameText("Lucky_Ducky_Brim")
        }),
        new SlabItemBase(388, <SlabItemModel>{
            "order": 388,
            "internalName": "EquipmentHats133",
            "displayName": new GameText("Native_Headdress")
        }),
        new SlabItemBase(389, <SlabItemModel>{
            "order": 389,
            "internalName": "EquipmentHats134",
            "displayName": new GameText("Starry_Hairpins")
        }),
        new SlabItemBase(390, <SlabItemModel>{
            "order": 390,
            "internalName": "EquipmentHats135",
            "displayName": new GameText("Blonde_Hairpiece")
        }),
        new SlabItemBase(391, <SlabItemModel>{
            "order": 391,
            "internalName": "EquipmentHats139",
            "displayName": new GameText("Sun_Hat")
        }),
        new SlabItemBase(392, <SlabItemModel>{
            "order": 392,
            "internalName": "EquipmentHats141",
            "displayName": new GameText("Fudd_Hat")
        }),
        new SlabItemBase(393, <SlabItemModel>{
            "order": 393,
            "internalName": "EquipmentHats112",
            "displayName": new GameText("Deathbringer|Hood_of_Death")
        }),
        new SlabItemBase(394, <SlabItemModel>{
            "order": 394,
            "internalName": "EquipmentHats118",
            "displayName": new GameText("Windwalker_Hood")
        }),
        new SlabItemBase(395, <SlabItemModel>{
            "order": 395,
            "internalName": "EquipmentHats122",
            "displayName": new GameText("Arcanist_Crown")
        }),
        new SlabItemBase(396, <SlabItemModel>{
            "order": 396,
            "internalName": "EquipmentHats127",
            "displayName": new GameText("Seal_Team|Skipper_Hat")
        }),
        new SlabItemBase(397, <SlabItemModel>{
            "order": 397,
            "internalName": "EquipmentHats132",
            "displayName": new GameText("Time_Traveler|Top_Hat")
        }),
        new SlabItemBase(398, <SlabItemModel>{
            "order": 398,
            "internalName": "EquipmentHats140",
            "displayName": new GameText("Legion_Commander|Bicorne")
        }),
        new SlabItemBase(399, <SlabItemModel>{
            "order": 399,
            "internalName": "EquipmentHats90",
            "displayName": new GameText("Straw_Hat")
        }),
        new SlabItemBase(400, <SlabItemModel>{
            "order": 400,
            "internalName": "EquipmentHats91",
            "displayName": new GameText("Wig_Bandana")
        }),
        new SlabItemBase(401, <SlabItemModel>{
            "order": 401,
            "internalName": "EquipmentHats92",
            "displayName": new GameText("Funky_Hat")
        }),
        new SlabItemBase(402, <SlabItemModel>{
            "order": 402,
            "internalName": "EquipmentHats93",
            "displayName": new GameText("Reinforced_Headband")
        }),
        new SlabItemBase(403, <SlabItemModel>{
            "order": 403,
            "internalName": "EquipmentHats94",
            "displayName": new GameText("Shogun_Helmet")
        }),
        new SlabItemBase(404, <SlabItemModel>{
            "order": 404,
            "internalName": "EquipmentHats95",
            "displayName": new GameText("Gilded_Headband")
        }),
        new SlabItemBase(405, <SlabItemModel>{
            "order": 405,
            "internalName": "EquipmentHats96",
            "displayName": new GameText("Bamboo_Hat")
        }),
        new SlabItemBase(406, <SlabItemModel>{
            "order": 406,
            "internalName": "EquipmentHats97",
            "displayName": new GameText("Festive_Beast_Mask")
        }),
        new SlabItemBase(407, <SlabItemModel>{
            "order": 407,
            "internalName": "EquipmentHats98",
            "displayName": new GameText("Heiress_Headdress")
        }),
        new SlabItemBase(408, <SlabItemModel>{
            "order": 408,
            "internalName": "EquipmentHats99",
            "displayName": new GameText("Spirited_Mane")
        }),
        new SlabItemBase(409, <SlabItemModel>{
            "order": 409,
            "internalName": "EquipmentHats100",
            "displayName": new GameText("Fiery_Mane")
        }),
        new SlabItemBase(410, <SlabItemModel>{
            "order": 410,
            "internalName": "EquipmentHats101",
            "displayName": new GameText("Guardian_Mane")
        }),
        new SlabItemBase(411, <SlabItemModel>{
            "order": 411,
            "internalName": "EquipmentHats102",
            "displayName": new GameText("Fanned_Blossomage")
        }),
        new SlabItemBase(412, <SlabItemModel>{
            "order": 412,
            "internalName": "EquipmentHats103",
            "displayName": new GameText("Dainty_Brim")
        }),
        new SlabItemBase(413, <SlabItemModel>{
            "order": 413,
            "internalName": "EquipmentHats104",
            "displayName": new GameText("Charcoal_Hat")
        }),
        new SlabItemBase(414, <SlabItemModel>{
            "order": 414,
            "internalName": "EquipmentPunching1",
            "displayName": new GameText("Boxing_Gloves")
        }),
        new SlabItemBase(415, <SlabItemModel>{
            "order": 415,
            "internalName": "EquipmentPunching2",
            "displayName": new GameText("The_Stingers")
        }),
        new SlabItemBase(416, <SlabItemModel>{
            "order": 416,
            "internalName": "EquipmentPunching3",
            "displayName": new GameText("Bandage_Wraps")
        }),
        new SlabItemBase(417, <SlabItemModel>{
            "order": 417,
            "internalName": "EquipmentPunching4",
            "displayName": new GameText("Uninflated_Glove")
        }),
        new SlabItemBase(418, <SlabItemModel>{
            "order": 418,
            "internalName": "EquipmentPunching5",
            "displayName": new GameText("Eclectic_Ordeal")
        }),
        new SlabItemBase(419, <SlabItemModel>{
            "order": 419,
            "internalName": "EquipmentPunching6",
            "displayName": new GameText("Knuckle_Sabers")
        }),
        new SlabItemBase(420, <SlabItemModel>{
            "order": 420,
            "internalName": "EquipmentPunching7",
            "displayName": new GameText("Diabolical|Gauntlet")
        }),
        new SlabItemBase(421, <SlabItemModel>{
            "order": 421,
            "internalName": "EquipmentPunching8",
            "displayName": new GameText("Molten_Core|Knucklers")
        }),
        new SlabItemBase(422, <SlabItemModel>{
            "order": 422,
            "internalName": "EquipmentPunching9",
            "displayName": new GameText("Crackled_Skull|Destroyer")
        }),
        new SlabItemBase(423, <SlabItemModel>{
            "order": 423,
            "internalName": "EquipmentPunching10",
            "displayName": new GameText("Pentastud_Slapper")
        }),
        new SlabItemBase(424, <SlabItemModel>{
            "order": 424,
            "internalName": "EquipmentPunching11",
            "displayName": new GameText("Mittens_of_the|Gods")
        }),
        new SlabItemBase(425, <SlabItemModel>{
            "order": 425,
            "internalName": "EquipmentPunching12",
            "displayName": new GameText("Talon_of_the|Hawk")
        }),
        new SlabItemBase(426, <SlabItemModel>{
            "order": 426,
            "internalName": "TestObj1",
            "displayName": new GameText("Wooden_Spear")
        }),
        new SlabItemBase(427, <SlabItemModel>{
            "order": 427,
            "internalName": "TestObj7",
            "displayName": new GameText("Steel_Axe")
        }),
        new SlabItemBase(428, <SlabItemModel>{
            "order": 428,
            "internalName": "TestObj3",
            "displayName": new GameText("Royal_Bayonet")
        }),
        new SlabItemBase(429, <SlabItemModel>{
            "order": 429,
            "internalName": "EquipmentSword1",
            "displayName": new GameText("Enforced_Slasher")
        }),
        new SlabItemBase(430, <SlabItemModel>{
            "order": 430,
            "internalName": "EquipmentSword2",
            "displayName": new GameText("The_Ice_Breaker")
        }),
        new SlabItemBase(431, <SlabItemModel>{
            "order": 431,
            "internalName": "EquipmentSword3",
            "displayName": new GameText("Deuscythe")
        }),
        new SlabItemBase(432, <SlabItemModel>{
            "order": 432,
            "internalName": "EquipmentSword4",
            "displayName": new GameText("Slimsharp_Fin")
        }),
        new SlabItemBase(433, <SlabItemModel>{
            "order": 433,
            "internalName": "EquipmentSword5",
            "displayName": new GameText("Diabolical|Flesh_Ripper")
        }),
        new SlabItemBase(434, <SlabItemModel>{
            "order": 434,
            "internalName": "EquipmentSword6",
            "displayName": new GameText("Magma_Maul")
        }),
        new SlabItemBase(435, <SlabItemModel>{
            "order": 435,
            "internalName": "EquipmentSword7",
            "displayName": new GameText("Skull_Lance")
        }),
        new SlabItemBase(436, <SlabItemModel>{
            "order": 436,
            "internalName": "EquipmentSword8",
            "displayName": new GameText("Elegant_Spear")
        }),
        new SlabItemBase(437, <SlabItemModel>{
            "order": 437,
            "internalName": "EquipmentSword9",
            "displayName": new GameText("Massive|Godbreaker")
        }),
        new SlabItemBase(438, <SlabItemModel>{
            "order": 438,
            "internalName": "EquipmentSword10",
            "displayName": new GameText("Sabertoothed|Gorehacker")
        }),
        new SlabItemBase(439, <SlabItemModel>{
            "order": 439,
            "internalName": "EquipmentBows1",
            "displayName": new GameText("Wooden_Bow")
        }),
        new SlabItemBase(440, <SlabItemModel>{
            "order": 440,
            "internalName": "EquipmentBows3",
            "displayName": new GameText("Birch_Longbow")
        }),
        new SlabItemBase(441, <SlabItemModel>{
            "order": 441,
            "internalName": "EquipmentBows4",
            "displayName": new GameText("Carrot_Launcher")
        }),
        new SlabItemBase(442, <SlabItemModel>{
            "order": 442,
            "internalName": "EquipmentBows5",
            "displayName": new GameText("Spiked_Menace")
        }),
        new SlabItemBase(443, <SlabItemModel>{
            "order": 443,
            "internalName": "EquipmentBows6",
            "displayName": new GameText("Pharaoh_Bow")
        }),
        new SlabItemBase(444, <SlabItemModel>{
            "order": 444,
            "internalName": "EquipmentBows7",
            "displayName": new GameText("Blizzard_Bow")
        }),
        new SlabItemBase(445, <SlabItemModel>{
            "order": 445,
            "internalName": "EquipmentBows8",
            "displayName": new GameText("Blackhole_Bow")
        }),
        new SlabItemBase(446, <SlabItemModel>{
            "order": 446,
            "internalName": "EquipmentBows9",
            "displayName": new GameText("Shardsure_Leif")
        }),
        new SlabItemBase(447, <SlabItemModel>{
            "order": 447,
            "internalName": "EquipmentBows10",
            "displayName": new GameText("Diabolical|Continuit")
        }),
        new SlabItemBase(448, <SlabItemModel>{
            "order": 448,
            "internalName": "EquipmentBows11",
            "displayName": new GameText("Sediment_Core|Grunkler")
        }),
        new SlabItemBase(449, <SlabItemModel>{
            "order": 449,
            "internalName": "EquipmentBows12",
            "displayName": new GameText("Spine_Tingler|Sniper")
        }),
        new SlabItemBase(450, <SlabItemModel>{
            "order": 450,
            "internalName": "EquipmentBows13",
            "displayName": new GameText("Pristine_Longbow")
        }),
        new SlabItemBase(451, <SlabItemModel>{
            "order": 451,
            "internalName": "EquipmentBows14",
            "displayName": new GameText("Doublestring|Godshooter")
        }),
        new SlabItemBase(452, <SlabItemModel>{
            "order": 452,
            "internalName": "EquipmentBows15",
            "displayName": new GameText("Raptor|Shardslinger")
        }),
        new SlabItemBase(453, <SlabItemModel>{
            "order": 453,
            "internalName": "EquipmentWands1",
            "displayName": new GameText("Gnarled_Wand")
        }),
        new SlabItemBase(454, <SlabItemModel>{
            "order": 454,
            "internalName": "EquipmentWands2",
            "displayName": new GameText("Quarterstaff")
        }),
        new SlabItemBase(455, <SlabItemModel>{
            "order": 455,
            "internalName": "EquipmentWands5",
            "displayName": new GameText("Starlight")
        }),
        new SlabItemBase(456, <SlabItemModel>{
            "order": 456,
            "internalName": "EquipmentWands6",
            "displayName": new GameText("Crows_Nest")
        }),
        new SlabItemBase(457, <SlabItemModel>{
            "order": 457,
            "internalName": "EquipmentWands3",
            "displayName": new GameText("Spriggly_Storm")
        }),
        new SlabItemBase(458, <SlabItemModel>{
            "order": 458,
            "internalName": "EquipmentWands7",
            "displayName": new GameText("Grey_Gatsby")
        }),
        new SlabItemBase(459, <SlabItemModel>{
            "order": 459,
            "internalName": "EquipmentWands8",
            "displayName": new GameText("Skullslip_Hallow")
        }),
        new SlabItemBase(460, <SlabItemModel>{
            "order": 460,
            "internalName": "EquipmentWands9",
            "displayName": new GameText("Diabolical|Opticule")
        }),
        new SlabItemBase(461, <SlabItemModel>{
            "order": 461,
            "internalName": "EquipmentWands10",
            "displayName": new GameText("Cattle_Core|Soothsayer_Staff")
        }),
        new SlabItemBase(462, <SlabItemModel>{
            "order": 462,
            "internalName": "EquipmentWands11",
            "displayName": new GameText("Staff_of_the|Undead_Plague")
        }),
        new SlabItemBase(463, <SlabItemModel>{
            "order": 463,
            "internalName": "EquipmentWands12",
            "displayName": new GameText("Sparky_Marble|Staff")
        }),
        new SlabItemBase(464, <SlabItemModel>{
            "order": 464,
            "internalName": "EquipmentWands13",
            "displayName": new GameText("Magnifique|Godcaster")
        }),
        new SlabItemBase(465, <SlabItemModel>{
            "order": 465,
            "internalName": "EquipmentWands14",
            "displayName": new GameText("Beastly|Orblauncher")
        }),
        new SlabItemBase(466, <SlabItemModel>{
            "order": 466,
            "internalName": "EquipmentShirts1",
            "displayName": new GameText("Orange_Tee")
        }),
        new SlabItemBase(467, <SlabItemModel>{
            "order": 467,
            "internalName": "EquipmentShirts17",
            "displayName": new GameText("MCR_Tshirt")
        }),
        new SlabItemBase(468, <SlabItemModel>{
            "order": 468,
            "internalName": "EquipmentShirts19",
            "displayName": new GameText("Planktop")
        }),
        new SlabItemBase(469, <SlabItemModel>{
            "order": 469,
            "internalName": "EquipmentShirts20",
            "displayName": new GameText("Hide_Shirt")
        }),
        new SlabItemBase(470, <SlabItemModel>{
            "order": 470,
            "internalName": "EquipmentShirts24",
            "displayName": new GameText("Green_Tee")
        }),
        new SlabItemBase(471, <SlabItemModel>{
            "order": 471,
            "internalName": "EquipmentShirts25",
            "displayName": new GameText("Purple_Tee")
        }),
        new SlabItemBase(472, <SlabItemModel>{
            "order": 472,
            "internalName": "EquipmentShirts2",
            "displayName": new GameText("Blue_Tee")
        }),
        new SlabItemBase(473, <SlabItemModel>{
            "order": 473,
            "internalName": "EquipmentShirts16",
            "displayName": new GameText("Spore_Tee")
        }),
        new SlabItemBase(474, <SlabItemModel>{
            "order": 474,
            "internalName": "EquipmentShirts3",
            "displayName": new GameText("Black_Tee")
        }),
        new SlabItemBase(475, <SlabItemModel>{
            "order": 475,
            "internalName": "EquipmentShirts21",
            "displayName": new GameText("Tattered_Cloth")
        }),
        new SlabItemBase(476, <SlabItemModel>{
            "order": 476,
            "internalName": "EquipmentShirts10",
            "displayName": new GameText("Fur_Shirt")
        }),
        new SlabItemBase(477, <SlabItemModel>{
            "order": 477,
            "internalName": "EquipmentShirts11",
            "displayName": new GameText("Copper_Platebody")
        }),
        new SlabItemBase(478, <SlabItemModel>{
            "order": 478,
            "internalName": "EquipmentShirts12",
            "displayName": new GameText("Iron_Platebody")
        }),
        new SlabItemBase(479, <SlabItemModel>{
            "order": 479,
            "internalName": "EquipmentShirts13",
            "displayName": new GameText("Gold_Platebody")
        }),
        new SlabItemBase(480, <SlabItemModel>{
            "order": 480,
            "internalName": "EquipmentShirts18",
            "displayName": new GameText("Amarok_Bodyplate")
        }),
        new SlabItemBase(481, <SlabItemModel>{
            "order": 481,
            "internalName": "EquipmentShirts14",
            "displayName": new GameText("Platinum_Platbody")
        }),
        new SlabItemBase(482, <SlabItemModel>{
            "order": 482,
            "internalName": "EquipmentShirts40",
            "displayName": new GameText("Mining_Overalls")
        }),
        new SlabItemBase(483, <SlabItemModel>{
            "order": 483,
            "internalName": "EquipmentShirts5",
            "displayName": new GameText("Studded_Hide")
        }),
        new SlabItemBase(484, <SlabItemModel>{
            "order": 484,
            "internalName": "EquipmentShirts23",
            "displayName": new GameText("Feral_Leathering")
        }),
        new SlabItemBase(485, <SlabItemModel>{
            "order": 485,
            "internalName": "EquipmentShirts22",
            "displayName": new GameText("Furled_Robes")
        }),
        new SlabItemBase(486, <SlabItemModel>{
            "order": 486,
            "internalName": "EquipmentShirts15",
            "displayName": new GameText("Dementia_Body")
        }),
        new SlabItemBase(487, <SlabItemModel>{
            "order": 487,
            "internalName": "EquipmentShirts26",
            "displayName": new GameText("Efaunt_Ribcage")
        }),
        new SlabItemBase(488, <SlabItemModel>{
            "order": 488,
            "internalName": "EquipmentShirts27",
            "displayName": new GameText("Void_Imperium|Platebody")
        }),
        new SlabItemBase(489, <SlabItemModel>{
            "order": 489,
            "internalName": "EquipmentShirts31",
            "displayName": new GameText("Member_Hoodie")
        }),
        new SlabItemBase(490, <SlabItemModel>{
            "order": 490,
            "internalName": "EquipmentShirts28",
            "displayName": new GameText("Damascus_Plates")
        }),
        new SlabItemBase(491, <SlabItemModel>{
            "order": 491,
            "internalName": "EquipmentShirts29",
            "displayName": new GameText("Evergreen_Wraps")
        }),
        new SlabItemBase(492, <SlabItemModel>{
            "order": 492,
            "internalName": "EquipmentShirts30",
            "displayName": new GameText("Elegantine_Robes")
        }),
        new SlabItemBase(493, <SlabItemModel>{
            "order": 493,
            "internalName": "EquipmentShirts6",
            "displayName": new GameText("Chizoar_Bodyplate")
        }),
        new SlabItemBase(494, <SlabItemModel>{
            "order": 494,
            "internalName": "EquipmentShirts32",
            "displayName": new GameText("Lustre_Chestplate")
        }),
        new SlabItemBase(495, <SlabItemModel>{
            "order": 495,
            "internalName": "EquipmentShirts33",
            "displayName": new GameText("Diabolical|Abdomen")
        }),
        new SlabItemBase(496, <SlabItemModel>{
            "order": 496,
            "internalName": "EquipmentShirts34",
            "displayName": new GameText("Trollish_Garb")
        }),
        new SlabItemBase(497, <SlabItemModel>{
            "order": 497,
            "internalName": "EquipmentShirts35",
            "displayName": new GameText("Magma_Core|Wavemaille")
        }),
        new SlabItemBase(498, <SlabItemModel>{
            "order": 498,
            "internalName": "EquipmentShirts36",
            "displayName": new GameText("Serrated_Chest|of_the_Divine")
        }),
        new SlabItemBase(499, <SlabItemModel>{
            "order": 499,
            "internalName": "EquipmentShirts37",
            "displayName": new GameText("Marbiglass_Tunic")
        }),
        new SlabItemBase(500, <SlabItemModel>{
            "order": 500,
            "internalName": "EquipmentShirts38",
            "displayName": new GameText("Robe_of_the_Gods")
        }),
        new SlabItemBase(501, <SlabItemModel>{
            "order": 501,
            "internalName": "EquipmentShirts39",
            "displayName": new GameText("Emperor|Sokutai_Ho")
        }),
        new SlabItemBase(502, <SlabItemModel>{
            "order": 502,
            "internalName": "EquipmentShirts41",
            "displayName": new GameText("Prehistoric|Parka")
        }),
        new SlabItemBase(503, <SlabItemModel>{
            "order": 503,
            "internalName": "EquipmentPants1",
            "displayName": new GameText("Torn_Jeans")
        }),
        new SlabItemBase(504, <SlabItemModel>{
            "order": 504,
            "internalName": "EquipmentPants2",
            "displayName": new GameText("Copper_Platelegs")
        }),
        new SlabItemBase(505, <SlabItemModel>{
            "order": 505,
            "internalName": "EquipmentPants3",
            "displayName": new GameText("Iron_Platelegs")
        }),
        new SlabItemBase(506, <SlabItemModel>{
            "order": 506,
            "internalName": "EquipmentPants4",
            "displayName": new GameText("Gold_Platelegs")
        }),
        new SlabItemBase(507, <SlabItemModel>{
            "order": 507,
            "internalName": "EquipmentPants17",
            "displayName": new GameText("Amarok_Hinds")
        }),
        new SlabItemBase(508, <SlabItemModel>{
            "order": 508,
            "internalName": "EquipmentPants5",
            "displayName": new GameText("Platinum_Shins")
        }),
        new SlabItemBase(509, <SlabItemModel>{
            "order": 509,
            "internalName": "EquipmentPants6",
            "displayName": new GameText("Dementia_Shins")
        }),
        new SlabItemBase(510, <SlabItemModel>{
            "order": 510,
            "internalName": "EquipmentPants20",
            "displayName": new GameText("Efaunt_Hipilium")
        }),
        new SlabItemBase(511, <SlabItemModel>{
            "order": 511,
            "internalName": "EquipmentPants21",
            "displayName": new GameText("Void_Imperium|Shardshins")
        }),
        new SlabItemBase(512, <SlabItemModel>{
            "order": 512,
            "internalName": "EquipmentPants10",
            "displayName": new GameText("Give_Up_On_Life|Pants")
        }),
        new SlabItemBase(513, <SlabItemModel>{
            "order": 513,
            "internalName": "EquipmentPants15",
            "displayName": new GameText("Bleached_Designer|Wode_Patch_Pants")
        }),
        new SlabItemBase(514, <SlabItemModel>{
            "order": 514,
            "internalName": "EquipmentPants16",
            "displayName": new GameText("Adam's_Leaf")
        }),
        new SlabItemBase(515, <SlabItemModel>{
            "order": 515,
            "internalName": "EquipmentPants18",
            "displayName": new GameText("Dirty_Coal_Miner|Baggy_Soot_Pants")
        }),
        new SlabItemBase(516, <SlabItemModel>{
            "order": 516,
            "internalName": "EquipmentPants19",
            "displayName": new GameText("Trimmed_Rune|Platelegs")
        }),
        new SlabItemBase(517, <SlabItemModel>{
            "order": 517,
            "internalName": "EquipmentPants22",
            "displayName": new GameText("Fishing_Overalls")
        }),
        new SlabItemBase(518, <SlabItemModel>{
            "order": 518,
            "internalName": "EquipmentPants23",
            "displayName": new GameText("Bandito_Pantaloon")
        }),
        new SlabItemBase(519, <SlabItemModel>{
            "order": 519,
            "internalName": "EquipmentPants9",
            "displayName": new GameText("Chizoar_Scaled|Leggings")
        }),
        new SlabItemBase(520, <SlabItemModel>{
            "order": 520,
            "internalName": "EquipmentPants24",
            "displayName": new GameText("Lustre_Scales")
        }),
        new SlabItemBase(521, <SlabItemModel>{
            "order": 521,
            "internalName": "EquipmentPants25",
            "displayName": new GameText("Diabolical_Trimed|Leg_Guards")
        }),
        new SlabItemBase(522, <SlabItemModel>{
            "order": 522,
            "internalName": "EquipmentPants8",
            "displayName": new GameText("Twisted_Scales")
        }),
        new SlabItemBase(523, <SlabItemModel>{
            "order": 523,
            "internalName": "EquipmentPants26",
            "displayName": new GameText("Magma_Core|Battleskirt")
        }),
        new SlabItemBase(524, <SlabItemModel>{
            "order": 524,
            "internalName": "EquipmentPants27",
            "displayName": new GameText("Spiked_Leggings|of_the_Divine")
        }),
        new SlabItemBase(525, <SlabItemModel>{
            "order": 525,
            "internalName": "EquipmentPants29",
            "displayName": new GameText("Marbiglass_Legplates")
        }),
        new SlabItemBase(526, <SlabItemModel>{
            "order": 526,
            "internalName": "EquipmentPants30",
            "displayName": new GameText("Tatters_of_the_Gods")
        }),
        new SlabItemBase(527, <SlabItemModel>{
            "order": 527,
            "internalName": "EquipmentPants31",
            "displayName": new GameText("Emperor_Zubon")
        }),
        new SlabItemBase(528, <SlabItemModel>{
            "order": 528,
            "internalName": "EquipmentPants32",
            "displayName": new GameText("Prehistoric|Pantaloons")
        }),
        new SlabItemBase(529, <SlabItemModel>{
            "order": 529,
            "internalName": "EquipmentShoes1",
            "displayName": new GameText("Copper_Boots")
        }),
        new SlabItemBase(530, <SlabItemModel>{
            "order": 530,
            "internalName": "EquipmentShoes9",
            "displayName": new GameText("Flip_Flops")
        }),
        new SlabItemBase(531, <SlabItemModel>{
            "order": 531,
            "internalName": "EquipmentShoes15",
            "displayName": new GameText("Iron_Boots")
        }),
        new SlabItemBase(532, <SlabItemModel>{
            "order": 532,
            "internalName": "EquipmentShoes3",
            "displayName": new GameText("Gold_Boots")
        }),
        new SlabItemBase(533, <SlabItemModel>{
            "order": 533,
            "internalName": "EquipmentShoes20",
            "displayName": new GameText("Amarok_Paws")
        }),
        new SlabItemBase(534, <SlabItemModel>{
            "order": 534,
            "internalName": "EquipmentShoes4",
            "displayName": new GameText("Platinum_Boots")
        }),
        new SlabItemBase(535, <SlabItemModel>{
            "order": 535,
            "internalName": "EquipmentShoes5",
            "displayName": new GameText("Dementia_Boots")
        }),
        new SlabItemBase(536, <SlabItemModel>{
            "order": 536,
            "internalName": "EquipmentShoes21",
            "displayName": new GameText("Efaunts_Broken|Ankles")
        }),
        new SlabItemBase(537, <SlabItemModel>{
            "order": 537,
            "internalName": "EquipmentShoes22",
            "displayName": new GameText("Void_Imperium|Kicks")
        }),
        new SlabItemBase(538, <SlabItemModel>{
            "order": 538,
            "internalName": "EquipmentShoes7",
            "displayName": new GameText("Goo_Galoshes")
        }),
        new SlabItemBase(539, <SlabItemModel>{
            "order": 539,
            "internalName": "EquipmentShoes16",
            "displayName": new GameText("Cavern_Trekkers")
        }),
        new SlabItemBase(540, <SlabItemModel>{
            "order": 540,
            "internalName": "EquipmentShoes17",
            "displayName": new GameText("Logger_Heels")
        }),
        new SlabItemBase(541, <SlabItemModel>{
            "order": 541,
            "internalName": "EquipmentShoes18",
            "displayName": new GameText("Angler_Boots")
        }),
        new SlabItemBase(542, <SlabItemModel>{
            "order": 542,
            "internalName": "EquipmentShoes19",
            "displayName": new GameText("Bandito_Boots")
        }),
        new SlabItemBase(543, <SlabItemModel>{
            "order": 543,
            "internalName": "EquipmentShoes2",
            "displayName": new GameText("Eyern_Boots")
        }),
        new SlabItemBase(544, <SlabItemModel>{
            "order": 544,
            "internalName": "EquipmentShoes14",
            "displayName": new GameText("Cauldrunners")
        }),
        new SlabItemBase(545, <SlabItemModel>{
            "order": 545,
            "internalName": "EquipmentShoes23",
            "displayName": new GameText("Chizoar|Walkers")
        }),
        new SlabItemBase(546, <SlabItemModel>{
            "order": 546,
            "internalName": "EquipmentShoes26",
            "displayName": new GameText("Rough_Rockers")
        }),
        new SlabItemBase(547, <SlabItemModel>{
            "order": 547,
            "internalName": "EquipmentShoes27",
            "displayName": new GameText("Fiberous_Footings")
        }),
        new SlabItemBase(548, <SlabItemModel>{
            "order": 548,
            "internalName": "EquipmentShoes28",
            "displayName": new GameText("Deep_Sea_Galoshes")
        }),
        new SlabItemBase(549, <SlabItemModel>{
            "order": 549,
            "internalName": "EquipmentShoes29",
            "displayName": new GameText("Spaggy_Westerados")
        }),
        new SlabItemBase(550, <SlabItemModel>{
            "order": 550,
            "internalName": "EquipmentShoes30",
            "displayName": new GameText("Cooking_Clogs")
        }),
        new SlabItemBase(551, <SlabItemModel>{
            "order": 551,
            "internalName": "EquipmentShoes31",
            "displayName": new GameText("Chef_Hat|Shoes")
        }),
        new SlabItemBase(552, <SlabItemModel>{
            "order": 552,
            "internalName": "EquipmentShoes32",
            "displayName": new GameText("Laboratory_Scrubs")
        }),
        new SlabItemBase(553, <SlabItemModel>{
            "order": 553,
            "internalName": "EquipmentShoes33",
            "displayName": new GameText("Sheek_Scrubs")
        }),
        new SlabItemBase(554, <SlabItemModel>{
            "order": 554,
            "internalName": "EquipmentShoes39",
            "displayName": new GameText("Divvy_Slippers")
        }),
        new SlabItemBase(555, <SlabItemModel>{
            "order": 555,
            "internalName": "EquipmentShoes24",
            "displayName": new GameText("Lustre_Shieldshoe")
        }),
        new SlabItemBase(556, <SlabItemModel>{
            "order": 556,
            "internalName": "EquipmentShoes25",
            "displayName": new GameText("Diabolical_Toe|Tips")
        }),
        new SlabItemBase(557, <SlabItemModel>{
            "order": 557,
            "internalName": "EquipmentShoes34",
            "displayName": new GameText("Soles_of|the_Troll")
        }),
        new SlabItemBase(558, <SlabItemModel>{
            "order": 558,
            "internalName": "EquipmentShoes35",
            "displayName": new GameText("Magma_Core|Lavarunners")
        }),
        new SlabItemBase(559, <SlabItemModel>{
            "order": 559,
            "internalName": "EquipmentShoes36",
            "displayName": new GameText("Devious_Slippers|of_the_Divine")
        }),
        new SlabItemBase(560, <SlabItemModel>{
            "order": 560,
            "internalName": "EquipmentShoes37",
            "displayName": new GameText("Marbiglass_Soles")
        }),
        new SlabItemBase(561, <SlabItemModel>{
            "order": 561,
            "internalName": "EquipmentShoes38",
            "displayName": new GameText("Drip_of_the_Gods")
        }),
        new SlabItemBase(562, <SlabItemModel>{
            "order": 562,
            "internalName": "EquipmentShoes40",
            "displayName": new GameText("Emperor_Geta")
        }),
        new SlabItemBase(563, <SlabItemModel>{
            "order": 563,
            "internalName": "EquipmentShoes41",
            "displayName": new GameText("Prehistoric|Bracers")
        }),
        new SlabItemBase(564, <SlabItemModel>{
            "order": 564,
            "internalName": "EquipmentPendant9",
            "displayName": new GameText("Little_Wooden|Katana")
        }),
        new SlabItemBase(565, <SlabItemModel>{
            "order": 565,
            "internalName": "EquipmentPendant32",
            "displayName": new GameText("Slimy_Necklace")
        }),
        new SlabItemBase(566, <SlabItemModel>{
            "order": 566,
            "internalName": "EquipmentPendant10",
            "displayName": new GameText("Sleek_Shank")
        }),
        new SlabItemBase(567, <SlabItemModel>{
            "order": 567,
            "internalName": "EquipmentPendant11",
            "displayName": new GameText("Carrot_Horror")
        }),
        new SlabItemBase(568, <SlabItemModel>{
            "order": 568,
            "internalName": "EquipmentPendant12",
            "displayName": new GameText("Tarantulight")
        }),
        new SlabItemBase(569, <SlabItemModel>{
            "order": 569,
            "internalName": "EquipmentPendant14",
            "displayName": new GameText("Fuscismatia")
        }),
        new SlabItemBase(570, <SlabItemModel>{
            "order": 570,
            "internalName": "EquipmentPendant16",
            "displayName": new GameText("Strung_Bludgeon")
        }),
        new SlabItemBase(571, <SlabItemModel>{
            "order": 571,
            "internalName": "EquipmentPendant17",
            "displayName": new GameText("Chaotic_Amarok|Pendant")
        }),
        new SlabItemBase(572, <SlabItemModel>{
            "order": 572,
            "internalName": "EquipmentPendant18",
            "displayName": new GameText("Strung_Steamy")
        }),
        new SlabItemBase(573, <SlabItemModel>{
            "order": 573,
            "internalName": "EquipmentPendant19",
            "displayName": new GameText("Cedar_Pendant")
        }),
        new SlabItemBase(574, <SlabItemModel>{
            "order": 574,
            "internalName": "EquipmentPendant34",
            "displayName": new GameText("Charred_Pendant")
        }),
        new SlabItemBase(575, <SlabItemModel>{
            "order": 575,
            "internalName": "EquipmentPendant20",
            "displayName": new GameText("Fishhead_Pendant")
        }),
        new SlabItemBase(576, <SlabItemModel>{
            "order": 576,
            "internalName": "EquipmentPendant21",
            "displayName": new GameText("Deathly_Cluster|Pendant")
        }),
        new SlabItemBase(577, <SlabItemModel>{
            "order": 577,
            "internalName": "EquipmentPendant22",
            "displayName": new GameText("Hallowed_Tail|Pendant")
        }),
        new SlabItemBase(578, <SlabItemModel>{
            "order": 578,
            "internalName": "EquipmentPendant23",
            "displayName": new GameText("Persephones|Bouquet")
        }),
        new SlabItemBase(579, <SlabItemModel>{
            "order": 579,
            "internalName": "EquipmentPendant24",
            "displayName": new GameText("Chizoars_Blankie")
        }),
        new SlabItemBase(580, <SlabItemModel>{
            "order": 580,
            "internalName": "EquipmentPendant25",
            "displayName": new GameText("Chizoars_Caustic|Scarf")
        }),
        new SlabItemBase(581, <SlabItemModel>{
            "order": 581,
            "internalName": "EquipmentPendant26",
            "displayName": new GameText("Polished_Bludgeon")
        }),
        new SlabItemBase(582, <SlabItemModel>{
            "order": 582,
            "internalName": "EquipmentPendant27",
            "displayName": new GameText("Skullfish_Pendant")
        }),
        new SlabItemBase(583, <SlabItemModel>{
            "order": 583,
            "internalName": "EquipmentPendant36",
            "displayName": new GameText("Butterfly_Pendant")
        }),
        new SlabItemBase(584, <SlabItemModel>{
            "order": 584,
            "internalName": "EquipmentPendant28",
            "displayName": new GameText("Crescent_Moon|Pendant")
        }),
        new SlabItemBase(585, <SlabItemModel>{
            "order": 585,
            "internalName": "EquipmentPendant31",
            "displayName": new GameText("Deathbloom_Flower|Pendant")
        }),
        new SlabItemBase(586, <SlabItemModel>{
            "order": 586,
            "internalName": "EquipmentPendant29",
            "displayName": new GameText("Strung_Tooth|of_the_Divine")
        }),
        new SlabItemBase(587, <SlabItemModel>{
            "order": 587,
            "internalName": "EquipmentPendant30",
            "displayName": new GameText("The_Divine|Scarf")
        }),
        new SlabItemBase(588, <SlabItemModel>{
            "order": 588,
            "internalName": "EquipmentPendant33",
            "displayName": new GameText("Emerald_Bling|Pendant")
        }),
        new SlabItemBase(589, <SlabItemModel>{
            "order": 589,
            "internalName": "EquipmentPendant35",
            "displayName": new GameText("Bramble_of_the|Emperor")
        }),
        new SlabItemBase(590, <SlabItemModel>{
            "order": 590,
            "internalName": "EquipmentRings2",
            "displayName": new GameText("Copper_Band")
        }),
        new SlabItemBase(591, <SlabItemModel>{
            "order": 591,
            "internalName": "EquipmentRings3",
            "displayName": new GameText("Steel_Band")
        }),
        new SlabItemBase(592, <SlabItemModel>{
            "order": 592,
            "internalName": "EquipmentRings6",
            "displayName": new GameText("Death_Wish")
        }),
        new SlabItemBase(593, <SlabItemModel>{
            "order": 593,
            "internalName": "EquipmentRings7",
            "displayName": new GameText("Pugilist_Demise")
        }),
        new SlabItemBase(594, <SlabItemModel>{
            "order": 594,
            "internalName": "EquipmentRings11",
            "displayName": new GameText("Defenders_Dignity")
        }),
        new SlabItemBase(595, <SlabItemModel>{
            "order": 595,
            "internalName": "EquipmentRings12",
            "displayName": new GameText("Frisbee_Ring")
        }),
        new SlabItemBase(596, <SlabItemModel>{
            "order": 596,
            "internalName": "EquipmentRings13",
            "displayName": new GameText("Silver_Stopwatch")
        }),
        new SlabItemBase(597, <SlabItemModel>{
            "order": 597,
            "internalName": "EquipmentRings14",
            "displayName": new GameText("Dooble_Goopi")
        }),
        new SlabItemBase(598, <SlabItemModel>{
            "order": 598,
            "internalName": "EquipmentRings15",
            "displayName": new GameText("Sanic_Ring")
        }),
        new SlabItemBase(599, <SlabItemModel>{
            "order": 599,
            "internalName": "EquipmentRings16",
            "displayName": new GameText("Efaunt_Trunculus")
        }),
        new SlabItemBase(600, <SlabItemModel>{
            "order": 600,
            "internalName": "EquipmentRings21",
            "displayName": new GameText("Elf_Twist_Ring")
        }),
        new SlabItemBase(601, <SlabItemModel>{
            "order": 601,
            "internalName": "EquipmentRings20",
            "displayName": new GameText("Rex_Ring")
        }),
        new SlabItemBase(602, <SlabItemModel>{
            "order": 602,
            "internalName": "EquipmentRings19",
            "displayName": new GameText("Bejeweled_Ring")
        }),
        new SlabItemBase(603, <SlabItemModel>{
            "order": 603,
            "internalName": "EquipmentRings38",
            "displayName": new GameText("Starstrut_Ring")
        }),
        new SlabItemBase(604, <SlabItemModel>{
            "order": 604,
            "internalName": "EquipmentRingsFishing1",
            "displayName": new GameText("Shallow_Watering")
        }),
        new SlabItemBase(605, <SlabItemModel>{
            "order": 605,
            "internalName": "EquipmentRingsFishing2",
            "displayName": new GameText("Oceanic_Ring")
        }),
        new SlabItemBase(606, <SlabItemModel>{
            "order": 606,
            "internalName": "EquipmentRingsFishing3",
            "displayName": new GameText("Deepwater_Trench|Ring")
        }),
        new SlabItemBase(607, <SlabItemModel>{
            "order": 607,
            "internalName": "EquipmentRings22",
            "displayName": new GameText("Tenacity_Ring")
        }),
        new SlabItemBase(608, <SlabItemModel>{
            "order": 608,
            "internalName": "EquipmentRings18",
            "displayName": new GameText("The_Emperor's_Opal")
        }),
        new SlabItemBase(609, <SlabItemModel>{
            "order": 609,
            "internalName": "EquipmentRings36",
            "displayName": new GameText("Demented_Emperor|Opal")
        }),
        new SlabItemBase(610, <SlabItemModel>{
            "order": 610,
            "internalName": "EquipmentRings23",
            "displayName": new GameText("Neutron_Ice_Ring")
        }),
        new SlabItemBase(611, <SlabItemModel>{
            "order": 611,
            "internalName": "EquipmentRings24",
            "displayName": new GameText("Lab_Ring")
        }),
        new SlabItemBase(612, <SlabItemModel>{
            "order": 612,
            "internalName": "EquipmentRings25",
            "displayName": new GameText("Chef_Ring")
        }),
        new SlabItemBase(613, <SlabItemModel>{
            "order": 613,
            "internalName": "EquipmentRings26",
            "displayName": new GameText("Serrated_Rex|Ring")
        }),
        new SlabItemBase(614, <SlabItemModel>{
            "order": 614,
            "internalName": "EquipmentRings27",
            "displayName": new GameText("Protectors_Pride")
        }),
        new SlabItemBase(615, <SlabItemModel>{
            "order": 615,
            "internalName": "EquipmentRings28",
            "displayName": new GameText("Midnight|Stopwatch")
        }),
        new SlabItemBase(616, <SlabItemModel>{
            "order": 616,
            "internalName": "EquipmentRings29",
            "displayName": new GameText("Dawn_Stopwatch")
        }),
        new SlabItemBase(617, <SlabItemModel>{
            "order": 617,
            "internalName": "EquipmentRings35",
            "displayName": new GameText("Zero_Point|Stopwatch")
        }),
        new SlabItemBase(618, <SlabItemModel>{
            "order": 618,
            "internalName": "EquipmentRings30",
            "displayName": new GameText("Souped_Lab_Ring")
        }),
        new SlabItemBase(619, <SlabItemModel>{
            "order": 619,
            "internalName": "EquipmentRings33",
            "displayName": new GameText("Dune_Killer|Ring")
        }),
        new SlabItemBase(620, <SlabItemModel>{
            "order": 620,
            "internalName": "EquipmentRings31",
            "displayName": new GameText("Tundra_Killer|Ring")
        }),
        new SlabItemBase(621, <SlabItemModel>{
            "order": 621,
            "internalName": "EquipmentRings32",
            "displayName": new GameText("Nebula_Killer|Ring")
        }),
        new SlabItemBase(622, <SlabItemModel>{
            "order": 622,
            "internalName": "EquipmentRings34",
            "displayName": new GameText("Magma_Killer|Ring")
        }),
        new SlabItemBase(623, <SlabItemModel>{
            "order": 623,
            "internalName": "EquipmentRings37",
            "displayName": new GameText("Spirit_Killer|Ring")
        }),
        new SlabItemBase(624, <SlabItemModel>{
            "order": 624,
            "internalName": "EquipmentRingsChat10",
            "displayName": new GameText("Meteorite_Ring")
        }),
        new SlabItemBase(625, <SlabItemModel>{
            "order": 625,
            "internalName": "EquipmentRingsChat1",
            "displayName": new GameText("Love_Ring")
        }),
        new SlabItemBase(626, <SlabItemModel>{
            "order": 626,
            "internalName": "EquipmentRingsChat2",
            "displayName": new GameText("Leafy_Ring")
        }),
        new SlabItemBase(627, <SlabItemModel>{
            "order": 627,
            "internalName": "EquipmentRingsChat3",
            "displayName": new GameText("Wealth_Ring")
        }),
        new SlabItemBase(628, <SlabItemModel>{
            "order": 628,
            "internalName": "EquipmentRingsChat4",
            "displayName": new GameText("Bob_Ring")
        }),
        new SlabItemBase(629, <SlabItemModel>{
            "order": 629,
            "internalName": "EquipmentRingsChat5",
            "displayName": new GameText("Bubble_Ring")
        }),
        new SlabItemBase(630, <SlabItemModel>{
            "order": 630,
            "internalName": "EquipmentRingsChat11",
            "displayName": new GameText("Equinox_Ring")
        }),
        new SlabItemBase(631, <SlabItemModel>{
            "order": 631,
            "internalName": "EquipmentRingsChat9",
            "displayName": new GameText("HONK_Ring")
        }),
        new SlabItemBase(632, <SlabItemModel>{
            "order": 632,
            "internalName": "EquipmentRingsChat6",
            "displayName": new GameText("Cthulu's_Ring")
        }),
        new SlabItemBase(633, <SlabItemModel>{
            "order": 633,
            "internalName": "EquipmentCape3",
            "displayName": new GameText("Radiant_Amarok|Backstabber")
        }),
        new SlabItemBase(634, <SlabItemModel>{
            "order": 634,
            "internalName": "EquipmentCape4",
            "displayName": new GameText("Gilded_Efaunt|Dislodged_Tusks")
        }),
        new SlabItemBase(635, <SlabItemModel>{
            "order": 635,
            "internalName": "EquipmentCape5",
            "displayName": new GameText("Blighted_Chizoar|Shard_Cape")
        }),
        new SlabItemBase(636, <SlabItemModel>{
            "order": 636,
            "internalName": "EquipmentCape6",
            "displayName": new GameText("Cascading_Scaled|Cape_of_Krieg")
        }),
        new SlabItemBase(637, <SlabItemModel>{
            "order": 637,
            "internalName": "EquipmentCape13",
            "displayName": new GameText("Eternal_Flames_of|The_Divine")
        }),
        new SlabItemBase(638, <SlabItemModel>{
            "order": 638,
            "internalName": "EquipmentCape17",
            "displayName": new GameText("Gilded_Emperor|Wings")
        }),
        new SlabItemBase(639, <SlabItemModel>{
            "order": 639,
            "internalName": "EquipmentCape0",
            "displayName": new GameText("Angel_Wings")
        }),
        new SlabItemBase(640, <SlabItemModel>{
            "order": 640,
            "internalName": "EquipmentCape2",
            "displayName": new GameText("Easter_Egg|Backpack")
        }),
        new SlabItemBase(641, <SlabItemModel>{
            "order": 641,
            "internalName": "EquipmentCape7",
            "displayName": new GameText("Molten_Cloak")
        }),
        new SlabItemBase(642, <SlabItemModel>{
            "order": 642,
            "internalName": "EquipmentCape8",
            "displayName": new GameText("Giant_Rose")
        }),
        new SlabItemBase(643, <SlabItemModel>{
            "order": 643,
            "internalName": "EquipmentCape9",
            "displayName": new GameText("Giant_Violet")
        }),
        new SlabItemBase(644, <SlabItemModel>{
            "order": 644,
            "internalName": "EquipmentCape10",
            "displayName": new GameText("Giant_Starflower")
        }),
        new SlabItemBase(645, <SlabItemModel>{
            "order": 645,
            "internalName": "EquipmentCape11",
            "displayName": new GameText("Riftwalker_Wings")
        }),
        new SlabItemBase(646, <SlabItemModel>{
            "order": 646,
            "internalName": "EquipmentCape12",
            "displayName": new GameText("Blooming_Vine")
        }),
        new SlabItemBase(647, <SlabItemModel>{
            "order": 647,
            "internalName": "EquipmentCape14",
            "displayName": new GameText("Phoenix_Wings")
        }),
        new SlabItemBase(648, <SlabItemModel>{
            "order": 648,
            "internalName": "EquipmentCape15",
            "displayName": new GameText("Giant_Nightshade")
        }),
        new SlabItemBase(649, <SlabItemModel>{
            "order": 649,
            "internalName": "EquipmentCape16",
            "displayName": new GameText("Timeless|Watch")
        }),
        new SlabItemBase(650, <SlabItemModel>{
            "order": 650,
            "internalName": "EquipmentCape18",
            "displayName": new GameText("Chains_of_the|Gilded_Vaultguard")
        }),
        new SlabItemBase(651, <SlabItemModel>{
            "order": 651,
            "internalName": "EquipmentCape19",
            "displayName": new GameText("Dragonroll|Mantlepiece")
        }),
        new SlabItemBase(652, <SlabItemModel>{
            "order": 652,
            "internalName": "EquipmentCape20",
            "displayName": new GameText("Beeg_Egg")
        }),
        new SlabItemBase(653, <SlabItemModel>{
            "order": 653,
            "internalName": "EquipmentCape21",
            "displayName": new GameText("Crystal_Crescent")
        }),
        new SlabItemBase(654, <SlabItemModel>{
            "order": 654,
            "internalName": "EquipmentCape22",
            "displayName": new GameText("Bladed_Rucksack")
        }),
        new SlabItemBase(655, <SlabItemModel>{
            "order": 655,
            "internalName": "EquipmentKeychain0",
            "displayName": new GameText("Simple_Key_Chain")
        }),
        new SlabItemBase(656, <SlabItemModel>{
            "order": 656,
            "internalName": "EquipmentKeychain1",
            "displayName": new GameText("Leafy_Chain")
        }),
        new SlabItemBase(657, <SlabItemModel>{
            "order": 657,
            "internalName": "EquipmentKeychain2",
            "displayName": new GameText("Red_Sneaker_Chain")
        }),
        new SlabItemBase(658, <SlabItemModel>{
            "order": 658,
            "internalName": "EquipmentKeychain3",
            "displayName": new GameText("Wartooth_Chain")
        }),
        new SlabItemBase(659, <SlabItemModel>{
            "order": 659,
            "internalName": "EquipmentKeychain4",
            "displayName": new GameText("8_Ball_Chain")
        }),
        new SlabItemBase(660, <SlabItemModel>{
            "order": 660,
            "internalName": "EquipmentKeychain5",
            "displayName": new GameText("Piggy_Chain")
        }),
        new SlabItemBase(661, <SlabItemModel>{
            "order": 661,
            "internalName": "EquipmentKeychain6",
            "displayName": new GameText("Dumbphone_Chain")
        }),
        new SlabItemBase(662, <SlabItemModel>{
            "order": 662,
            "internalName": "EquipmentKeychain7",
            "displayName": new GameText("Horn_Chain")
        }),
        new SlabItemBase(663, <SlabItemModel>{
            "order": 663,
            "internalName": "EquipmentKeychain8",
            "displayName": new GameText("Rustic_Key_Chain")
        }),
        new SlabItemBase(664, <SlabItemModel>{
            "order": 664,
            "internalName": "EquipmentKeychain9",
            "displayName": new GameText("Taco_Chain")
        }),
        new SlabItemBase(665, <SlabItemModel>{
            "order": 665,
            "internalName": "EquipmentKeychain10",
            "displayName": new GameText("Cactus_Chain")
        }),
        new SlabItemBase(666, <SlabItemModel>{
            "order": 666,
            "internalName": "EquipmentKeychain11",
            "displayName": new GameText("Relic_Chain")
        }),
        new SlabItemBase(667, <SlabItemModel>{
            "order": 667,
            "internalName": "EquipmentKeychain12",
            "displayName": new GameText("Balloon_Dog_Chain")
        }),
        new SlabItemBase(668, <SlabItemModel>{
            "order": 668,
            "internalName": "EquipmentKeychain13",
            "displayName": new GameText("Frozen_Tart_Chain")
        }),
        new SlabItemBase(669, <SlabItemModel>{
            "order": 669,
            "internalName": "EquipmentKeychain14",
            "displayName": new GameText("Whatamelon_Chain")
        }),
        new SlabItemBase(670, <SlabItemModel>{
            "order": 670,
            "internalName": "EquipmentKeychain15",
            "displayName": new GameText("9_Ball_Chain")
        }),
        new SlabItemBase(671, <SlabItemModel>{
            "order": 671,
            "internalName": "EquipmentKeychain16",
            "displayName": new GameText("Pincer_Hand_Chain")
        }),
        new SlabItemBase(672, <SlabItemModel>{
            "order": 672,
            "internalName": "EquipmentKeychain17",
            "displayName": new GameText("Gilded_Key_Chain")
        }),
        new SlabItemBase(673, <SlabItemModel>{
            "order": 673,
            "internalName": "EquipmentKeychain18",
            "displayName": new GameText("Sushi_Chain")
        }),
        new SlabItemBase(674, <SlabItemModel>{
            "order": 674,
            "internalName": "EquipmentKeychain19",
            "displayName": new GameText("Time_Candy_Chain")
        }),
        new SlabItemBase(675, <SlabItemModel>{
            "order": 675,
            "internalName": "EquipmentKeychain20",
            "displayName": new GameText("Star_Blobulyte|Galaxy_Chain")
        }),
        new SlabItemBase(676, <SlabItemModel>{
            "order": 676,
            "internalName": "EquipmentKeychain21",
            "displayName": new GameText("Mmm_Donut_Chain")
        }),
        new SlabItemBase(677, <SlabItemModel>{
            "order": 677,
            "internalName": "EquipmentKeychain22",
            "displayName": new GameText("Negative_7_Chain")
        }),
        new SlabItemBase(678, <SlabItemModel>{
            "order": 678,
            "internalName": "EquipmentKeychain23",
            "displayName": new GameText("Diamond_Honker|Chain")
        }),
        new SlabItemBase(679, <SlabItemModel>{
            "order": 679,
            "internalName": "EquipmentKeychain24",
            "displayName": new GameText("BobGoldPickle|Chain")
        }),
        new SlabItemBase(680, <SlabItemModel>{
            "order": 680,
            "internalName": "EquipmentKeychain25",
            "displayName": new GameText("Eye_Owe_Ess_Chain")
        }),
        new SlabItemBase(681, <SlabItemModel>{
            "order": 681,
            "internalName": "EquipmentKeychain26",
            "displayName": new GameText("Key_to_Desert|Chain")
        }),
        new SlabItemBase(682, <SlabItemModel>{
            "order": 682,
            "internalName": "EquipmentKeychain27",
            "displayName": new GameText("Key_to_Mountains|Chain")
        }),
        new SlabItemBase(683, <SlabItemModel>{
            "order": 683,
            "internalName": "EquipmentKeychain28",
            "displayName": new GameText("Key_to_Purgatory|Chain")
        }),
        new SlabItemBase(684, <SlabItemModel>{
            "order": 684,
            "internalName": "EquipmentKeychain29",
            "displayName": new GameText("Spiritlord_Horn|Chain")
        }),
        new SlabItemBase(685, <SlabItemModel>{
            "order": 685,
            "internalName": "Trophy1",
            "displayName": new GameText("King_of_Food")
        }),
        new SlabItemBase(686, <SlabItemModel>{
            "order": 686,
            "internalName": "Trophy2",
            "displayName": new GameText("Lucky_Lad")
        }),
        new SlabItemBase(687, <SlabItemModel>{
            "order": 687,
            "internalName": "Trophy3",
            "displayName": new GameText("Club_Member")
        }),
        new SlabItemBase(688, <SlabItemModel>{
            "order": 688,
            "internalName": "Trophy5",
            "displayName": new GameText("Dice_Dynamo")
        }),
        new SlabItemBase(689, <SlabItemModel>{
            "order": 689,
            "internalName": "Trophy6",
            "displayName": new GameText("Blunder_Hero")
        }),
        new SlabItemBase(690, <SlabItemModel>{
            "order": 690,
            "internalName": "Trophy7",
            "displayName": new GameText("Original_Gamer")
        }),
        new SlabItemBase(691, <SlabItemModel>{
            "order": 691,
            "internalName": "Trophy8",
            "displayName": new GameText("Trailblazer")
        }),
        new SlabItemBase(692, <SlabItemModel>{
            "order": 692,
            "internalName": "Trophy9",
            "displayName": new GameText("Ultra_Unboxer")
        }),
        new SlabItemBase(693, <SlabItemModel>{
            "order": 693,
            "internalName": "Trophy10",
            "displayName": new GameText("Critter_Baron")
        }),
        new SlabItemBase(694, <SlabItemModel>{
            "order": 694,
            "internalName": "Trophy11",
            "displayName": new GameText("YumYum_Sheriff")
        }),
        new SlabItemBase(695, <SlabItemModel>{
            "order": 695,
            "internalName": "Trophy12",
            "displayName": new GameText("Megalodon")
        }),
        new SlabItemBase(696, <SlabItemModel>{
            "order": 696,
            "internalName": "Trophy13",
            "displayName": new GameText("Club_Maestro")
        }),
        new SlabItemBase(697, <SlabItemModel>{
            "order": 697,
            "internalName": "Trophy14",
            "displayName": new GameText("Beach_Bro")
        }),
        new SlabItemBase(698, <SlabItemModel>{
            "order": 698,
            "internalName": "Trophy15",
            "displayName": new GameText("Frost_Prince")
        }),
        new SlabItemBase(699, <SlabItemModel>{
            "order": 699,
            "internalName": "Trophy16",
            "displayName": new GameText("Idle_Skiller")
        }),
        new SlabItemBase(700, <SlabItemModel>{
            "order": 700,
            "internalName": "Trophy17",
            "displayName": new GameText("One_of_the|Divine")
        }),
        new SlabItemBase(701, <SlabItemModel>{
            "order": 701,
            "internalName": "Trophy18",
            "displayName": new GameText("Master_of_Nothing")
        }),
        new SlabItemBase(702, <SlabItemModel>{
            "order": 702,
            "internalName": "Trophy19",
            "displayName": new GameText("Nebula_Royal")
        }),
        new SlabItemBase(703, <SlabItemModel>{
            "order": 703,
            "internalName": "Trophy20",
            "displayName": new GameText("Luckier_Lad")
        }),
        new SlabItemBase(704, <SlabItemModel>{
            "order": 704,
            "internalName": "Trophy21",
            "displayName": new GameText("Baller")
        }),
        new SlabItemBase(705, <SlabItemModel>{
            "order": 705,
            "internalName": "Trophy22",
            "displayName": new GameText("Gladiator")
        }),
        new SlabItemBase(706, <SlabItemModel>{
            "order": 706,
            "internalName": "Trophy23",
            "displayName": new GameText("Heroic_Spirit")
        }),
        new SlabItemBase(707, <SlabItemModel>{
            "order": 707,
            "internalName": "Trophy24",
            "displayName": new GameText("Nine_Dart_Finish")
        }),
        new SlabItemBase(708, <SlabItemModel>{
            "order": 708,
            "internalName": "Trophy25",
            "displayName": new GameText("Luckiest_Lad")
        }),
        new SlabItemBase(709, <SlabItemModel>{
            "order": 709,
            "internalName": "EquipmentNametag1",
            "displayName": new GameText("Riftwalker|Nametag")
        }),
        new SlabItemBase(710, <SlabItemModel>{
            "order": 710,
            "internalName": "EquipmentNametag3",
            "displayName": new GameText("Balling_Nametag")
        }),
        new SlabItemBase(711, <SlabItemModel>{
            "order": 711,
            "internalName": "EquipmentNametag4",
            "displayName": new GameText("Vman_Nametag")
        }),
        new SlabItemBase(712, <SlabItemModel>{
            "order": 712,
            "internalName": "EquipmentNametag5",
            "displayName": new GameText("Spring_Flowers|Nametag")
        }),
        new SlabItemBase(713, <SlabItemModel>{
            "order": 713,
            "internalName": "EquipmentNametag6b",
            "displayName": new GameText("Trash_Tuna|Nametag")
        }),
        new SlabItemBase(714, <SlabItemModel>{
            "order": 714,
            "internalName": "EquipmentNametag7",
            "displayName": new GameText("Island_Adventurer|Nametag")
        }),
        new SlabItemBase(715, <SlabItemModel>{
            "order": 715,
            "internalName": "EquipmentNametag8",
            "displayName": new GameText("Summer_Shovel|Nametag")
        }),
        new SlabItemBase(716, <SlabItemModel>{
            "order": 716,
            "internalName": "EquipmentNametag9",
            "displayName": new GameText("Falloween|Nametag")
        }),
        new SlabItemBase(717, <SlabItemModel>{
            "order": 717,
            "internalName": "EquipmentNametag10",
            "displayName": new GameText("3rd_Anniversary|IdleOn_Nametag")
        }),
        new SlabItemBase(718, <SlabItemModel>{
            "order": 718,
            "internalName": "EquipmentNametag11",
            "displayName": new GameText("Nightshade|Nametag")
        }),
        new SlabItemBase(719, <SlabItemModel>{
            "order": 719,
            "internalName": "EquipmentNametag12",
            "displayName": new GameText("Megafeather|Nametag")
        }),
        new SlabItemBase(720, <SlabItemModel>{
            "order": 720,
            "internalName": "EquipmentNametag13",
            "displayName": new GameText("Timeless|Nametag")
        }),
        new SlabItemBase(721, <SlabItemModel>{
            "order": 721,
            "internalName": "EquipmentNametag14",
            "displayName": new GameText("Snowflake|Nametag")
        }),
        new SlabItemBase(722, <SlabItemModel>{
            "order": 722,
            "internalName": "EquipmentNametag15",
            "displayName": new GameText("Frostyman|Nametag")
        }),
        new SlabItemBase(723, <SlabItemModel>{
            "order": 723,
            "internalName": "EquipmentNametag16",
            "displayName": new GameText("Lovely_Day|Nametag")
        }),
        new SlabItemBase(724, <SlabItemModel>{
            "order": 724,
            "internalName": "EquipmentNametag17",
            "displayName": new GameText("Spectacular_4th|Year_Nametag")
        }),
        new SlabItemBase(725, <SlabItemModel>{
            "order": 725,
            "internalName": "EquipmentNametag18",
            "displayName": new GameText("4th_Anniversary|IdleOn_Nametag")
        }),
        new SlabItemBase(726, <SlabItemModel>{
            "order": 726,
            "internalName": "EquipmentNametag19",
            "displayName": new GameText("Aethermoon|Nametag")
        }),
        new SlabItemBase(727, <SlabItemModel>{
            "order": 727,
            "internalName": "EquipmentNametag20",
            "displayName": new GameText("Deadbones|Nametag")
        }),
        new SlabItemBase(728, <SlabItemModel>{
            "order": 728,
            "internalName": "EquipmentNametag21",
            "displayName": new GameText("Treasure|Nametag")
        }),
        new SlabItemBase(729, <SlabItemModel>{
            "order": 729,
            "internalName": "EquipmentNametag22",
            "displayName": new GameText("Tome_Apprentice|Nametag")
        }),
        new SlabItemBase(730, <SlabItemModel>{
            "order": 730,
            "internalName": "EquipmentNametag23",
            "displayName": new GameText("Tome_Journeyman|Nametag")
        }),
        new SlabItemBase(731, <SlabItemModel>{
            "order": 731,
            "internalName": "EquipmentNametag24",
            "displayName": new GameText("Tome_Expert|Nametag")
        }),
        new SlabItemBase(732, <SlabItemModel>{
            "order": 732,
            "internalName": "EquipmentNametag25",
            "displayName": new GameText("Tome_Elite|Nametag")
        }),
        new SlabItemBase(733, <SlabItemModel>{
            "order": 733,
            "internalName": "EquipmentNametag26",
            "displayName": new GameText("Tome_Pro|Nametag")
        }),
        new SlabItemBase(734, <SlabItemModel>{
            "order": 734,
            "internalName": "EquipmentNametag27",
            "displayName": new GameText("Tome_Master|Nametag")
        }),
        new SlabItemBase(735, <SlabItemModel>{
            "order": 735,
            "internalName": "EquipmentNametag28",
            "displayName": new GameText("Tome_Legend|Nametag")
        }),
        new SlabItemBase(736, <SlabItemModel>{
            "order": 736,
            "internalName": "EquipmentNametag29",
            "displayName": new GameText("Reliquarium|Nametag")
        }),
        new SlabItemBase(737, <SlabItemModel>{
            "order": 737,
            "internalName": "EquipmentNametag30",
            "displayName": new GameText("Cropfall|Nametag")
        }),
        new SlabItemBase(738, <SlabItemModel>{
            "order": 738,
            "internalName": "EquipmentNametag31",
            "displayName": new GameText("Gingerbread|Nametag")
        }),
        new SlabItemBase(739, <SlabItemModel>{
            "order": 739,
            "internalName": "EquipmentNametag32",
            "displayName": new GameText("Sweet_Chocolate|Nametag")
        }),
        new SlabItemBase(740, <SlabItemModel>{
            "order": 740,
            "internalName": "EquipmentNametag33",
            "displayName": new GameText("Pot_of_Gold|Nametag")
        }),
        new SlabItemBase(741, <SlabItemModel>{
            "order": 741,
            "internalName": "EquipmentNametag34",
            "displayName": new GameText("Emerald|Nametag")
        }),
        new SlabItemBase(742, <SlabItemModel>{
            "order": 742,
            "internalName": "EquipmentNametag35",
            "displayName": new GameText("5th_Anniversary|IdleOn_Nametag")
        }),
        new SlabItemBase(743, <SlabItemModel>{
            "order": 743,
            "internalName": "EquipmentNametag36",
            "displayName": new GameText("Wonderful_5th|Year_Nametag")
        }),
        new SlabItemBase(744, <SlabItemModel>{
            "order": 744,
            "internalName": "EquipmentNametag37",
            "displayName": new GameText("Grand_Egg|Nametag")
        }),
        new SlabItemBase(745, <SlabItemModel>{
            "order": 745,
            "internalName": "EquipmentNametag41",
            "displayName": new GameText("All_That_Glitters|Nametag")
        }),
        new SlabItemBase(746, <SlabItemModel>{
            "order": 746,
            "internalName": "EquipmentNametag42",
            "displayName": new GameText("Singed|Nametag")
        }),
        new SlabItemBase(747, <SlabItemModel>{
            "order": 747,
            "internalName": "EquipmentGown1",
            "displayName": new GameText("Cobalt_Robe")
        }),
        new SlabItemBase(748, <SlabItemModel>{
            "order": 748,
            "internalName": "EquipmentGown2",
            "displayName": new GameText("Abyssal_Robe")
        }),
        new SlabItemBase(749, <SlabItemModel>{
            "order": 749,
            "internalName": "EquipmentGown3",
            "displayName": new GameText("Evergreen_Robe")
        }),
        new SlabItemBase(750, <SlabItemModel>{
            "order": 750,
            "internalName": "EquipmentGown4",
            "displayName": new GameText("Silkshard_Robe")
        }),
        new SlabItemBase(751, <SlabItemModel>{
            "order": 751,
            "internalName": "EquipmentGown5",
            "displayName": new GameText("Corsair_Uniform")
        }),
        new SlabItemBase(752, <SlabItemModel>{
            "order": 752,
            "internalName": "EquipmentGown6",
            "displayName": new GameText("Bulwark_Armor")
        }),
        new SlabItemBase(753, <SlabItemModel>{
            "order": 753,
            "internalName": "EquipmentGown7",
            "displayName": new GameText("Time_Traveler|Outfit")
        }),
        new SlabItemBase(754, <SlabItemModel>{
            "order": 754,
            "internalName": "EquipmentGown8",
            "displayName": new GameText("Arctic_Furcoat")
        }),
        new SlabItemBase(755, <SlabItemModel>{
            "order": 755,
            "internalName": "EquipmentTools1",
            "displayName": new GameText("Junk_Pickaxe")
        }),
        new SlabItemBase(756, <SlabItemModel>{
            "order": 756,
            "internalName": "EquipmentTools2",
            "displayName": new GameText("Copper_Pickaxe")
        }),
        new SlabItemBase(757, <SlabItemModel>{
            "order": 757,
            "internalName": "EquipmentTools3",
            "displayName": new GameText("Iron_Pickaxe")
        }),
        new SlabItemBase(758, <SlabItemModel>{
            "order": 758,
            "internalName": "EquipmentTools5",
            "displayName": new GameText("Gold_Pickaxe")
        }),
        new SlabItemBase(759, <SlabItemModel>{
            "order": 759,
            "internalName": "EquipmentTools6",
            "displayName": new GameText("Platinum_Pickaxe")
        }),
        new SlabItemBase(760, <SlabItemModel>{
            "order": 760,
            "internalName": "EquipmentTools7",
            "displayName": new GameText("Dementia_Pickaxe")
        }),
        new SlabItemBase(761, <SlabItemModel>{
            "order": 761,
            "internalName": "EquipmentTools11",
            "displayName": new GameText("Void_Imperium_Pik")
        }),
        new SlabItemBase(762, <SlabItemModel>{
            "order": 762,
            "internalName": "EquipmentTools8",
            "displayName": new GameText("Lustre_Pickaxe")
        }),
        new SlabItemBase(763, <SlabItemModel>{
            "order": 763,
            "internalName": "EquipmentTools12",
            "displayName": new GameText("Starfire_Pickaxe")
        }),
        new SlabItemBase(764, <SlabItemModel>{
            "order": 764,
            "internalName": "EquipmentTools9",
            "displayName": new GameText("Dreadlo_Pickolo")
        }),
        new SlabItemBase(765, <SlabItemModel>{
            "order": 765,
            "internalName": "EquipmentTools14",
            "displayName": new GameText("Marbiglass|Pickaxe")
        }),
        new SlabItemBase(766, <SlabItemModel>{
            "order": 766,
            "internalName": "EquipmentTools15",
            "displayName": new GameText("Destroyer_of_the|Mollo_Gomme")
        }),
        new SlabItemBase(767, <SlabItemModel>{
            "order": 767,
            "internalName": "EquipmentTools10",
            "displayName": new GameText("Poopy_Pickaxe")
        }),
        new SlabItemBase(768, <SlabItemModel>{
            "order": 768,
            "internalName": "EquipmentTools13",
            "displayName": new GameText("Skewered_Snek")
        }),
        new SlabItemBase(769, <SlabItemModel>{
            "order": 769,
            "internalName": "EquipmentTools16",
            "displayName": new GameText("Prehistoric|Pickaxe")
        }),
        new SlabItemBase(770, <SlabItemModel>{
            "order": 770,
            "internalName": "EquipmentToolsHatchet0",
            "displayName": new GameText("Old_Hatchet")
        }),
        new SlabItemBase(771, <SlabItemModel>{
            "order": 771,
            "internalName": "EquipmentToolsHatchet3",
            "displayName": new GameText("Copper_Chopper")
        }),
        new SlabItemBase(772, <SlabItemModel>{
            "order": 772,
            "internalName": "EquipmentToolsHatchet1",
            "displayName": new GameText("Iron_Hatchet")
        }),
        new SlabItemBase(773, <SlabItemModel>{
            "order": 773,
            "internalName": "EquipmentToolsHatchet2b",
            "displayName": new GameText("Stinky_Axe")
        }),
        new SlabItemBase(774, <SlabItemModel>{
            "order": 774,
            "internalName": "EquipmentToolsHatchet2",
            "displayName": new GameText("Golden_Axe")
        }),
        new SlabItemBase(775, <SlabItemModel>{
            "order": 775,
            "internalName": "EquipmentToolsHatchet4",
            "displayName": new GameText("Plat_Hatchet")
        }),
        new SlabItemBase(776, <SlabItemModel>{
            "order": 776,
            "internalName": "EquipmentToolsHatchet5",
            "displayName": new GameText("Dementia_Dicer")
        }),
        new SlabItemBase(777, <SlabItemModel>{
            "order": 777,
            "internalName": "EquipmentToolsHatchet7",
            "displayName": new GameText("Void_Imperium_Axe")
        }),
        new SlabItemBase(778, <SlabItemModel>{
            "order": 778,
            "internalName": "EquipmentToolsHatchet6",
            "displayName": new GameText("Lustre_Logger")
        }),
        new SlabItemBase(779, <SlabItemModel>{
            "order": 779,
            "internalName": "EquipmentToolsHatchet8",
            "displayName": new GameText("Starfire_Hatchet")
        }),
        new SlabItemBase(780, <SlabItemModel>{
            "order": 780,
            "internalName": "EquipmentToolsHatchet9",
            "displayName": new GameText("Dreadlo_Hatchet")
        }),
        new SlabItemBase(781, <SlabItemModel>{
            "order": 781,
            "internalName": "EquipmentToolsHatchet12",
            "displayName": new GameText("Marbiglass|Hatchet")
        }),
        new SlabItemBase(782, <SlabItemModel>{
            "order": 782,
            "internalName": "EquipmentToolsHatchet10",
            "displayName": new GameText("Annihilator_of|the_Yggdrasil")
        }),
        new SlabItemBase(783, <SlabItemModel>{
            "order": 783,
            "internalName": "EquipmentToolsHatchet11",
            "displayName": new GameText("Grumbie_the|Hatchet_Hammer")
        }),
        new SlabItemBase(784, <SlabItemModel>{
            "order": 784,
            "internalName": "EquipmentToolsHatchet13",
            "displayName": new GameText("Prehistoric|Choppah")
        }),
        new SlabItemBase(785, <SlabItemModel>{
            "order": 785,
            "internalName": "FishingRod2",
            "displayName": new GameText("Copper_Fish_Rod")
        }),
        new SlabItemBase(786, <SlabItemModel>{
            "order": 786,
            "internalName": "FishingRod3",
            "displayName": new GameText("Iron_Fishing_Rod")
        }),
        new SlabItemBase(787, <SlabItemModel>{
            "order": 787,
            "internalName": "FishingRod4",
            "displayName": new GameText("Gold_Fishing_Rod")
        }),
        new SlabItemBase(788, <SlabItemModel>{
            "order": 788,
            "internalName": "FishingRod5",
            "displayName": new GameText("Plat_Fishing_Rod")
        }),
        new SlabItemBase(789, <SlabItemModel>{
            "order": 789,
            "internalName": "FishingRod6",
            "displayName": new GameText("Dementia_Rod|for_Fishing")
        }),
        new SlabItemBase(790, <SlabItemModel>{
            "order": 790,
            "internalName": "FishingRod7",
            "displayName": new GameText("Void_Imperium_Rod")
        }),
        new SlabItemBase(791, <SlabItemModel>{
            "order": 791,
            "internalName": "FishingRod8",
            "displayName": new GameText("Lustre_Rod")
        }),
        new SlabItemBase(792, <SlabItemModel>{
            "order": 792,
            "internalName": "FishingRod9",
            "displayName": new GameText("Starfire_Rod")
        }),
        new SlabItemBase(793, <SlabItemModel>{
            "order": 793,
            "internalName": "FishingRod10",
            "displayName": new GameText("Dreadlo_Rod")
        }),
        new SlabItemBase(794, <SlabItemModel>{
            "order": 794,
            "internalName": "FishingRod11",
            "displayName": new GameText("Marbiglass_Rod")
        }),
        new SlabItemBase(795, <SlabItemModel>{
            "order": 795,
            "internalName": "FishingRod12",
            "displayName": new GameText("Angler_of_the|Iliunne")
        }),
        new SlabItemBase(796, <SlabItemModel>{
            "order": 796,
            "internalName": "FishingRod13",
            "displayName": new GameText("Prehistoric|Rod")
        }),
        new SlabItemBase(797, <SlabItemModel>{
            "order": 797,
            "internalName": "CatchingNet2",
            "displayName": new GameText("Copper_Netted_Net")
        }),
        new SlabItemBase(798, <SlabItemModel>{
            "order": 798,
            "internalName": "CatchingNet3",
            "displayName": new GameText("Reinforced_Net")
        }),
        new SlabItemBase(799, <SlabItemModel>{
            "order": 799,
            "internalName": "CatchingNet4",
            "displayName": new GameText("Golden_Net")
        }),
        new SlabItemBase(800, <SlabItemModel>{
            "order": 800,
            "internalName": "CatchingNet5",
            "displayName": new GameText("Platinet")
        }),
        new SlabItemBase(801, <SlabItemModel>{
            "order": 801,
            "internalName": "CatchingNet6",
            "displayName": new GameText("Dementia_Net")
        }),
        new SlabItemBase(802, <SlabItemModel>{
            "order": 802,
            "internalName": "CatchingNet7",
            "displayName": new GameText("Void_Imperium_Net")
        }),
        new SlabItemBase(803, <SlabItemModel>{
            "order": 803,
            "internalName": "CatchingNet8",
            "displayName": new GameText("Lustre_Netting")
        }),
        new SlabItemBase(804, <SlabItemModel>{
            "order": 804,
            "internalName": "CatchingNet9",
            "displayName": new GameText("Starfire_Trim|Netting")
        }),
        new SlabItemBase(805, <SlabItemModel>{
            "order": 805,
            "internalName": "CatchingNet10",
            "displayName": new GameText("Dreadlo_Matted|Netting")
        }),
        new SlabItemBase(806, <SlabItemModel>{
            "order": 806,
            "internalName": "CatchingNet11",
            "displayName": new GameText("Marbiglass|Netting")
        }),
        new SlabItemBase(807, <SlabItemModel>{
            "order": 807,
            "internalName": "CatchingNet12",
            "displayName": new GameText("Wrangler_of_the|Qoxzul")
        }),
        new SlabItemBase(808, <SlabItemModel>{
            "order": 808,
            "internalName": "CatchingNet13",
            "displayName": new GameText("Prehistoric|Netting")
        }),
        new SlabItemBase(809, <SlabItemModel>{
            "order": 809,
            "internalName": "TrapBoxSet1",
            "displayName": new GameText("Cardboard_Traps")
        }),
        new SlabItemBase(810, <SlabItemModel>{
            "order": 810,
            "internalName": "TrapBoxSet2",
            "displayName": new GameText("Silkskin_Traps")
        }),
        new SlabItemBase(811, <SlabItemModel>{
            "order": 811,
            "internalName": "TrapBoxSet3",
            "displayName": new GameText("Wooden_Traps")
        }),
        new SlabItemBase(812, <SlabItemModel>{
            "order": 812,
            "internalName": "TrapBoxSet4",
            "displayName": new GameText("Natural_Traps")
        }),
        new SlabItemBase(813, <SlabItemModel>{
            "order": 813,
            "internalName": "TrapBoxSet5",
            "displayName": new GameText("Steel_Traps")
        }),
        new SlabItemBase(814, <SlabItemModel>{
            "order": 814,
            "internalName": "TrapBoxSet6",
            "displayName": new GameText("Meaty_Traps")
        }),
        new SlabItemBase(815, <SlabItemModel>{
            "order": 815,
            "internalName": "TrapBoxSet7",
            "displayName": new GameText("Royal_Traps")
        }),
        new SlabItemBase(816, <SlabItemModel>{
            "order": 816,
            "internalName": "TrapBoxSet8",
            "displayName": new GameText("Egalitarian_Traps")
        }),
        new SlabItemBase(817, <SlabItemModel>{
            "order": 817,
            "internalName": "TrapBoxSet9",
            "displayName": new GameText("Forbidden_Traps")
        }),
        new SlabItemBase(818, <SlabItemModel>{
            "order": 818,
            "internalName": "TrapBoxSet10",
            "displayName": new GameText("Containment_of|the_Zrgyios")
        }),
        new SlabItemBase(819, <SlabItemModel>{
            "order": 819,
            "internalName": "TrapBoxSet11",
            "displayName": new GameText("Prehistoric|Traps")
        }),
        new SlabItemBase(820, <SlabItemModel>{
            "order": 820,
            "internalName": "WorshipSkull1",
            "displayName": new GameText("Wax_Skull")
        }),
        new SlabItemBase(821, <SlabItemModel>{
            "order": 821,
            "internalName": "WorshipSkull2",
            "displayName": new GameText("Ceramic_Skull")
        }),
        new SlabItemBase(822, <SlabItemModel>{
            "order": 822,
            "internalName": "WorshipSkull3",
            "displayName": new GameText("Horned_Skull")
        }),
        new SlabItemBase(823, <SlabItemModel>{
            "order": 823,
            "internalName": "WorshipSkull4",
            "displayName": new GameText("Prickle_Skull")
        }),
        new SlabItemBase(824, <SlabItemModel>{
            "order": 824,
            "internalName": "WorshipSkull5",
            "displayName": new GameText("Manifested_Skull")
        }),
        new SlabItemBase(825, <SlabItemModel>{
            "order": 825,
            "internalName": "WorshipSkull6",
            "displayName": new GameText("Glauss_Skull")
        }),
        new SlabItemBase(826, <SlabItemModel>{
            "order": 826,
            "internalName": "WorshipSkull7",
            "displayName": new GameText("Luciferian_Skull")
        }),
        new SlabItemBase(827, <SlabItemModel>{
            "order": 827,
            "internalName": "WorshipSkull8",
            "displayName": new GameText("Slush_Skull")
        }),
        new SlabItemBase(828, <SlabItemModel>{
            "order": 828,
            "internalName": "WorshipSkull9",
            "displayName": new GameText("Dreadnaught_Skull")
        }),
        new SlabItemBase(829, <SlabItemModel>{
            "order": 829,
            "internalName": "WorshipSkull10",
            "displayName": new GameText("Cultist_Skull")
        }),
        new SlabItemBase(830, <SlabItemModel>{
            "order": 830,
            "internalName": "WorshipSkull11",
            "displayName": new GameText("Crystal_Skull_of|Esquire_Vnoze")
        }),
        new SlabItemBase(831, <SlabItemModel>{
            "order": 831,
            "internalName": "WorshipSkull12",
            "displayName": new GameText("Prehistoric|Skull")
        }),
        new SlabItemBase(832, <SlabItemModel>{
            "order": 832,
            "internalName": "DNAgun0",
            "displayName": new GameText("Sappy_DNA_Splicer")
        }),
        new SlabItemBase(833, <SlabItemModel>{
            "order": 833,
            "internalName": "DNAgun1",
            "displayName": new GameText("Bolstered_DNA|Splicer")
        }),
        new SlabItemBase(834, <SlabItemModel>{
            "order": 834,
            "internalName": "DNAgun2",
            "displayName": new GameText("Double_Barreled|DNA_Splicer")
        }),
        new SlabItemBase(835, <SlabItemModel>{
            "order": 835,
            "internalName": "DNAgun3",
            "displayName": new GameText("Ergonomic_DNA|Splicer")
        }),
        new SlabItemBase(836, <SlabItemModel>{
            "order": 836,
            "internalName": "FoodHealth1",
            "displayName": new GameText("Nomwich")
        }),
        new SlabItemBase(837, <SlabItemModel>{
            "order": 837,
            "internalName": "FoodHealth3",
            "displayName": new GameText("Hot_Dog")
        }),
        new SlabItemBase(838, <SlabItemModel>{
            "order": 838,
            "internalName": "FoodHealth2",
            "displayName": new GameText("Cheezy_Pizza")
        }),
        new SlabItemBase(839, <SlabItemModel>{
            "order": 839,
            "internalName": "Peanut",
            "displayName": new GameText("Peanut")
        }),
        new SlabItemBase(840, <SlabItemModel>{
            "order": 840,
            "internalName": "FoodHealth5",
            "displayName": new GameText("Cranberry_Jam")
        }),
        new SlabItemBase(841, <SlabItemModel>{
            "order": 841,
            "internalName": "FoodEvent8",
            "displayName": new GameText("Milk_Choco")
        }),
        new SlabItemBase(842, <SlabItemModel>{
            "order": 842,
            "internalName": "Meatloaf",
            "displayName": new GameText("Magic_Meatloaf")
        }),
        new SlabItemBase(843, <SlabItemModel>{
            "order": 843,
            "internalName": "FoodHealth4",
            "displayName": new GameText("Saucy_Weiner")
        }),
        new SlabItemBase(844, <SlabItemModel>{
            "order": 844,
            "internalName": "FoodHealth6",
            "displayName": new GameText("Kebab_Sticks")
        }),
        new SlabItemBase(845, <SlabItemModel>{
            "order": 845,
            "internalName": "FoodHealth7",
            "displayName": new GameText("Meat_Pie")
        }),
        new SlabItemBase(846, <SlabItemModel>{
            "order": 846,
            "internalName": "FoodHealth10",
            "displayName": new GameText("Mountain_Bread")
        }),
        new SlabItemBase(847, <SlabItemModel>{
            "order": 847,
            "internalName": "FoodHealth9",
            "displayName": new GameText("Yeti_Ham")
        }),
        new SlabItemBase(848, <SlabItemModel>{
            "order": 848,
            "internalName": "FoodHealth11",
            "displayName": new GameText("Sheepie_Dairy")
        }),
        new SlabItemBase(849, <SlabItemModel>{
            "order": 849,
            "internalName": "FoodHealth13",
            "displayName": new GameText("Cupcake")
        }),
        new SlabItemBase(850, <SlabItemModel>{
            "order": 850,
            "internalName": "FoodHealth12",
            "displayName": new GameText("Spicy_Space_Ribs")
        }),
        new SlabItemBase(851, <SlabItemModel>{
            "order": 851,
            "internalName": "FoodHealth14",
            "displayName": new GameText("Lemon_Slice")
        }),
        new SlabItemBase(852, <SlabItemModel>{
            "order": 852,
            "internalName": "FoodHealth15",
            "displayName": new GameText("Grilled_Cheese|Nomwich")
        }),
        new SlabItemBase(853, <SlabItemModel>{
            "order": 853,
            "internalName": "FoodHealth16",
            "displayName": new GameText("Raw_Nigiri")
        }),
        new SlabItemBase(854, <SlabItemModel>{
            "order": 854,
            "internalName": "FoodHealth17",
            "displayName": new GameText("Dumpling")
        }),
        new SlabItemBase(855, <SlabItemModel>{
            "order": 855,
            "internalName": "FoodHealth18",
            "displayName": new GameText("Saltwater_Taffy")
        }),
        new SlabItemBase(856, <SlabItemModel>{
            "order": 856,
            "internalName": "FoodHealth19",
            "displayName": new GameText("Sugar_Cookie")
        }),
        new SlabItemBase(857, <SlabItemModel>{
            "order": 857,
            "internalName": "FoodPotOr1",
            "displayName": new GameText("Small_Strength|Potion")
        }),
        new SlabItemBase(858, <SlabItemModel>{
            "order": 858,
            "internalName": "FoodPotOr2",
            "displayName": new GameText("Average_Strength|Potion")
        }),
        new SlabItemBase(859, <SlabItemModel>{
            "order": 859,
            "internalName": "FoodPotOr3",
            "displayName": new GameText("Decent_Strength|Potion")
        }),
        new SlabItemBase(860, <SlabItemModel>{
            "order": 860,
            "internalName": "FoodPotOr4",
            "displayName": new GameText("Potent_Strength|Potion")
        }),
        new SlabItemBase(861, <SlabItemModel>{
            "order": 861,
            "internalName": "FoodPotRe1",
            "displayName": new GameText("Small_Life|Potion")
        }),
        new SlabItemBase(862, <SlabItemModel>{
            "order": 862,
            "internalName": "FoodPotRe2",
            "displayName": new GameText("Average_Life|Potion")
        }),
        new SlabItemBase(863, <SlabItemModel>{
            "order": 863,
            "internalName": "FoodPotRe3",
            "displayName": new GameText("Decent_Life|Potion")
        }),
        new SlabItemBase(864, <SlabItemModel>{
            "order": 864,
            "internalName": "FoodPotRe4",
            "displayName": new GameText("Potent_Life|Potion")
        }),
        new SlabItemBase(865, <SlabItemModel>{
            "order": 865,
            "internalName": "FoodPotGr1",
            "displayName": new GameText("Small_Speed|Potion")
        }),
        new SlabItemBase(866, <SlabItemModel>{
            "order": 866,
            "internalName": "FoodPotGr2",
            "displayName": new GameText("Average_Speed|Potion")
        }),
        new SlabItemBase(867, <SlabItemModel>{
            "order": 867,
            "internalName": "FoodPotGr3",
            "displayName": new GameText("Decent_Speed|Potion")
        }),
        new SlabItemBase(868, <SlabItemModel>{
            "order": 868,
            "internalName": "FoodPotGr4",
            "displayName": new GameText("Potent_Speed|Potion")
        }),
        new SlabItemBase(869, <SlabItemModel>{
            "order": 869,
            "internalName": "FoodEvent7",
            "displayName": new GameText("Minto_Choco")
        }),
        new SlabItemBase(870, <SlabItemModel>{
            "order": 870,
            "internalName": "FoodPotMana1",
            "displayName": new GameText("Small_Mana|Potion")
        }),
        new SlabItemBase(871, <SlabItemModel>{
            "order": 871,
            "internalName": "FoodPotMana2",
            "displayName": new GameText("Average_Mana|Potion")
        }),
        new SlabItemBase(872, <SlabItemModel>{
            "order": 872,
            "internalName": "FoodPotMana3",
            "displayName": new GameText("Decent_Mana|Potion")
        }),
        new SlabItemBase(873, <SlabItemModel>{
            "order": 873,
            "internalName": "FoodPotMana4",
            "displayName": new GameText("Potent_Mana|Potion")
        }),
        new SlabItemBase(874, <SlabItemModel>{
            "order": 874,
            "internalName": "FoodPotYe1",
            "displayName": new GameText("Small_EXP|Potion")
        }),
        new SlabItemBase(875, <SlabItemModel>{
            "order": 875,
            "internalName": "FoodPotYe2",
            "displayName": new GameText("Average_EXP|Potion")
        }),
        new SlabItemBase(876, <SlabItemModel>{
            "order": 876,
            "internalName": "FoodPotYe3",
            "displayName": new GameText("Decent_EXP|Potion")
        }),
        new SlabItemBase(877, <SlabItemModel>{
            "order": 877,
            "internalName": "FoodPotYe4",
            "displayName": new GameText("Potent_EXP|Potion")
        }),
        new SlabItemBase(878, <SlabItemModel>{
            "order": 878,
            "internalName": "FoodPotYe5",
            "displayName": new GameText("Quotient_EXP|Potion")
        }),
        new SlabItemBase(879, <SlabItemModel>{
            "order": 879,
            "internalName": "FoodEvent6",
            "displayName": new GameText("Lemony_Choco")
        }),
        new SlabItemBase(880, <SlabItemModel>{
            "order": 880,
            "internalName": "Pearl3",
            "displayName": new GameText("Shiny_Pearl")
        }),
        new SlabItemBase(881, <SlabItemModel>{
            "order": 881,
            "internalName": "FoodMining1",
            "displayName": new GameText("Icing_Ironbite")
        }),
        new SlabItemBase(882, <SlabItemModel>{
            "order": 882,
            "internalName": "FoodEvent1",
            "displayName": new GameText("Giftybread_Man")
        }),
        new SlabItemBase(883, <SlabItemModel>{
            "order": 883,
            "internalName": "Pearl2",
            "displayName": new GameText("Stained_Pearl")
        }),
        new SlabItemBase(884, <SlabItemModel>{
            "order": 884,
            "internalName": "FoodChoppin1",
            "displayName": new GameText("Saucy_Logfries")
        }),
        new SlabItemBase(885, <SlabItemModel>{
            "order": 885,
            "internalName": "FoodEvent2",
            "displayName": new GameText("Chogg_Nog")
        }),
        new SlabItemBase(886, <SlabItemModel>{
            "order": 886,
            "internalName": "FoodFish1",
            "displayName": new GameText("Slurpin_Herm")
        }),
        new SlabItemBase(887, <SlabItemModel>{
            "order": 887,
            "internalName": "FoodEvent3",
            "displayName": new GameText("Candy_Canes")
        }),
        new SlabItemBase(888, <SlabItemModel>{
            "order": 888,
            "internalName": "Pearl1",
            "displayName": new GameText("Aqua_Pearl")
        }),
        new SlabItemBase(889, <SlabItemModel>{
            "order": 889,
            "internalName": "FoodCatch1",
            "displayName": new GameText("Buttered_Toasted|Butter")
        }),
        new SlabItemBase(890, <SlabItemModel>{
            "order": 890,
            "internalName": "FoodEvent4",
            "displayName": new GameText("Mistleberries")
        }),
        new SlabItemBase(891, <SlabItemModel>{
            "order": 891,
            "internalName": "FoodTrapping1",
            "displayName": new GameText("Critter_Numnums")
        }),
        new SlabItemBase(892, <SlabItemModel>{
            "order": 892,
            "internalName": "FoodWorship1",
            "displayName": new GameText("Soulble_Gum")
        }),
        new SlabItemBase(893, <SlabItemModel>{
            "order": 893,
            "internalName": "Bullet",
            "displayName": new GameText("Bullet")
        }),
        new SlabItemBase(894, <SlabItemModel>{
            "order": 894,
            "internalName": "BulletB",
            "displayName": new GameText("FMJ_Bullet")
        }),
        new SlabItemBase(895, <SlabItemModel>{
            "order": 895,
            "internalName": "Bullet3",
            "displayName": new GameText("Coldseeker_Bullet")
        }),
        new SlabItemBase(896, <SlabItemModel>{
            "order": 896,
            "internalName": "MidnightCookie",
            "displayName": new GameText("Midnight_Cookie")
        }),
        new SlabItemBase(897, <SlabItemModel>{
            "order": 897,
            "internalName": "FoodEvent5",
            "displayName": new GameText("Cherry_Choco")
        }),
        new SlabItemBase(898, <SlabItemModel>{
            "order": 898,
            "internalName": "PeanutG",
            "displayName": new GameText("Golden_Peanut")
        }),
        new SlabItemBase(899, <SlabItemModel>{
            "order": 899,
            "internalName": "FoodG1",
            "displayName": new GameText("Golden_Jam")
        }),
        new SlabItemBase(900, <SlabItemModel>{
            "order": 900,
            "internalName": "FoodG2",
            "displayName": new GameText("Golden_Kebabs")
        }),
        new SlabItemBase(901, <SlabItemModel>{
            "order": 901,
            "internalName": "FoodG3",
            "displayName": new GameText("Golden_Meat_Pie")
        }),
        new SlabItemBase(902, <SlabItemModel>{
            "order": 902,
            "internalName": "FoodG4",
            "displayName": new GameText("Golden_Nomwich")
        }),
        new SlabItemBase(903, <SlabItemModel>{
            "order": 903,
            "internalName": "FoodG5",
            "displayName": new GameText("Golden_Ham")
        }),
        new SlabItemBase(904, <SlabItemModel>{
            "order": 904,
            "internalName": "FoodG6",
            "displayName": new GameText("Golden_Bread")
        }),
        new SlabItemBase(905, <SlabItemModel>{
            "order": 905,
            "internalName": "FoodG7",
            "displayName": new GameText("Golden_Ribs")
        }),
        new SlabItemBase(906, <SlabItemModel>{
            "order": 906,
            "internalName": "FoodG8",
            "displayName": new GameText("Golden_Cheese")
        }),
        new SlabItemBase(907, <SlabItemModel>{
            "order": 907,
            "internalName": "FoodG9",
            "displayName": new GameText("Golden_Grilled|Cheese_Nomwich")
        }),
        new SlabItemBase(908, <SlabItemModel>{
            "order": 908,
            "internalName": "FoodG10",
            "displayName": new GameText("Golden_Hampter|Gummy_Candy")
        }),
        new SlabItemBase(909, <SlabItemModel>{
            "order": 909,
            "internalName": "FoodG11",
            "displayName": new GameText("Golden_Nigiri")
        }),
        new SlabItemBase(910, <SlabItemModel>{
            "order": 910,
            "internalName": "FoodG12",
            "displayName": new GameText("Golden_Dumpling")
        }),
        new SlabItemBase(911, <SlabItemModel>{
            "order": 911,
            "internalName": "FoodG13",
            "displayName": new GameText("Golden_Cake")
        }),
        new SlabItemBase(912, <SlabItemModel>{
            "order": 912,
            "internalName": "FoodG14",
            "displayName": new GameText("Golden_Saltwater|Taffy")
        }),
        new SlabItemBase(913, <SlabItemModel>{
            "order": 913,
            "internalName": "FoodG15",
            "displayName": new GameText("Golden_Sugar|Cookie")
        }),
        new SlabItemBase(914, <SlabItemModel>{
            "order": 914,
            "internalName": "ButterBar",
            "displayName": new GameText("Butter_Bar")
        }),
        new SlabItemBase(915, <SlabItemModel>{
            "order": 915,
            "internalName": "rtt0",
            "displayName": new GameText("Bottled_Town|Teleport")
        }),
        new SlabItemBase(916, <SlabItemModel>{
            "order": 916,
            "internalName": "ResetFrag",
            "displayName": new GameText("Talent_Point|Reset_Fragment")
        }),
        new SlabItemBase(917, <SlabItemModel>{
            "order": 917,
            "internalName": "ResetCompleted",
            "displayName": new GameText("Talent_Point|Reset_Potion")
        }),
        new SlabItemBase(918, <SlabItemModel>{
            "order": 918,
            "internalName": "ResetCompletedS",
            "displayName": new GameText("Star_Talent|Reset_Potion")
        }),
        new SlabItemBase(919, <SlabItemModel>{
            "order": 919,
            "internalName": "ClassSwap",
            "displayName": new GameText("Sub_Class_Swap|Token")
        }),
        new SlabItemBase(920, <SlabItemModel>{
            "order": 920,
            "internalName": "ClassSwapB",
            "displayName": new GameText("Elite_Class_Swap|Token")
        }),
        new SlabItemBase(921, <SlabItemModel>{
            "order": 921,
            "internalName": "ClassSwapC",
            "displayName": new GameText("Complete_Class|Redo_Token")
        }),
        new SlabItemBase(922, <SlabItemModel>{
            "order": 922,
            "internalName": "ResetBox",
            "displayName": new GameText("Post_Office_Box|Reseto_Magnifico")
        }),
        new SlabItemBase(923, <SlabItemModel>{
            "order": 923,
            "internalName": "Key1",
            "displayName": new GameText("Forest_Villa_Key")
        }),
        new SlabItemBase(924, <SlabItemModel>{
            "order": 924,
            "internalName": "Key2",
            "displayName": new GameText("Efaunt's_Tomb_Key")
        }),
        new SlabItemBase(925, <SlabItemModel>{
            "order": 925,
            "internalName": "Key3",
            "displayName": new GameText("Chizoar's_Cavern|Key")
        }),
        new SlabItemBase(926, <SlabItemModel>{
            "order": 926,
            "internalName": "Key4",
            "displayName": new GameText("Troll's_Enclave|Key")
        }),
        new SlabItemBase(927, <SlabItemModel>{
            "order": 927,
            "internalName": "Key5",
            "displayName": new GameText("Kruk's_Volcano|Key")
        }),
        new SlabItemBase(928, <SlabItemModel>{
            "order": 928,
            "internalName": "TixCol",
            "displayName": new GameText("Colosseum_Ticket")
        }),
        new SlabItemBase(929, <SlabItemModel>{
            "order": 929,
            "internalName": "SilverPen",
            "displayName": new GameText("Silver_Pen")
        }),
        new SlabItemBase(930, <SlabItemModel>{
            "order": 930,
            "internalName": "PremiumGem",
            "displayName": new GameText("Gem")
        }),
        new SlabItemBase(931, <SlabItemModel>{
            "order": 931,
            "internalName": "TalentPoint1",
            "displayName": new GameText("Talent_Point|Tab_1")
        }),
        new SlabItemBase(932, <SlabItemModel>{
            "order": 932,
            "internalName": "TalentPoint2",
            "displayName": new GameText("Talent_Point|Tab_2")
        }),
        new SlabItemBase(933, <SlabItemModel>{
            "order": 933,
            "internalName": "TalentPoint3",
            "displayName": new GameText("Talent_Point|Tab_3")
        }),
        new SlabItemBase(934, <SlabItemModel>{
            "order": 934,
            "internalName": "TalentPoint4",
            "displayName": new GameText("Talent_Point|Tab_4")
        }),
        new SlabItemBase(935, <SlabItemModel>{
            "order": 935,
            "internalName": "TalentPoint5",
            "displayName": new GameText("Talent_Point|Tab_5")
        }),
        new SlabItemBase(936, <SlabItemModel>{
            "order": 936,
            "internalName": "TalentPoint6",
            "displayName": new GameText("Talent_Point|Special_Tab")
        }),
        new SlabItemBase(937, <SlabItemModel>{
            "order": 937,
            "internalName": "Gfoodcoupon",
            "displayName": new GameText("Gold_Food_Coupon")
        }),
        new SlabItemBase(938, <SlabItemModel>{
            "order": 938,
            "internalName": "ItemsCoupon1",
            "displayName": new GameText("Resource_Coupon")
        }),
        new SlabItemBase(939, <SlabItemModel>{
            "order": 939,
            "internalName": "ItemsCoupon2",
            "displayName": new GameText("Really_Really|Resource_Coupon")
        }),
        new SlabItemBase(940, <SlabItemModel>{
            "order": 940,
            "internalName": "ExpBalloon1",
            "displayName": new GameText("Small_Experience|Balloon")
        }),
        new SlabItemBase(941, <SlabItemModel>{
            "order": 941,
            "internalName": "ExpBalloon2",
            "displayName": new GameText("Medium_Experience|Balloon")
        }),
        new SlabItemBase(942, <SlabItemModel>{
            "order": 942,
            "internalName": "ExpBalloon3",
            "displayName": new GameText("Large_Experience|Balloon")
        }),
        new SlabItemBase(943, <SlabItemModel>{
            "order": 943,
            "internalName": "Pearl4",
            "displayName": new GameText("Black_Pearl")
        }),
        new SlabItemBase(944, <SlabItemModel>{
            "order": 944,
            "internalName": "Pearl6",
            "displayName": new GameText("Divinity_Pearl")
        }),
        new SlabItemBase(945, <SlabItemModel>{
            "order": 945,
            "internalName": "Pearl5",
            "displayName": new GameText("Holy_Pearl")
        }),
        new SlabItemBase(946, <SlabItemModel>{
            "order": 946,
            "internalName": "Quest30",
            "displayName": new GameText("Giftmas_Box")
        }),
        new SlabItemBase(947, <SlabItemModel>{
            "order": 947,
            "internalName": "Quest35",
            "displayName": new GameText("Googley_Eyes")
        }),
        new SlabItemBase(948, <SlabItemModel>{
            "order": 948,
            "internalName": "Quest36",
            "displayName": new GameText("Dootjat_Eye")
        }),
        new SlabItemBase(949, <SlabItemModel>{
            "order": 949,
            "internalName": "Quest38",
            "displayName": new GameText("Guild_Giftbox")
        }),
        new SlabItemBase(950, <SlabItemModel>{
            "order": 950,
            "internalName": "Quest39",
            "displayName": new GameText("Lovey_Dovey|Letter")
        }),
        new SlabItemBase(951, <SlabItemModel>{
            "order": 951,
            "internalName": "Quest40",
            "displayName": new GameText("Choco_Box")
        }),
        new SlabItemBase(952, <SlabItemModel>{
            "order": 952,
            "internalName": "Quest42",
            "displayName": new GameText("Egg_Capsule")
        }),
        new SlabItemBase(953, <SlabItemModel>{
            "order": 953,
            "internalName": "Quest43",
            "displayName": new GameText("Gummy_Bunny")
        }),
        new SlabItemBase(954, <SlabItemModel>{
            "order": 954,
            "internalName": "Quest44",
            "displayName": new GameText("Goldegg_Capsule")
        }),
        new SlabItemBase(955, <SlabItemModel>{
            "order": 955,
            "internalName": "Quest49",
            "displayName": new GameText("Summer_Cooler")
        }),
        new SlabItemBase(956, <SlabItemModel>{
            "order": 956,
            "internalName": "Quest50",
            "displayName": new GameText("Beach_Oyster")
        }),
        new SlabItemBase(957, <SlabItemModel>{
            "order": 957,
            "internalName": "Quest70",
            "displayName": new GameText("Phone_Box")
        }),
        new SlabItemBase(958, <SlabItemModel>{
            "order": 958,
            "internalName": "Quest71",
            "displayName": new GameText("Gem_Envelope")
        }),
        new SlabItemBase(959, <SlabItemModel>{
            "order": 959,
            "internalName": "Quest72",
            "displayName": new GameText("Bottled_Wind")
        }),
        new SlabItemBase(960, <SlabItemModel>{
            "order": 960,
            "internalName": "Quest73",
            "displayName": new GameText("Gaming_Fertilizer")
        }),
        new SlabItemBase(961, <SlabItemModel>{
            "order": 961,
            "internalName": "Quest90",
            "displayName": new GameText("Blinding_Lantern")
        }),
        new SlabItemBase(962, <SlabItemModel>{
            "order": 962,
            "internalName": "Quest94",
            "displayName": new GameText("Temple_Torch")
        }),
        new SlabItemBase(963, <SlabItemModel>{
            "order": 963,
            "internalName": "HoleGshape0",
            "displayName": new GameText("Gooey_Triangle")
        }),
        new SlabItemBase(964, <SlabItemModel>{
            "order": 964,
            "internalName": "HoleGshape1",
            "displayName": new GameText("Gooey_Square")
        }),
        new SlabItemBase(965, <SlabItemModel>{
            "order": 965,
            "internalName": "HoleGshape2",
            "displayName": new GameText("Gooey_Pentagon")
        }),
        new SlabItemBase(966, <SlabItemModel>{
            "order": 966,
            "internalName": "HoleGshape3",
            "displayName": new GameText("Gooey_Hexagon")
        }),
        new SlabItemBase(967, <SlabItemModel>{
            "order": 967,
            "internalName": "HoleGshape4",
            "displayName": new GameText("Gooey_Heptagon")
        }),
        new SlabItemBase(968, <SlabItemModel>{
            "order": 968,
            "internalName": "HoleGshape5",
            "displayName": new GameText("Gooey_Nonagon")
        }),
        new SlabItemBase(969, <SlabItemModel>{
            "order": 969,
            "internalName": "HoleGshape6",
            "displayName": new GameText("Quartz_Prismagon")
        }),
        new SlabItemBase(970, <SlabItemModel>{
            "order": 970,
            "internalName": "HoleGshape7",
            "displayName": new GameText("Quartz_Cubigon")
        }),
        new SlabItemBase(971, <SlabItemModel>{
            "order": 971,
            "internalName": "HoleGshape8",
            "displayName": new GameText("Quartz_Pointagon")
        }),
        new SlabItemBase(972, <SlabItemModel>{
            "order": 972,
            "internalName": "HoleGshape9",
            "displayName": new GameText("Quartz_Octergon")
        }),
        new SlabItemBase(973, <SlabItemModel>{
            "order": 973,
            "internalName": "HoleGshape10",
            "displayName": new GameText("Quartz_Nullagon")
        }),
        new SlabItemBase(974, <SlabItemModel>{
            "order": 974,
            "internalName": "HoleGshape11",
            "displayName": new GameText("Quartz_Brillagon")
        }),
        new SlabItemBase(975, <SlabItemModel>{
            "order": 975,
            "internalName": "Quest75",
            "displayName": new GameText("Spring_Baggie")
        }),
        new SlabItemBase(976, <SlabItemModel>{
            "order": 976,
            "internalName": "Quest85",
            "displayName": new GameText("Anniversary_Box")
        }),
        new SlabItemBase(977, <SlabItemModel>{
            "order": 977,
            "internalName": "Quest88",
            "displayName": new GameText("Golden_Oyster")
        }),
        new SlabItemBase(978, <SlabItemModel>{
            "order": 978,
            "internalName": "Quest89",
            "displayName": new GameText("Event_Point")
        }),
        new SlabItemBase(979, <SlabItemModel>{
            "order": 979,
            "internalName": "Quest91",
            "displayName": new GameText("Golden_Gift")
        }),
        new SlabItemBase(980, <SlabItemModel>{
            "order": 980,
            "internalName": "Quest92",
            "displayName": new GameText("Giftmas_Present")
        }),
        new SlabItemBase(981, <SlabItemModel>{
            "order": 981,
            "internalName": "Quest109",
            "displayName": new GameText("Cropfall_Basket")
        }),
        new SlabItemBase(982, <SlabItemModel>{
            "order": 982,
            "internalName": "Quest113",
            "displayName": new GameText("Giftmas_Gift")
        }),
        new SlabItemBase(983, <SlabItemModel>{
            "order": 983,
            "internalName": "Quest117",
            "displayName": new GameText("Edible_Coin")
        }),
        new SlabItemBase(984, <SlabItemModel>{
            "order": 984,
            "internalName": "Quest120",
            "displayName": new GameText("Skeleton_Key")
        }),
        new SlabItemBase(985, <SlabItemModel>{
            "order": 985,
            "internalName": "Quest76",
            "displayName": new GameText("Silver|Pocketwatch")
        }),
        new SlabItemBase(986, <SlabItemModel>{
            "order": 986,
            "internalName": "Quest77",
            "displayName": new GameText("Gold|Pocketwatch")
        }),
        new SlabItemBase(987, <SlabItemModel>{
            "order": 987,
            "internalName": "Quest79",
            "displayName": new GameText("Falloween_Treat")
        }),
        new SlabItemBase(988, <SlabItemModel>{
            "order": 988,
            "internalName": "Quest80",
            "displayName": new GameText("Crop_Transfer|Ticket")
        }),
        new SlabItemBase(989, <SlabItemModel>{
            "order": 989,
            "internalName": "Quest102",
            "displayName": new GameText("Spirit_Offering")
        }),
        new SlabItemBase(990, <SlabItemModel>{
            "order": 990,
            "internalName": "Quest103",
            "displayName": new GameText("Fishbowl")
        }),
        new SlabItemBase(991, <SlabItemModel>{
            "order": 991,
            "internalName": "GemP36",
            "displayName": new GameText("Funny_2hr_Fishy")
        }),
        new SlabItemBase(992, <SlabItemModel>{
            "order": 992,
            "internalName": "GemP30",
            "displayName": new GameText("Sand_of_Time")
        }),
        new SlabItemBase(993, <SlabItemModel>{
            "order": 993,
            "internalName": "Quest81",
            "displayName": new GameText("Compost_Bag")
        }),
        new SlabItemBase(994, <SlabItemModel>{
            "order": 994,
            "internalName": "Quest82",
            "displayName": new GameText("Summoner_Stone")
        }),
        new SlabItemBase(995, <SlabItemModel>{
            "order": 995,
            "internalName": "Quest95",
            "displayName": new GameText("Winter_Candle")
        }),
        new SlabItemBase(996, <SlabItemModel>{
            "order": 996,
            "internalName": "Quest111",
            "displayName": new GameText("Lucky_Candle")
        }),
        new SlabItemBase(997, <SlabItemModel>{
            "order": 997,
            "internalName": "Quest114",
            "displayName": new GameText("Glimmerwick|Candle")
        }),
        new SlabItemBase(998, <SlabItemModel>{
            "order": 998,
            "internalName": "Quest119",
            "displayName": new GameText("Pet_Bonus_Token")
        }),
        new SlabItemBase(999, <SlabItemModel>{
            "order": 999,
            "internalName": "Quest96",
            "displayName": new GameText("Aethermoon")
        }),
        new SlabItemBase(1000, <SlabItemModel>{
            "order": 1000,
            "internalName": "Quest97",
            "displayName": new GameText("Charred_Bone")
        }),
        new SlabItemBase(1001, <SlabItemModel>{
            "order": 1001,
            "internalName": "Quest101",
            "displayName": new GameText("Arcane_Rock")
        }),
        new SlabItemBase(1002, <SlabItemModel>{
            "order": 1002,
            "internalName": "Quest108",
            "displayName": new GameText("Stamina_Battery")
        }),
        new SlabItemBase(1003, <SlabItemModel>{
            "order": 1003,
            "internalName": "Quest115",
            "displayName": new GameText("Half_Finished|Research_Papers")
        }),
        new SlabItemBase(1004, <SlabItemModel>{
            "order": 1004,
            "internalName": "Timecandy1",
            "displayName": new GameText("1_HR_Time_Candy")
        }),
        new SlabItemBase(1005, <SlabItemModel>{
            "order": 1005,
            "internalName": "Timecandy2",
            "displayName": new GameText("2_HR_Time_Candy")
        }),
        new SlabItemBase(1006, <SlabItemModel>{
            "order": 1006,
            "internalName": "Timecandy3",
            "displayName": new GameText("4_HR_Time_Candy")
        }),
        new SlabItemBase(1007, <SlabItemModel>{
            "order": 1007,
            "internalName": "Timecandy4",
            "displayName": new GameText("12_HR_Time_Candy")
        }),
        new SlabItemBase(1008, <SlabItemModel>{
            "order": 1008,
            "internalName": "Timecandy5",
            "displayName": new GameText("24_HR_Time_Candy")
        }),
        new SlabItemBase(1009, <SlabItemModel>{
            "order": 1009,
            "internalName": "Timecandy6",
            "displayName": new GameText("72_HR_Time_Candy")
        }),
        new SlabItemBase(1010, <SlabItemModel>{
            "order": 1010,
            "internalName": "Timecandy7",
            "displayName": new GameText("Steamy_Time_Candy")
        }),
        new SlabItemBase(1011, <SlabItemModel>{
            "order": 1011,
            "internalName": "Timecandy8",
            "displayName": new GameText("Spooky_Time_Candy")
        }),
        new SlabItemBase(1012, <SlabItemModel>{
            "order": 1012,
            "internalName": "Timecandy9",
            "displayName": new GameText("Cosmic_Time_Candy")
        }),
        new SlabItemBase(1013, <SlabItemModel>{
            "order": 1013,
            "internalName": "Timecandy10",
            "displayName": new GameText("Spirit_Time_Candy")
        }),
        new SlabItemBase(1014, <SlabItemModel>{
            "order": 1014,
            "internalName": "StoneWe",
            "displayName": new GameText("Easter_Weapon|Stone")
        }),
        new SlabItemBase(1015, <SlabItemModel>{
            "order": 1015,
            "internalName": "StoneWeb",
            "displayName": new GameText("Summer_Weapon|Stone")
        }),
        new SlabItemBase(1016, <SlabItemModel>{
            "order": 1016,
            "internalName": "StoneW1",
            "displayName": new GameText("Weapon_Upgrade|Stone_I")
        }),
        new SlabItemBase(1017, <SlabItemModel>{
            "order": 1017,
            "internalName": "StoneW2",
            "displayName": new GameText("Weapon_Upgrade|Stone_II")
        }),
        new SlabItemBase(1018, <SlabItemModel>{
            "order": 1018,
            "internalName": "StoneW3",
            "displayName": new GameText("Weapon_Upgrade|Stone_III")
        }),
        new SlabItemBase(1019, <SlabItemModel>{
            "order": 1019,
            "internalName": "StoneW3b",
            "displayName": new GameText("Weapon_Upgrade|Stone_C")
        }),
        new SlabItemBase(1020, <SlabItemModel>{
            "order": 1020,
            "internalName": "StoneW6",
            "displayName": new GameText("Warped_Weapon|Upgrade_Stone")
        }),
        new SlabItemBase(1021, <SlabItemModel>{
            "order": 1021,
            "internalName": "StoneW4",
            "displayName": new GameText("Weapon_Upgrade|Stone_IV")
        }),
        new SlabItemBase(1022, <SlabItemModel>{
            "order": 1022,
            "internalName": "StoneW5",
            "displayName": new GameText("Weapon_Upgrade|Stone_V")
        }),
        new SlabItemBase(1023, <SlabItemModel>{
            "order": 1023,
            "internalName": "StoneW7",
            "displayName": new GameText("Weapon_Upgrade|Stone_SK")
        }),
        new SlabItemBase(1024, <SlabItemModel>{
            "order": 1024,
            "internalName": "StoneW8",
            "displayName": new GameText("Weapon_Upgrade|Stone_VI")
        }),
        new SlabItemBase(1025, <SlabItemModel>{
            "order": 1025,
            "internalName": "StoneW9",
            "displayName": new GameText("Weapon_Upgrade|Stone_VII")
        }),
        new SlabItemBase(1026, <SlabItemModel>{
            "order": 1026,
            "internalName": "StoneAe",
            "displayName": new GameText("Easter_Armor|Stone")
        }),
        new SlabItemBase(1027, <SlabItemModel>{
            "order": 1027,
            "internalName": "StoneAeB",
            "displayName": new GameText("Summer_Armor|Stone")
        }),
        new SlabItemBase(1028, <SlabItemModel>{
            "order": 1028,
            "internalName": "StoneA1",
            "displayName": new GameText("Armor_Upgrade|Stone_I")
        }),
        new SlabItemBase(1029, <SlabItemModel>{
            "order": 1029,
            "internalName": "StoneA1b",
            "displayName": new GameText("Armor_Upgrade|Stone_G")
        }),
        new SlabItemBase(1030, <SlabItemModel>{
            "order": 1030,
            "internalName": "StoneA2",
            "displayName": new GameText("Armor_Upgrade|Stone_II")
        }),
        new SlabItemBase(1031, <SlabItemModel>{
            "order": 1031,
            "internalName": "StoneA2b",
            "displayName": new GameText("Armor_Upgrade|Stone_B")
        }),
        new SlabItemBase(1032, <SlabItemModel>{
            "order": 1032,
            "internalName": "StoneA3",
            "displayName": new GameText("Armor_Upgrade|Stone_III")
        }),
        new SlabItemBase(1033, <SlabItemModel>{
            "order": 1033,
            "internalName": "StoneA3b",
            "displayName": new GameText("Armor_Upgrade|Stone_C")
        }),
        new SlabItemBase(1034, <SlabItemModel>{
            "order": 1034,
            "internalName": "StoneA4",
            "displayName": new GameText("Armor_Upgrade|Stone_IV")
        }),
        new SlabItemBase(1035, <SlabItemModel>{
            "order": 1035,
            "internalName": "StoneA5",
            "displayName": new GameText("Armor_Upgrade|Stone_V")
        }),
        new SlabItemBase(1036, <SlabItemModel>{
            "order": 1036,
            "internalName": "StoneA6",
            "displayName": new GameText("Armor_Upgrade|Stone_SK")
        }),
        new SlabItemBase(1037, <SlabItemModel>{
            "order": 1037,
            "internalName": "StoneA7",
            "displayName": new GameText("Armor_Upgrade|Stone_VI")
        }),
        new SlabItemBase(1038, <SlabItemModel>{
            "order": 1038,
            "internalName": "StoneA8",
            "displayName": new GameText("Armor_Upgrade|Stone_VII")
        }),
        new SlabItemBase(1039, <SlabItemModel>{
            "order": 1039,
            "internalName": "StoneTe",
            "displayName": new GameText("Easter_Tool|Upgrade_Stone")
        }),
        new SlabItemBase(1040, <SlabItemModel>{
            "order": 1040,
            "internalName": "StoneT1",
            "displayName": new GameText("Tool_Upgrade|Stone_I")
        }),
        new SlabItemBase(1041, <SlabItemModel>{
            "order": 1041,
            "internalName": "StoneT1e",
            "displayName": new GameText("Giftmas_Tool|Upgrade_Stone")
        }),
        new SlabItemBase(1042, <SlabItemModel>{
            "order": 1042,
            "internalName": "StoneT1eb",
            "displayName": new GameText("Summer_Tool|Upgrade_Stone")
        }),
        new SlabItemBase(1043, <SlabItemModel>{
            "order": 1043,
            "internalName": "StoneT2",
            "displayName": new GameText("Tool_Upgrade|Stone_II")
        }),
        new SlabItemBase(1044, <SlabItemModel>{
            "order": 1044,
            "internalName": "StoneT3",
            "displayName": new GameText("Tool_Upgrade|Stone_III")
        }),
        new SlabItemBase(1045, <SlabItemModel>{
            "order": 1045,
            "internalName": "StoneT4",
            "displayName": new GameText("Tool_Upgrade|Stone_IV")
        }),
        new SlabItemBase(1046, <SlabItemModel>{
            "order": 1046,
            "internalName": "StoneT5",
            "displayName": new GameText("Tool_Upgrade|Stone_V")
        }),
        new SlabItemBase(1047, <SlabItemModel>{
            "order": 1047,
            "internalName": "StoneT6",
            "displayName": new GameText("Tool_Upgrade|Stone_SK")
        }),
        new SlabItemBase(1048, <SlabItemModel>{
            "order": 1048,
            "internalName": "StoneT7",
            "displayName": new GameText("Tool_Upgrade|Stone_VI")
        }),
        new SlabItemBase(1049, <SlabItemModel>{
            "order": 1049,
            "internalName": "StoneT8",
            "displayName": new GameText("Tool_Upgrade|Stone_VII")
        }),
        new SlabItemBase(1050, <SlabItemModel>{
            "order": 1050,
            "internalName": "StoneHelm1",
            "displayName": new GameText("Helmet_Upgrade|Stone_I")
        }),
        new SlabItemBase(1051, <SlabItemModel>{
            "order": 1051,
            "internalName": "StoneHelm6",
            "displayName": new GameText("Warped_Helmet|Upgrade_Stone")
        }),
        new SlabItemBase(1052, <SlabItemModel>{
            "order": 1052,
            "internalName": "StoneHelm1b",
            "displayName": new GameText("Giftmas_Helmet|Upgrade_Stone")
        }),
        new SlabItemBase(1053, <SlabItemModel>{
            "order": 1053,
            "internalName": "StoneHelm7",
            "displayName": new GameText("Helmet_Upgrade|Stone_SK")
        }),
        new SlabItemBase(1054, <SlabItemModel>{
            "order": 1054,
            "internalName": "StoneZ1",
            "displayName": new GameText("Mystery_Upgrade|Stone_I")
        }),
        new SlabItemBase(1055, <SlabItemModel>{
            "order": 1055,
            "internalName": "StoneZ2",
            "displayName": new GameText("Mystery_Upgrade|Stone_II")
        }),
        new SlabItemBase(1056, <SlabItemModel>{
            "order": 1056,
            "internalName": "StoneZ3",
            "displayName": new GameText("Mystery_Upgrade|Stone_III")
        }),
        new SlabItemBase(1057, <SlabItemModel>{
            "order": 1057,
            "internalName": "StoneZ4",
            "displayName": new GameText("Mystery_Upgrade|Stone_IV")
        }),
        new SlabItemBase(1058, <SlabItemModel>{
            "order": 1058,
            "internalName": "JobApplication",
            "displayName": new GameText("Job_Application")
        }),
        new SlabItemBase(1059, <SlabItemModel>{
            "order": 1059,
            "internalName": "SmithingHammerChisel",
            "displayName": new GameText("Sculpting_Tools")
        }),
        new SlabItemBase(1060, <SlabItemModel>{
            "order": 1060,
            "internalName": "SmithingHammerChisel2",
            "displayName": new GameText("Guilding_Tools")
        }),
        new SlabItemBase(1061, <SlabItemModel>{
            "order": 1061,
            "internalName": "SmithingHammerChisel3",
            "displayName": new GameText("Onyx_Tools")
        }),
        new SlabItemBase(1062, <SlabItemModel>{
            "order": 1062,
            "internalName": "SmithingHammerChisel4",
            "displayName": new GameText("Zenith_Tools")
        }),
        new SlabItemBase(1063, <SlabItemModel>{
            "order": 1063,
            "internalName": "BobJoePickle",
            "displayName": new GameText("BobJoePickle")
        }),
        new SlabItemBase(1064, <SlabItemModel>{
            "order": 1064,
            "internalName": "BallJoePickle",
            "displayName": new GameText("BallJoePickle")
        }),
        new SlabItemBase(1065, <SlabItemModel>{
            "order": 1065,
            "internalName": "BoneJoePickle",
            "displayName": new GameText("BoneJoePickle")
        }),
        new SlabItemBase(1066, <SlabItemModel>{
            "order": 1066,
            "internalName": "Quest1",
            "displayName": new GameText("Mining|Certificate")
        }),
        new SlabItemBase(1067, <SlabItemModel>{
            "order": 1067,
            "internalName": "Crystal1",
            "displayName": new GameText("Desert_Topaz")
        }),
        new SlabItemBase(1068, <SlabItemModel>{
            "order": 1068,
            "internalName": "Crystal2",
            "displayName": new GameText("Glacier_Quartz")
        }),
        new SlabItemBase(1069, <SlabItemModel>{
            "order": 1069,
            "internalName": "Crystal3",
            "displayName": new GameText("Galaxial_Amethyst")
        }),
        new SlabItemBase(1070, <SlabItemModel>{
            "order": 1070,
            "internalName": "Crystal4",
            "displayName": new GameText("Magma_Geode")
        }),
        new SlabItemBase(1071, <SlabItemModel>{
            "order": 1071,
            "internalName": "Crystal5",
            "displayName": new GameText("Spirit_Diamond")
        }),
        new SlabItemBase(1072, <SlabItemModel>{
            "order": 1072,
            "internalName": "PeanutS",
            "displayName": new GameText("Stone_Peanut")
        }),
        new SlabItemBase(1073, <SlabItemModel>{
            "order": 1073,
            "internalName": "Quest3",
            "displayName": new GameText("Ketchup_Bottle")
        }),
        new SlabItemBase(1074, <SlabItemModel>{
            "order": 1074,
            "internalName": "Quest4",
            "displayName": new GameText("Mustard_Bottle")
        }),
        new SlabItemBase(1075, <SlabItemModel>{
            "order": 1075,
            "internalName": "Mayo",
            "displayName": new GameText("Mayonnaise_Bottle")
        }),
        new SlabItemBase(1076, <SlabItemModel>{
            "order": 1076,
            "internalName": "Trash",
            "displayName": new GameText("Broken_Weapon")
        }),
        new SlabItemBase(1077, <SlabItemModel>{
            "order": 1077,
            "internalName": "Trash2",
            "displayName": new GameText("Dried_Paint_Blob")
        }),
        new SlabItemBase(1078, <SlabItemModel>{
            "order": 1078,
            "internalName": "Trash3",
            "displayName": new GameText("Engraved_Bullet")
        }),
        new SlabItemBase(1079, <SlabItemModel>{
            "order": 1079,
            "internalName": "Quest5",
            "displayName": new GameText("Class_Certificate")
        }),
        new SlabItemBase(1080, <SlabItemModel>{
            "order": 1080,
            "internalName": "Quest6",
            "displayName": new GameText("Scouting_Report")
        }),
        new SlabItemBase(1081, <SlabItemModel>{
            "order": 1081,
            "internalName": "Quest7",
            "displayName": new GameText("Strange_Rock")
        }),
        new SlabItemBase(1082, <SlabItemModel>{
            "order": 1082,
            "internalName": "Quest10",
            "displayName": new GameText("Green_Tea")
        }),
        new SlabItemBase(1083, <SlabItemModel>{
            "order": 1083,
            "internalName": "Quest11",
            "displayName": new GameText("Forest_Villas|Flyer_Thingy")
        }),
        new SlabItemBase(1084, <SlabItemModel>{
            "order": 1084,
            "internalName": "Quest12",
            "displayName": new GameText("Wood_Board_Bone")
        }),
        new SlabItemBase(1085, <SlabItemModel>{
            "order": 1085,
            "internalName": "Quest13",
            "displayName": new GameText("Empty_Box")
        }),
        new SlabItemBase(1086, <SlabItemModel>{
            "order": 1086,
            "internalName": "Quest14",
            "displayName": new GameText("Employment|Statistics")
        }),
        new SlabItemBase(1087, <SlabItemModel>{
            "order": 1087,
            "internalName": "Quest15",
            "displayName": new GameText("Red_Frisbee")
        }),
        new SlabItemBase(1088, <SlabItemModel>{
            "order": 1088,
            "internalName": "Quest16",
            "displayName": new GameText("Broken_Mic")
        }),
        new SlabItemBase(1089, <SlabItemModel>{
            "order": 1089,
            "internalName": "Quest18",
            "displayName": new GameText("Loomi's_Room_Key")
        }),
        new SlabItemBase(1090, <SlabItemModel>{
            "order": 1090,
            "internalName": "Quest19",
            "displayName": new GameText("Golden_Dubloon")
        }),
        new SlabItemBase(1091, <SlabItemModel>{
            "order": 1091,
            "internalName": "Quest20",
            "displayName": new GameText("Signed_Arrest|Warrant")
        }),
        new SlabItemBase(1092, <SlabItemModel>{
            "order": 1092,
            "internalName": "Quest21",
            "displayName": new GameText("Time_Thingy")
        }),
        new SlabItemBase(1093, <SlabItemModel>{
            "order": 1093,
            "internalName": "Quest22",
            "displayName": new GameText("Corporatube_Sub")
        }),
        new SlabItemBase(1094, <SlabItemModel>{
            "order": 1094,
            "internalName": "Quest23",
            "displayName": new GameText("Instablab|Follower")
        }),
        new SlabItemBase(1095, <SlabItemModel>{
            "order": 1095,
            "internalName": "Quest24",
            "displayName": new GameText("Cloudsound|Follower")
        }),
        new SlabItemBase(1096, <SlabItemModel>{
            "order": 1096,
            "internalName": "Quest25",
            "displayName": new GameText("Birthday_Card")
        }),
        new SlabItemBase(1097, <SlabItemModel>{
            "order": 1097,
            "internalName": "Quest26",
            "displayName": new GameText("Pre_Crime_Box")
        }),
        new SlabItemBase(1098, <SlabItemModel>{
            "order": 1098,
            "internalName": "Quest27",
            "displayName": new GameText("Bag_o_Nuts")
        }),
        new SlabItemBase(1099, <SlabItemModel>{
            "order": 1099,
            "internalName": "GoldricP1",
            "displayName": new GameText("Casual_Confidante")
        }),
        new SlabItemBase(1100, <SlabItemModel>{
            "order": 1100,
            "internalName": "GoldricP2",
            "displayName": new GameText("Triumphant_Treason")
        }),
        new SlabItemBase(1101, <SlabItemModel>{
            "order": 1101,
            "internalName": "GoldricP3",
            "displayName": new GameText("Claiming_Cashe")
        }),
        new SlabItemBase(1102, <SlabItemModel>{
            "order": 1102,
            "internalName": "Cutter",
            "displayName": new GameText("Bolt_Cutters")
        }),
        new SlabItemBase(1103, <SlabItemModel>{
            "order": 1103,
            "internalName": "Quest32",
            "displayName": new GameText("Monster_Rating")
        }),
        new SlabItemBase(1104, <SlabItemModel>{
            "order": 1104,
            "internalName": "Quest33",
            "displayName": new GameText("Player_Rating|With_Letter_P")
        }),
        new SlabItemBase(1105, <SlabItemModel>{
            "order": 1105,
            "internalName": "Quest34",
            "displayName": new GameText("Player_Rating|With_Letter_S")
        }),
        new SlabItemBase(1106, <SlabItemModel>{
            "order": 1106,
            "internalName": "Quest37",
            "displayName": new GameText("Silver_Antique")
        }),
        new SlabItemBase(1107, <SlabItemModel>{
            "order": 1107,
            "internalName": "Quest41",
            "displayName": new GameText("Flowies")
        }),
        new SlabItemBase(1108, <SlabItemModel>{
            "order": 1108,
            "internalName": "Quest45",
            "displayName": new GameText("Sesame_Seed")
        }),
        new SlabItemBase(1109, <SlabItemModel>{
            "order": 1109,
            "internalName": "Quest46",
            "displayName": new GameText("The_Bobber|Challenge_Scroll")
        }),
        new SlabItemBase(1110, <SlabItemModel>{
            "order": 1110,
            "internalName": "Quest47",
            "displayName": new GameText("Elderly_Peanut")
        }),
        new SlabItemBase(1111, <SlabItemModel>{
            "order": 1111,
            "internalName": "Quest48",
            "displayName": new GameText("Pete_the_Peanut")
        }),
        new SlabItemBase(1112, <SlabItemModel>{
            "order": 1112,
            "internalName": "Quest28",
            "displayName": new GameText("IOU_one_W7|Crystal")
        }),
        new SlabItemBase(1113, <SlabItemModel>{
            "order": 1113,
            "internalName": "Island1",
            "displayName": new GameText("Bottle")
        }),
        new SlabItemBase(1114, <SlabItemModel>{
            "order": 1114,
            "internalName": "Island0",
            "displayName": new GameText("Garbage")
        }),
        new SlabItemBase(1115, <SlabItemModel>{
            "order": 1115,
            "internalName": "Quest86",
            "displayName": new GameText("Basketball")
        }),
        new SlabItemBase(1116, <SlabItemModel>{
            "order": 1116,
            "internalName": "Quest104",
            "displayName": new GameText("Darts")
        }),
        new SlabItemBase(1117, <SlabItemModel>{
            "order": 1117,
            "internalName": "Quest87",
            "displayName": new GameText("Secret_Map")
        }),
        new SlabItemBase(1118, <SlabItemModel>{
            "order": 1118,
            "internalName": "Quest93",
            "displayName": new GameText("Worship_Floppy|Disc")
        }),
        new SlabItemBase(1119, <SlabItemModel>{
            "order": 1119,
            "internalName": "Quest98",
            "displayName": new GameText("Charred_Fragment")
        }),
        new SlabItemBase(1120, <SlabItemModel>{
            "order": 1120,
            "internalName": "Quest100",
            "displayName": new GameText("Aether_Fragment")
        }),
        new SlabItemBase(1121, <SlabItemModel>{
            "order": 1121,
            "internalName": "Quest107",
            "displayName": new GameText("Arcane_Fragment")
        }),
        new SlabItemBase(1122, <SlabItemModel>{
            "order": 1122,
            "internalName": "ClamPearl0",
            "displayName": new GameText("Clam_Pearl")
        }),
        new SlabItemBase(1123, <SlabItemModel>{
            "order": 1123,
            "internalName": "ClamPearl1",
            "displayName": new GameText("Pure_Pearl")
        }),
        new SlabItemBase(1124, <SlabItemModel>{
            "order": 1124,
            "internalName": "Quest51",
            "displayName": new GameText("Skull_Coin")
        }),
        new SlabItemBase(1125, <SlabItemModel>{
            "order": 1125,
            "internalName": "Quest52",
            "displayName": new GameText("Coin")
        }),
        new SlabItemBase(1126, <SlabItemModel>{
            "order": 1126,
            "internalName": "PalmTreeD",
            "displayName": new GameText("Palm_Tree_Log")
        }),
        new SlabItemBase(1127, <SlabItemModel>{
            "order": 1127,
            "internalName": "Quest53",
            "displayName": new GameText("Meat_Cube")
        }),
        new SlabItemBase(1128, <SlabItemModel>{
            "order": 1128,
            "internalName": "Quest54",
            "displayName": new GameText("Sand_Pile")
        }),
        new SlabItemBase(1129, <SlabItemModel>{
            "order": 1129,
            "internalName": "Quest55",
            "displayName": new GameText("Buried_Treasure")
        }),
        new SlabItemBase(1130, <SlabItemModel>{
            "order": 1130,
            "internalName": "Quest56",
            "displayName": new GameText("Dootophone")
        }),
        new SlabItemBase(1131, <SlabItemModel>{
            "order": 1131,
            "internalName": "Quest57",
            "displayName": new GameText("Damaged_Cog")
        }),
        new SlabItemBase(1132, <SlabItemModel>{
            "order": 1132,
            "internalName": "Quest58",
            "displayName": new GameText("Refurbished_Cog")
        }),
        new SlabItemBase(1133, <SlabItemModel>{
            "order": 1133,
            "internalName": "Quest59",
            "displayName": new GameText("Shuvelle's_Vote")
        }),
        new SlabItemBase(1134, <SlabItemModel>{
            "order": 1134,
            "internalName": "Quest60",
            "displayName": new GameText("Yondergreens_Vote")
        }),
        new SlabItemBase(1135, <SlabItemModel>{
            "order": 1135,
            "internalName": "Quest61",
            "displayName": new GameText("Bill_Brr's_Vote")
        }),
        new SlabItemBase(1136, <SlabItemModel>{
            "order": 1136,
            "internalName": "Quest62",
            "displayName": new GameText("Signed_Contract")
        }),
        new SlabItemBase(1137, <SlabItemModel>{
            "order": 1137,
            "internalName": "Quest63",
            "displayName": new GameText("Shovel")
        }),
        new SlabItemBase(1138, <SlabItemModel>{
            "order": 1138,
            "internalName": "Quest64",
            "displayName": new GameText("2021_Giftmas_Box")
        }),
        new SlabItemBase(1139, <SlabItemModel>{
            "order": 1139,
            "internalName": "Quest65",
            "displayName": new GameText("Pile_of|Processor_Chips")
        }),
        new SlabItemBase(1140, <SlabItemModel>{
            "order": 1140,
            "internalName": "Quest66",
            "displayName": new GameText("Strung_Jewels")
        }),
        new SlabItemBase(1141, <SlabItemModel>{
            "order": 1141,
            "internalName": "Quest67",
            "displayName": new GameText("Bottled_World|Town_Teleport")
        }),
        new SlabItemBase(1142, <SlabItemModel>{
            "order": 1142,
            "internalName": "Whetstone",
            "displayName": new GameText("Anvil_Reset|Whetstone")
        }),
        new SlabItemBase(1143, <SlabItemModel>{
            "order": 1143,
            "internalName": "Quest68",
            "displayName": new GameText("Bucket_of_Slush")
        }),
        new SlabItemBase(1144, <SlabItemModel>{
            "order": 1144,
            "internalName": "Quest69",
            "displayName": new GameText("Skull")
        }),
        new SlabItemBase(1145, <SlabItemModel>{
            "order": 1145,
            "internalName": "Quest74",
            "displayName": new GameText("Rift_Tear")
        }),
        new SlabItemBase(1146, <SlabItemModel>{
            "order": 1146,
            "internalName": "Quest78",
            "displayName": new GameText("Equinox_Mirror")
        }),
        new SlabItemBase(1147, <SlabItemModel>{
            "order": 1147,
            "internalName": "Quest106",
            "displayName": new GameText("Urie's_Special|Childhood_Rock")
        }),
        new SlabItemBase(1148, <SlabItemModel>{
            "order": 1148,
            "internalName": "Quest83",
            "displayName": new GameText("Blue_Tome_Pages")
        }),
        new SlabItemBase(1149, <SlabItemModel>{
            "order": 1149,
            "internalName": "Quest84",
            "displayName": new GameText("Red_Tome_Pages")
        }),
        new SlabItemBase(1150, <SlabItemModel>{
            "order": 1150,
            "internalName": "Quest105",
            "displayName": new GameText("Unstable|Reliquarium")
        }),
        new SlabItemBase(1151, <SlabItemModel>{
            "order": 1151,
            "internalName": "CaveGoldPiece",
            "displayName": new GameText("Strange_Gold_Piece")
        }),
        new SlabItemBase(1152, <SlabItemModel>{
            "order": 1152,
            "internalName": "Bone0",
            "displayName": new GameText("Femur")
        }),
        new SlabItemBase(1153, <SlabItemModel>{
            "order": 1153,
            "internalName": "Bone1",
            "displayName": new GameText("Ribcage")
        }),
        new SlabItemBase(1154, <SlabItemModel>{
            "order": 1154,
            "internalName": "Bone2",
            "displayName": new GameText("Cranium")
        }),
        new SlabItemBase(1155, <SlabItemModel>{
            "order": 1155,
            "internalName": "Bone3",
            "displayName": new GameText("Bovinae")
        }),
        new SlabItemBase(1156, <SlabItemModel>{
            "order": 1156,
            "internalName": "Dust0",
            "displayName": new GameText("Stardust")
        }),
        new SlabItemBase(1157, <SlabItemModel>{
            "order": 1157,
            "internalName": "Dust1",
            "displayName": new GameText("Moondust")
        }),
        new SlabItemBase(1158, <SlabItemModel>{
            "order": 1158,
            "internalName": "Dust2",
            "displayName": new GameText("Solardust")
        }),
        new SlabItemBase(1159, <SlabItemModel>{
            "order": 1159,
            "internalName": "Dust3",
            "displayName": new GameText("Cooldust")
        }),
        new SlabItemBase(1160, <SlabItemModel>{
            "order": 1160,
            "internalName": "Dust4",
            "displayName": new GameText("Novadust")
        }),
        new SlabItemBase(1161, <SlabItemModel>{
            "order": 1161,
            "internalName": "Tach0",
            "displayName": new GameText("Singulon")
        }),
        new SlabItemBase(1162, <SlabItemModel>{
            "order": 1162,
            "internalName": "Tach1",
            "displayName": new GameText("Doubulon")
        }),
        new SlabItemBase(1163, <SlabItemModel>{
            "order": 1163,
            "internalName": "Tach2",
            "displayName": new GameText("Verdon")
        }),
        new SlabItemBase(1164, <SlabItemModel>{
            "order": 1164,
            "internalName": "Tach3",
            "displayName": new GameText("Bludon")
        }),
        new SlabItemBase(1165, <SlabItemModel>{
            "order": 1165,
            "internalName": "Tach4",
            "displayName": new GameText("Massivon")
        }),
        new SlabItemBase(1166, <SlabItemModel>{
            "order": 1166,
            "internalName": "Tach5",
            "displayName": new GameText("Aurion")
        }),
        new SlabItemBase(1167, <SlabItemModel>{
            "order": 1167,
            "internalName": "Quest99",
            "displayName": new GameText("Prisma_Bubble")
        }),
        new SlabItemBase(1168, <SlabItemModel>{
            "order": 1168,
            "internalName": "RGshard0",
            "displayName": new GameText("Leafy_Marble")
        }),
        new SlabItemBase(1169, <SlabItemModel>{
            "order": 1169,
            "internalName": "RGshard1",
            "displayName": new GameText("Sandy_Marble")
        }),
        new SlabItemBase(1170, <SlabItemModel>{
            "order": 1170,
            "internalName": "RGshard2",
            "displayName": new GameText("Frosty_Marble")
        }),
        new SlabItemBase(1171, <SlabItemModel>{
            "order": 1171,
            "internalName": "RGshard3",
            "displayName": new GameText("Sparkly_Marble")
        }),
        new SlabItemBase(1172, <SlabItemModel>{
            "order": 1172,
            "internalName": "RGshard4",
            "displayName": new GameText("Toasty_Marble")
        }),
        new SlabItemBase(1173, <SlabItemModel>{
            "order": 1173,
            "internalName": "RGshard5",
            "displayName": new GameText("Wispy_Marble")
        }),
        new SlabItemBase(1174, <SlabItemModel>{
            "order": 1174,
            "internalName": "RGenh",
            "displayName": new GameText("Parchment_of|Enchantment")
        }),
        new SlabItemBase(1175, <SlabItemModel>{
            "order": 1175,
            "internalName": "RGenhB",
            "displayName": new GameText("Parchment_of|Cease_and_Desist")
        }),
        new SlabItemBase(1176, <SlabItemModel>{
            "order": 1176,
            "internalName": "Coral1",
            "displayName": new GameText("Vibrant_Coral")
        }),
        new SlabItemBase(1177, <SlabItemModel>{
            "order": 1177,
            "internalName": "Coral2",
            "displayName": new GameText("Glowing_Coral")
        }),
        new SlabItemBase(1178, <SlabItemModel>{
            "order": 1178,
            "internalName": "Coral3",
            "displayName": new GameText("Char_Coral")
        }),
        new SlabItemBase(1179, <SlabItemModel>{
            "order": 1179,
            "internalName": "Coral4",
            "displayName": new GameText("Neon_Coral")
        }),
        new SlabItemBase(1180, <SlabItemModel>{
            "order": 1180,
            "internalName": "Coral5",
            "displayName": new GameText("Aegean_Coral")
        }),
        new SlabItemBase(1181, <SlabItemModel>{
            "order": 1181,
            "internalName": "Coral6",
            "displayName": new GameText("Gilded_Coral")
        }),
        new SlabItemBase(1182, <SlabItemModel>{
            "order": 1182,
            "internalName": "Coral7",
            "displayName": new GameText("Twisted_Coral")
        }),
        new SlabItemBase(1183, <SlabItemModel>{
            "order": 1183,
            "internalName": "Coral8",
            "displayName": new GameText("Eternal_Coral")
        }),
        new SlabItemBase(1184, <SlabItemModel>{
            "order": 1184,
            "internalName": "Quest110",
            "displayName": new GameText("Zenith_Cluster")
        }),
        new SlabItemBase(1185, <SlabItemModel>{
            "order": 1185,
            "internalName": "Orblet",
            "displayName": new GameText("Orblet")
        }),
        new SlabItemBase(1186, <SlabItemModel>{
            "order": 1186,
            "internalName": "BadgeG1",
            "displayName": new GameText("Blunderhills_NPC|Completion_Token")
        }),
        new SlabItemBase(1187, <SlabItemModel>{
            "order": 1187,
            "internalName": "BadgeG2",
            "displayName": new GameText("Blunder_Skills|Completion_Token")
        }),
        new SlabItemBase(1188, <SlabItemModel>{
            "order": 1188,
            "internalName": "BadgeG3",
            "displayName": new GameText("Blunderhills_Misc|Completion_Token")
        }),
        new SlabItemBase(1189, <SlabItemModel>{
            "order": 1189,
            "internalName": "BadgeD1",
            "displayName": new GameText("Yumyum_Desert_NPC|Completion_Token")
        }),
        new SlabItemBase(1190, <SlabItemModel>{
            "order": 1190,
            "internalName": "BadgeD2",
            "displayName": new GameText("Yumyum_Skills|Completion_Token")
        }),
        new SlabItemBase(1191, <SlabItemModel>{
            "order": 1191,
            "internalName": "BadgeD3",
            "displayName": new GameText("Yumyum_Misc|Completion_Token")
        }),
        new SlabItemBase(1192, <SlabItemModel>{
            "order": 1192,
            "internalName": "NPCtoken1",
            "displayName": new GameText("Easy_Blunderhills|NPC_Token")
        }),
        new SlabItemBase(1193, <SlabItemModel>{
            "order": 1193,
            "internalName": "NPCtoken2",
            "displayName": new GameText("Med_Blunderhills|NPC_Token")
        }),
        new SlabItemBase(1194, <SlabItemModel>{
            "order": 1194,
            "internalName": "NPCtoken3",
            "displayName": new GameText("Hard_Blunderhills|NPC_Token")
        }),
        new SlabItemBase(1195, <SlabItemModel>{
            "order": 1195,
            "internalName": "NPCtoken5",
            "displayName": new GameText("Woodsman_Token")
        }),
        new SlabItemBase(1196, <SlabItemModel>{
            "order": 1196,
            "internalName": "NPCtoken6",
            "displayName": new GameText("Glumlee_Token")
        }),
        new SlabItemBase(1197, <SlabItemModel>{
            "order": 1197,
            "internalName": "NPCtoken4",
            "displayName": new GameText("Stiltzcho_Token")
        }),
        new SlabItemBase(1198, <SlabItemModel>{
            "order": 1198,
            "internalName": "NPCtoken9",
            "displayName": new GameText("Funguy_Token")
        }),
        new SlabItemBase(1199, <SlabItemModel>{
            "order": 1199,
            "internalName": "NPCtoken10",
            "displayName": new GameText("Krunk_Token")
        }),
        new SlabItemBase(1200, <SlabItemModel>{
            "order": 1200,
            "internalName": "NPCtoken11",
            "displayName": new GameText("Tiki_Chief_Token")
        }),
        new SlabItemBase(1201, <SlabItemModel>{
            "order": 1201,
            "internalName": "NPCtoken13",
            "displayName": new GameText("Dog_Bone_Token")
        }),
        new SlabItemBase(1202, <SlabItemModel>{
            "order": 1202,
            "internalName": "NPCtoken7",
            "displayName": new GameText("Papua_Piggea|Token")
        }),
        new SlabItemBase(1203, <SlabItemModel>{
            "order": 1203,
            "internalName": "Quest9",
            "displayName": new GameText("Picnic_Token")
        }),
        new SlabItemBase(1204, <SlabItemModel>{
            "order": 1204,
            "internalName": "NPCtoken15",
            "displayName": new GameText("TP_Pete_Token")
        }),
        new SlabItemBase(1205, <SlabItemModel>{
            "order": 1205,
            "internalName": "NPCtoken12",
            "displayName": new GameText("Sproutinald_Token")
        }),
        new SlabItemBase(1206, <SlabItemModel>{
            "order": 1206,
            "internalName": "NPCtoken14",
            "displayName": new GameText("Dazey_Token")
        }),
        new SlabItemBase(1207, <SlabItemModel>{
            "order": 1207,
            "internalName": "NPCtoken16",
            "displayName": new GameText("Bandit_Bob_Token")
        }),
        new SlabItemBase(1208, <SlabItemModel>{
            "order": 1208,
            "internalName": "NPCtoken17",
            "displayName": new GameText("Snake_Jar_Token")
        }),
        new SlabItemBase(1209, <SlabItemModel>{
            "order": 1209,
            "internalName": "NPCtoken18",
            "displayName": new GameText("Whattso_Token")
        }),
        new SlabItemBase(1210, <SlabItemModel>{
            "order": 1210,
            "internalName": "NPCtoken19",
            "displayName": new GameText("Cowbo_Jones_Token")
        }),
        new SlabItemBase(1211, <SlabItemModel>{
            "order": 1211,
            "internalName": "NPCtoken20",
            "displayName": new GameText("Carpetiem_Token")
        }),
        new SlabItemBase(1212, <SlabItemModel>{
            "order": 1212,
            "internalName": "NPCtoken21",
            "displayName": new GameText("Goldric_Token")
        }),
        new SlabItemBase(1213, <SlabItemModel>{
            "order": 1213,
            "internalName": "NPCtoken27",
            "displayName": new GameText("Cattleprod_Token")
        }),
        new SlabItemBase(1214, <SlabItemModel>{
            "order": 1214,
            "internalName": "NPCtoken22",
            "displayName": new GameText("Fishpaste_Token")
        }),
        new SlabItemBase(1215, <SlabItemModel>{
            "order": 1215,
            "internalName": "NPCtoken24",
            "displayName": new GameText("Loominadi_Token")
        }),
        new SlabItemBase(1216, <SlabItemModel>{
            "order": 1216,
            "internalName": "NPCtoken25",
            "displayName": new GameText("Djonnut_Token")
        }),
        new SlabItemBase(1217, <SlabItemModel>{
            "order": 1217,
            "internalName": "NPCtoken26",
            "displayName": new GameText("Scubidew_Token")
        }),
        new SlabItemBase(1218, <SlabItemModel>{
            "order": 1218,
            "internalName": "NPCtoken23",
            "displayName": new GameText("Wellington_Token")
        }),
        new SlabItemBase(1219, <SlabItemModel>{
            "order": 1219,
            "internalName": "NPCtoken28",
            "displayName": new GameText("Easy_Yumyum_Dez|NPC_Token")
        }),
        new SlabItemBase(1220, <SlabItemModel>{
            "order": 1220,
            "internalName": "NPCtoken29",
            "displayName": new GameText("Med_Yumyum_Dez|NPC_Token")
        }),
        new SlabItemBase(1221, <SlabItemModel>{
            "order": 1221,
            "internalName": "NPCtoken30",
            "displayName": new GameText("Hard_Yumyum_Dez|NPC_Token")
        }),
        new SlabItemBase(1222, <SlabItemModel>{
            "order": 1222,
            "internalName": "NPCtoken31",
            "displayName": new GameText("Lonely_Hunter|Token")
        }),
        new SlabItemBase(1223, <SlabItemModel>{
            "order": 1223,
            "internalName": "NPCtoken32",
            "displayName": new GameText("Hoggi_Token")
        }),
        new SlabItemBase(1224, <SlabItemModel>{
            "order": 1224,
            "internalName": "NPCtoken33",
            "displayName": new GameText("Bellows_Token")
        }),
        new SlabItemBase(1225, <SlabItemModel>{
            "order": 1225,
            "internalName": "NPCtoken34",
            "displayName": new GameText("Snouts_Token")
        }),
        new SlabItemBase(1226, <SlabItemModel>{
            "order": 1226,
            "internalName": "NPCtoken35",
            "displayName": new GameText("Shuvelle_Token")
        }),
        new SlabItemBase(1227, <SlabItemModel>{
            "order": 1227,
            "internalName": "NPCtoken36",
            "displayName": new GameText("Yondergreen_Token")
        }),
        new SlabItemBase(1228, <SlabItemModel>{
            "order": 1228,
            "internalName": "NPCtoken37",
            "displayName": new GameText("Bill_Brr_Token")
        }),
        new SlabItemBase(1229, <SlabItemModel>{
            "order": 1229,
            "internalName": "NPCtoken38",
            "displayName": new GameText("Crystalswine_Token")
        }),
        new SlabItemBase(1230, <SlabItemModel>{
            "order": 1230,
            "internalName": "NPCtoken39",
            "displayName": new GameText("Easy_FB_Tundra|NPC_Token")
        }),
        new SlabItemBase(1231, <SlabItemModel>{
            "order": 1231,
            "internalName": "NPCtoken40",
            "displayName": new GameText("Med_FB_Tundra|NPC_Token")
        }),
        new SlabItemBase(1232, <SlabItemModel>{
            "order": 1232,
            "internalName": "NPCtoken41",
            "displayName": new GameText("Hard_FB_Tundra|NPC_Token")
        }),
        new SlabItemBase(1233, <SlabItemModel>{
            "order": 1233,
            "internalName": "BadgeI1",
            "displayName": new GameText("Tundra_NPC|Completion_Token")
        }),
        new SlabItemBase(1234, <SlabItemModel>{
            "order": 1234,
            "internalName": "BadgeI2",
            "displayName": new GameText("Tundra_Skills|Completion_Token")
        }),
        new SlabItemBase(1235, <SlabItemModel>{
            "order": 1235,
            "internalName": "BadgeI3",
            "displayName": new GameText("Tundra_Misc|Completion_Token")
        }),
        new SlabItemBase(1236, <SlabItemModel>{
            "order": 1236,
            "internalName": "EquipmentStatues1",
            "displayName": new GameText("Power_Statue")
        }),
        new SlabItemBase(1237, <SlabItemModel>{
            "order": 1237,
            "internalName": "EquipmentStatues2",
            "displayName": new GameText("Speed_Statue")
        }),
        new SlabItemBase(1238, <SlabItemModel>{
            "order": 1238,
            "internalName": "EquipmentStatues3",
            "displayName": new GameText("Mining_Statue")
        }),
        new SlabItemBase(1239, <SlabItemModel>{
            "order": 1239,
            "internalName": "EquipmentStatues4",
            "displayName": new GameText("Feasty_Statue")
        }),
        new SlabItemBase(1240, <SlabItemModel>{
            "order": 1240,
            "internalName": "EquipmentStatues5",
            "displayName": new GameText("Health_Statue")
        }),
        new SlabItemBase(1241, <SlabItemModel>{
            "order": 1241,
            "internalName": "EquipmentStatues6",
            "displayName": new GameText("Kachow_Statue")
        }),
        new SlabItemBase(1242, <SlabItemModel>{
            "order": 1242,
            "internalName": "EquipmentStatues7",
            "displayName": new GameText("Lumberbob_Statue")
        }),
        new SlabItemBase(1243, <SlabItemModel>{
            "order": 1243,
            "internalName": "EquipmentStatues8",
            "displayName": new GameText("Thicc_Skin_Statue")
        }),
        new SlabItemBase(1244, <SlabItemModel>{
            "order": 1244,
            "internalName": "EquipmentStatues9",
            "displayName": new GameText("Oceanman_Statue")
        }),
        new SlabItemBase(1245, <SlabItemModel>{
            "order": 1245,
            "internalName": "EquipmentStatues10",
            "displayName": new GameText("Ol_Reliable|Statue")
        }),
        new SlabItemBase(1246, <SlabItemModel>{
            "order": 1246,
            "internalName": "EquipmentStatues11",
            "displayName": new GameText("Exp_Book_Statue")
        }),
        new SlabItemBase(1247, <SlabItemModel>{
            "order": 1247,
            "internalName": "EquipmentStatues12",
            "displayName": new GameText("Anvil_Statue")
        }),
        new SlabItemBase(1248, <SlabItemModel>{
            "order": 1248,
            "internalName": "EquipmentStatues13",
            "displayName": new GameText("Cauldron_Statue")
        }),
        new SlabItemBase(1249, <SlabItemModel>{
            "order": 1249,
            "internalName": "EquipmentStatues14",
            "displayName": new GameText("Beholder_Statue")
        }),
        new SlabItemBase(1250, <SlabItemModel>{
            "order": 1250,
            "internalName": "EquipmentStatues15",
            "displayName": new GameText("Bullseye_Statue")
        }),
        new SlabItemBase(1251, <SlabItemModel>{
            "order": 1251,
            "internalName": "EquipmentStatues16",
            "displayName": new GameText("Box_Statue")
        }),
        new SlabItemBase(1252, <SlabItemModel>{
            "order": 1252,
            "internalName": "EquipmentStatues17",
            "displayName": new GameText("Twosoul_Statue")
        }),
        new SlabItemBase(1253, <SlabItemModel>{
            "order": 1253,
            "internalName": "EquipmentStatues18",
            "displayName": new GameText("EhExPee_Statue")
        }),
        new SlabItemBase(1254, <SlabItemModel>{
            "order": 1254,
            "internalName": "EquipmentStatues19",
            "displayName": new GameText("Seesaw_Statue")
        }),
        new SlabItemBase(1255, <SlabItemModel>{
            "order": 1255,
            "internalName": "EquipmentStatues20",
            "displayName": new GameText("Pecunia_Statue")
        }),
        new SlabItemBase(1256, <SlabItemModel>{
            "order": 1256,
            "internalName": "EquipmentStatues21",
            "displayName": new GameText("Mutton_Statue")
        }),
        new SlabItemBase(1257, <SlabItemModel>{
            "order": 1257,
            "internalName": "EquipmentStatues22",
            "displayName": new GameText("Egg_Statue")
        }),
        new SlabItemBase(1258, <SlabItemModel>{
            "order": 1258,
            "internalName": "EquipmentStatues23",
            "displayName": new GameText("Battleaxe_Statue")
        }),
        new SlabItemBase(1259, <SlabItemModel>{
            "order": 1259,
            "internalName": "EquipmentStatues24",
            "displayName": new GameText("Spiral_Statue")
        }),
        new SlabItemBase(1260, <SlabItemModel>{
            "order": 1260,
            "internalName": "EquipmentStatues25",
            "displayName": new GameText("Boat_Statue")
        }),
        new SlabItemBase(1261, <SlabItemModel>{
            "order": 1261,
            "internalName": "EquipmentStatues26",
            "displayName": new GameText("Compost_Statue")
        }),
        new SlabItemBase(1262, <SlabItemModel>{
            "order": 1262,
            "internalName": "EquipmentStatues27",
            "displayName": new GameText("Stealth_Statue")
        }),
        new SlabItemBase(1263, <SlabItemModel>{
            "order": 1263,
            "internalName": "EquipmentStatues28",
            "displayName": new GameText("Essence_Statue")
        }),
        new SlabItemBase(1264, <SlabItemModel>{
            "order": 1264,
            "internalName": "EquipmentStatues29",
            "displayName": new GameText("Villager|Statue")
        }),
        new SlabItemBase(1265, <SlabItemModel>{
            "order": 1265,
            "internalName": "EquipmentStatues30",
            "displayName": new GameText("Dragon_Warrior|Statue")
        }),
        new SlabItemBase(1266, <SlabItemModel>{
            "order": 1266,
            "internalName": "EquipmentStatues31",
            "displayName": new GameText("Spelunky|Statue")
        }),
        new SlabItemBase(1267, <SlabItemModel>{
            "order": 1267,
            "internalName": "EquipmentStatues32",
            "displayName": new GameText("Reef_Coral|Statue")
        }),
        new SlabItemBase(1268, <SlabItemModel>{
            "order": 1268,
            "internalName": "EquipmentSmithingTabs2",
            "displayName": new GameText("Anvil_Tab_2")
        }),
        new SlabItemBase(1269, <SlabItemModel>{
            "order": 1269,
            "internalName": "EquipmentSmithingTabs3",
            "displayName": new GameText("Anvil_Tab_3")
        }),
        new SlabItemBase(1270, <SlabItemModel>{
            "order": 1270,
            "internalName": "EquipmentSmithingTabs4",
            "displayName": new GameText("Anvil_Tab_4")
        }),
        new SlabItemBase(1271, <SlabItemModel>{
            "order": 1271,
            "internalName": "EquipmentSmithingTabs5",
            "displayName": new GameText("Anvil_Tab_5")
        }),
        new SlabItemBase(1272, <SlabItemModel>{
            "order": 1272,
            "internalName": "EquipmentSmithingTabs6",
            "displayName": new GameText("Anvil_Tab_6")
        }),
        new SlabItemBase(1273, <SlabItemModel>{
            "order": 1273,
            "internalName": "EquipmentSmithingTabs7",
            "displayName": new GameText("Anvil_Tab_7")
        }),
        new SlabItemBase(1274, <SlabItemModel>{
            "order": 1274,
            "internalName": "SmithingRecipes1",
            "displayName": new GameText("Beginner_Recipe")
        }),
        new SlabItemBase(1275, <SlabItemModel>{
            "order": 1275,
            "internalName": "SmithingRecipes2",
            "displayName": new GameText("Novice_Recipe")
        }),
        new SlabItemBase(1276, <SlabItemModel>{
            "order": 1276,
            "internalName": "SmithingRecipes3",
            "displayName": new GameText("Apprentice_Recipe")
        }),
        new SlabItemBase(1277, <SlabItemModel>{
            "order": 1277,
            "internalName": "SmithingRecipes4",
            "displayName": new GameText("Journeyman_Recipe")
        }),
        new SlabItemBase(1278, <SlabItemModel>{
            "order": 1278,
            "internalName": "SmithingRecipes5",
            "displayName": new GameText("Adept_Recipe")
        }),
        new SlabItemBase(1279, <SlabItemModel>{
            "order": 1279,
            "internalName": "SmithingRecipes6",
            "displayName": new GameText("Master_Recipe")
        }),
        new SlabItemBase(1280, <SlabItemModel>{
            "order": 1280,
            "internalName": "SmithingRecipes7",
            "displayName": new GameText("Virtuoso_Recipe")
        }),
        new SlabItemBase(1281, <SlabItemModel>{
            "order": 1281,
            "internalName": "TalentBook1",
            "displayName": new GameText("Special_Talent|Book")
        }),
        new SlabItemBase(1282, <SlabItemModel>{
            "order": 1282,
            "internalName": "TalentBook2",
            "displayName": new GameText("Beginner_Talent|Book")
        }),
        new SlabItemBase(1283, <SlabItemModel>{
            "order": 1283,
            "internalName": "TalentBook3",
            "displayName": new GameText("Warrior_Talent|Book")
        }),
        new SlabItemBase(1284, <SlabItemModel>{
            "order": 1284,
            "internalName": "TalentBook4",
            "displayName": new GameText("Archer_Talent|Book")
        }),
        new SlabItemBase(1285, <SlabItemModel>{
            "order": 1285,
            "internalName": "TalentBook5",
            "displayName": new GameText("Wizard_Talent|Book")
        }),
        new SlabItemBase(1286, <SlabItemModel>{
            "order": 1286,
            "internalName": "MaxCapBagT2",
            "displayName": new GameText("Miniature_Mining|Pouch")
        }),
        new SlabItemBase(1287, <SlabItemModel>{
            "order": 1287,
            "internalName": "MaxCapBag1",
            "displayName": new GameText("Cramped_Mining|Pouch")
        }),
        new SlabItemBase(1288, <SlabItemModel>{
            "order": 1288,
            "internalName": "MaxCapBag2",
            "displayName": new GameText("Small_Mining|Pouch")
        }),
        new SlabItemBase(1289, <SlabItemModel>{
            "order": 1289,
            "internalName": "MaxCapBag3",
            "displayName": new GameText("Average_Mining|Pouch")
        }),
        new SlabItemBase(1290, <SlabItemModel>{
            "order": 1290,
            "internalName": "MaxCapBag4",
            "displayName": new GameText("Sizable_Mining|Pouch")
        }),
        new SlabItemBase(1291, <SlabItemModel>{
            "order": 1291,
            "internalName": "MaxCapBag5",
            "displayName": new GameText("Big_Mining|Pouch")
        }),
        new SlabItemBase(1292, <SlabItemModel>{
            "order": 1292,
            "internalName": "MaxCapBagMi6",
            "displayName": new GameText("Large_Mining|Pouch")
        }),
        new SlabItemBase(1293, <SlabItemModel>{
            "order": 1293,
            "internalName": "MaxCapBagMi7",
            "displayName": new GameText("Massive_Mining|Pouch")
        }),
        new SlabItemBase(1294, <SlabItemModel>{
            "order": 1294,
            "internalName": "MaxCapBagMi8",
            "displayName": new GameText("Volumetric_Mining|Pouch")
        }),
        new SlabItemBase(1295, <SlabItemModel>{
            "order": 1295,
            "internalName": "MaxCapBagMi9",
            "displayName": new GameText("Colossal_Mining|Pouch")
        }),
        new SlabItemBase(1296, <SlabItemModel>{
            "order": 1296,
            "internalName": "MaxCapBagMi10",
            "displayName": new GameText("Gargantuan_Mining|Pouch")
        }),
        new SlabItemBase(1297, <SlabItemModel>{
            "order": 1297,
            "internalName": "MaxCapBagMi11",
            "displayName": new GameText("Herculean_Mining|Pouch")
        }),
        new SlabItemBase(1298, <SlabItemModel>{
            "order": 1298,
            "internalName": "MaxCapBagMi12",
            "displayName": new GameText("Enormous_Mining|Pouch")
        }),
        new SlabItemBase(1299, <SlabItemModel>{
            "order": 1299,
            "internalName": "MaxCapBagT1",
            "displayName": new GameText("Miniature_Choppin|Pouch")
        }),
        new SlabItemBase(1300, <SlabItemModel>{
            "order": 1300,
            "internalName": "MaxCapBag7",
            "displayName": new GameText("Cramped|Choppin_Pouch")
        }),
        new SlabItemBase(1301, <SlabItemModel>{
            "order": 1301,
            "internalName": "MaxCapBag9",
            "displayName": new GameText("Small_Choppin|Pouch")
        }),
        new SlabItemBase(1302, <SlabItemModel>{
            "order": 1302,
            "internalName": "MaxCapBagT3",
            "displayName": new GameText("Average_Choppin|Pouch")
        }),
        new SlabItemBase(1303, <SlabItemModel>{
            "order": 1303,
            "internalName": "MaxCapBagT4",
            "displayName": new GameText("Sizable_Choppin|Pouch")
        }),
        new SlabItemBase(1304, <SlabItemModel>{
            "order": 1304,
            "internalName": "MaxCapBagT5",
            "displayName": new GameText("Big_Choppin|Pouch")
        }),
        new SlabItemBase(1305, <SlabItemModel>{
            "order": 1305,
            "internalName": "MaxCapBagT6",
            "displayName": new GameText("Large_Choppin|Pouch")
        }),
        new SlabItemBase(1306, <SlabItemModel>{
            "order": 1306,
            "internalName": "MaxCapBagT7",
            "displayName": new GameText("Massive_Choppin|Pouch")
        }),
        new SlabItemBase(1307, <SlabItemModel>{
            "order": 1307,
            "internalName": "MaxCapBagT8",
            "displayName": new GameText("Volumetric_Chopping|Pouch")
        }),
        new SlabItemBase(1308, <SlabItemModel>{
            "order": 1308,
            "internalName": "MaxCapBagT9",
            "displayName": new GameText("Colossal_Chopping|Pouch")
        }),
        new SlabItemBase(1309, <SlabItemModel>{
            "order": 1309,
            "internalName": "MaxCapBagT10",
            "displayName": new GameText("Gargantuan_Chopping|Pouch")
        }),
        new SlabItemBase(1310, <SlabItemModel>{
            "order": 1310,
            "internalName": "MaxCapBagT11",
            "displayName": new GameText("Herculean_Chopping|Pouch")
        }),
        new SlabItemBase(1311, <SlabItemModel>{
            "order": 1311,
            "internalName": "MaxCapBagT12",
            "displayName": new GameText("Enormous_Chopping|Pouch")
        }),
        new SlabItemBase(1312, <SlabItemModel>{
            "order": 1312,
            "internalName": "MaxCapBag6",
            "displayName": new GameText("Miniscule_Food|Pouch")
        }),
        new SlabItemBase(1313, <SlabItemModel>{
            "order": 1313,
            "internalName": "MaxCapBag8",
            "displayName": new GameText("Cramped_Food|Pouch")
        }),
        new SlabItemBase(1314, <SlabItemModel>{
            "order": 1314,
            "internalName": "MaxCapBag10",
            "displayName": new GameText("Small_Food|Pouch")
        }),
        new SlabItemBase(1315, <SlabItemModel>{
            "order": 1315,
            "internalName": "MaxCapBagF3",
            "displayName": new GameText("Average_Food|Pouch")
        }),
        new SlabItemBase(1316, <SlabItemModel>{
            "order": 1316,
            "internalName": "MaxCapBagF4",
            "displayName": new GameText("Sizable_Food|Pouch")
        }),
        new SlabItemBase(1317, <SlabItemModel>{
            "order": 1317,
            "internalName": "MaxCapBagF5",
            "displayName": new GameText("Big_Food|Pouch")
        }),
        new SlabItemBase(1318, <SlabItemModel>{
            "order": 1318,
            "internalName": "MaxCapBagF6",
            "displayName": new GameText("Large_Food|Pouch")
        }),
        new SlabItemBase(1319, <SlabItemModel>{
            "order": 1319,
            "internalName": "MaxCapBagF7",
            "displayName": new GameText("Massive_Food|Pouch")
        }),
        new SlabItemBase(1320, <SlabItemModel>{
            "order": 1320,
            "internalName": "MaxCapBagF8",
            "displayName": new GameText("Volumetric_Food|Pouch")
        }),
        new SlabItemBase(1321, <SlabItemModel>{
            "order": 1321,
            "internalName": "MaxCapBagF9",
            "displayName": new GameText("Colossal_Food|Pouch")
        }),
        new SlabItemBase(1322, <SlabItemModel>{
            "order": 1322,
            "internalName": "MaxCapBagF10",
            "displayName": new GameText("Gargantuan_Food|Pouch")
        }),
        new SlabItemBase(1323, <SlabItemModel>{
            "order": 1323,
            "internalName": "MaxCapBagF11",
            "displayName": new GameText("Herculean_Food|Pouch")
        }),
        new SlabItemBase(1324, <SlabItemModel>{
            "order": 1324,
            "internalName": "MaxCapBagF12",
            "displayName": new GameText("Enormous_Food|Pouch")
        }),
        new SlabItemBase(1325, <SlabItemModel>{
            "order": 1325,
            "internalName": "MaxCapBagM1",
            "displayName": new GameText("Mini_Materials|Pouch")
        }),
        new SlabItemBase(1326, <SlabItemModel>{
            "order": 1326,
            "internalName": "MaxCapBagM2",
            "displayName": new GameText("Cramped_Material|Pouch")
        }),
        new SlabItemBase(1327, <SlabItemModel>{
            "order": 1327,
            "internalName": "MaxCapBagM3",
            "displayName": new GameText("Small_Material|Pouch")
        }),
        new SlabItemBase(1328, <SlabItemModel>{
            "order": 1328,
            "internalName": "MaxCapBagM4",
            "displayName": new GameText("Average_Material|Pouch")
        }),
        new SlabItemBase(1329, <SlabItemModel>{
            "order": 1329,
            "internalName": "MaxCapBagM5",
            "displayName": new GameText("Sizable_Materials|Pouch")
        }),
        new SlabItemBase(1330, <SlabItemModel>{
            "order": 1330,
            "internalName": "MaxCapBagM6",
            "displayName": new GameText("Big_Materials|Pouch")
        }),
        new SlabItemBase(1331, <SlabItemModel>{
            "order": 1331,
            "internalName": "MaxCapBagM7",
            "displayName": new GameText("Large_Materials|Pouch")
        }),
        new SlabItemBase(1332, <SlabItemModel>{
            "order": 1332,
            "internalName": "MaxCapBagM8",
            "displayName": new GameText("Massive_Materials|Pouch")
        }),
        new SlabItemBase(1333, <SlabItemModel>{
            "order": 1333,
            "internalName": "MaxCapBagM9",
            "displayName": new GameText("Volumetric_Matty|Pouch")
        }),
        new SlabItemBase(1334, <SlabItemModel>{
            "order": 1334,
            "internalName": "MaxCapBagM10",
            "displayName": new GameText("Colossal_Matty|Pouch")
        }),
        new SlabItemBase(1335, <SlabItemModel>{
            "order": 1335,
            "internalName": "MaxCapBagM11",
            "displayName": new GameText("Gargantuan_Matty|Pouch")
        }),
        new SlabItemBase(1336, <SlabItemModel>{
            "order": 1336,
            "internalName": "MaxCapBagM12",
            "displayName": new GameText("Herculean_Matty|Pouch")
        }),
        new SlabItemBase(1337, <SlabItemModel>{
            "order": 1337,
            "internalName": "MaxCapBagM13",
            "displayName": new GameText("Enormous_Matty|Pouch")
        }),
        new SlabItemBase(1338, <SlabItemModel>{
            "order": 1338,
            "internalName": "MaxCapBagFi1",
            "displayName": new GameText("Cramped_Fish|Pouch")
        }),
        new SlabItemBase(1339, <SlabItemModel>{
            "order": 1339,
            "internalName": "MaxCapBagFi2",
            "displayName": new GameText("Small_Fish|Pouch")
        }),
        new SlabItemBase(1340, <SlabItemModel>{
            "order": 1340,
            "internalName": "MaxCapBagFi3",
            "displayName": new GameText("Average_Fish|Pouch")
        }),
        new SlabItemBase(1341, <SlabItemModel>{
            "order": 1341,
            "internalName": "MaxCapBagFi4",
            "displayName": new GameText("Sizable_Fish|Pouch")
        }),
        new SlabItemBase(1342, <SlabItemModel>{
            "order": 1342,
            "internalName": "MaxCapBagFi5",
            "displayName": new GameText("Big_Fish|Pouch")
        }),
        new SlabItemBase(1343, <SlabItemModel>{
            "order": 1343,
            "internalName": "MaxCapBagFi6",
            "displayName": new GameText("Large_Fish|Pouch")
        }),
        new SlabItemBase(1344, <SlabItemModel>{
            "order": 1344,
            "internalName": "MaxCapBagFi7",
            "displayName": new GameText("Massive_Fish|Pouch")
        }),
        new SlabItemBase(1345, <SlabItemModel>{
            "order": 1345,
            "internalName": "MaxCapBagFi8",
            "displayName": new GameText("Volumetric_Fish|Pouch")
        }),
        new SlabItemBase(1346, <SlabItemModel>{
            "order": 1346,
            "internalName": "MaxCapBagFi9",
            "displayName": new GameText("Colossal_Fish|Pouch")
        }),
        new SlabItemBase(1347, <SlabItemModel>{
            "order": 1347,
            "internalName": "MaxCapBagFi10",
            "displayName": new GameText("Gargantuan_Fish|Pouch")
        }),
        new SlabItemBase(1348, <SlabItemModel>{
            "order": 1348,
            "internalName": "MaxCapBagFi11",
            "displayName": new GameText("Herculean_Fish|Pouch")
        }),
        new SlabItemBase(1349, <SlabItemModel>{
            "order": 1349,
            "internalName": "MaxCapBagFi12",
            "displayName": new GameText("Enormous_Fish|Pouch")
        }),
        new SlabItemBase(1350, <SlabItemModel>{
            "order": 1350,
            "internalName": "MaxCapBagB1",
            "displayName": new GameText("Cramped_Bug|Pouch")
        }),
        new SlabItemBase(1351, <SlabItemModel>{
            "order": 1351,
            "internalName": "MaxCapBagB2",
            "displayName": new GameText("Small_Bug|Pouch")
        }),
        new SlabItemBase(1352, <SlabItemModel>{
            "order": 1352,
            "internalName": "MaxCapBagB3",
            "displayName": new GameText("Average_Bug|Pouch")
        }),
        new SlabItemBase(1353, <SlabItemModel>{
            "order": 1353,
            "internalName": "MaxCapBagB4",
            "displayName": new GameText("Sizable_Bug|Pouch")
        }),
        new SlabItemBase(1354, <SlabItemModel>{
            "order": 1354,
            "internalName": "MaxCapBagB5",
            "displayName": new GameText("Big_Bug|Pouch")
        }),
        new SlabItemBase(1355, <SlabItemModel>{
            "order": 1355,
            "internalName": "MaxCapBagB6",
            "displayName": new GameText("Large_Bug|Pouch")
        }),
        new SlabItemBase(1356, <SlabItemModel>{
            "order": 1356,
            "internalName": "MaxCapBagB7",
            "displayName": new GameText("Massive_Bug|Pouch")
        }),
        new SlabItemBase(1357, <SlabItemModel>{
            "order": 1357,
            "internalName": "MaxCapBagB8",
            "displayName": new GameText("Volumetric_Bug|Pouch")
        }),
        new SlabItemBase(1358, <SlabItemModel>{
            "order": 1358,
            "internalName": "MaxCapBagB9",
            "displayName": new GameText("Colossal_Bug|Pouch")
        }),
        new SlabItemBase(1359, <SlabItemModel>{
            "order": 1359,
            "internalName": "MaxCapBagB10",
            "displayName": new GameText("Gargantuan_Bug|Pouch")
        }),
        new SlabItemBase(1360, <SlabItemModel>{
            "order": 1360,
            "internalName": "MaxCapBagB11",
            "displayName": new GameText("Herculean_Bug|Pouch")
        }),
        new SlabItemBase(1361, <SlabItemModel>{
            "order": 1361,
            "internalName": "MaxCapBagB12",
            "displayName": new GameText("Enormous_Bug|Pouch")
        }),
        new SlabItemBase(1362, <SlabItemModel>{
            "order": 1362,
            "internalName": "MaxCapBagTr1",
            "displayName": new GameText("Small_Critter|Pouch")
        }),
        new SlabItemBase(1363, <SlabItemModel>{
            "order": 1363,
            "internalName": "MaxCapBagTr3",
            "displayName": new GameText("Sizable_Critter|Pouch")
        }),
        new SlabItemBase(1364, <SlabItemModel>{
            "order": 1364,
            "internalName": "MaxCapBagTr4",
            "displayName": new GameText("Big_Critter|Pouch")
        }),
        new SlabItemBase(1365, <SlabItemModel>{
            "order": 1365,
            "internalName": "MaxCapBagTr5",
            "displayName": new GameText("Large_Critter|Pouch")
        }),
        new SlabItemBase(1366, <SlabItemModel>{
            "order": 1366,
            "internalName": "MaxCapBagTr6",
            "displayName": new GameText("Massive_Critter|Pouch")
        }),
        new SlabItemBase(1367, <SlabItemModel>{
            "order": 1367,
            "internalName": "MaxCapBagTr7",
            "displayName": new GameText("Volumetric_Critta|Pouch")
        }),
        new SlabItemBase(1368, <SlabItemModel>{
            "order": 1368,
            "internalName": "MaxCapBagTr8",
            "displayName": new GameText("Colossal_Critta|Pouch")
        }),
        new SlabItemBase(1369, <SlabItemModel>{
            "order": 1369,
            "internalName": "MaxCapBagTr9",
            "displayName": new GameText("Gargantuan_Critta|Pouch")
        }),
        new SlabItemBase(1370, <SlabItemModel>{
            "order": 1370,
            "internalName": "MaxCapBagTr10",
            "displayName": new GameText("Herculean_Critta|Pouch")
        }),
        new SlabItemBase(1371, <SlabItemModel>{
            "order": 1371,
            "internalName": "MaxCapBagTr11",
            "displayName": new GameText("Enormous_Critta|Pouch")
        }),
        new SlabItemBase(1372, <SlabItemModel>{
            "order": 1372,
            "internalName": "MaxCapBagS1",
            "displayName": new GameText("Small_Soul|Pouch")
        }),
        new SlabItemBase(1373, <SlabItemModel>{
            "order": 1373,
            "internalName": "MaxCapBagS3",
            "displayName": new GameText("Sizable_Soul|Pouch")
        }),
        new SlabItemBase(1374, <SlabItemModel>{
            "order": 1374,
            "internalName": "MaxCapBagS4",
            "displayName": new GameText("Big_Soul|Pouch")
        }),
        new SlabItemBase(1375, <SlabItemModel>{
            "order": 1375,
            "internalName": "MaxCapBagS5",
            "displayName": new GameText("Large_Soul|Pouch")
        }),
        new SlabItemBase(1376, <SlabItemModel>{
            "order": 1376,
            "internalName": "MaxCapBagS6",
            "displayName": new GameText("Massive_Soul|Pouch")
        }),
        new SlabItemBase(1377, <SlabItemModel>{
            "order": 1377,
            "internalName": "MaxCapBagS7",
            "displayName": new GameText("Volumetric_Soul|Pouch")
        }),
        new SlabItemBase(1378, <SlabItemModel>{
            "order": 1378,
            "internalName": "MaxCapBagS8",
            "displayName": new GameText("Colossal_Soul|Pouch")
        }),
        new SlabItemBase(1379, <SlabItemModel>{
            "order": 1379,
            "internalName": "MaxCapBagS9",
            "displayName": new GameText("Gargantuan_Soul|Pouch")
        }),
        new SlabItemBase(1380, <SlabItemModel>{
            "order": 1380,
            "internalName": "MaxCapBagS10",
            "displayName": new GameText("Herculean_Soul|Pouch")
        }),
        new SlabItemBase(1381, <SlabItemModel>{
            "order": 1381,
            "internalName": "MaxCapBagS11",
            "displayName": new GameText("Enormous_Soul|Pouch")
        }),
        new SlabItemBase(1382, <SlabItemModel>{
            "order": 1382,
            "internalName": "ObolBronze0",
            "displayName": new GameText("Bronze_STR_Obol")
        }),
        new SlabItemBase(1383, <SlabItemModel>{
            "order": 1383,
            "internalName": "ObolSilver0",
            "displayName": new GameText("Silver_STR_Obol")
        }),
        new SlabItemBase(1384, <SlabItemModel>{
            "order": 1384,
            "internalName": "ObolGold0",
            "displayName": new GameText("Gold_STR_Obol")
        }),
        new SlabItemBase(1385, <SlabItemModel>{
            "order": 1385,
            "internalName": "ObolPlatinum0",
            "displayName": new GameText("Platinum_STR_Obol")
        }),
        new SlabItemBase(1386, <SlabItemModel>{
            "order": 1386,
            "internalName": "ObolPink0",
            "displayName": new GameText("Dementia_STR_Obol")
        }),
        new SlabItemBase(1387, <SlabItemModel>{
            "order": 1387,
            "internalName": "ObolBronze1",
            "displayName": new GameText("Bronze_AGI_Obol")
        }),
        new SlabItemBase(1388, <SlabItemModel>{
            "order": 1388,
            "internalName": "ObolSilver1",
            "displayName": new GameText("Silver_AGI_Obol")
        }),
        new SlabItemBase(1389, <SlabItemModel>{
            "order": 1389,
            "internalName": "ObolGold1",
            "displayName": new GameText("Gold_AGI_Obol")
        }),
        new SlabItemBase(1390, <SlabItemModel>{
            "order": 1390,
            "internalName": "ObolPlatinum1",
            "displayName": new GameText("Platinum_AGI_Obol")
        }),
        new SlabItemBase(1391, <SlabItemModel>{
            "order": 1391,
            "internalName": "ObolPink1",
            "displayName": new GameText("Dementia_AGI_Obol")
        }),
        new SlabItemBase(1392, <SlabItemModel>{
            "order": 1392,
            "internalName": "ObolBronze2",
            "displayName": new GameText("Bronze_WIS_Obol")
        }),
        new SlabItemBase(1393, <SlabItemModel>{
            "order": 1393,
            "internalName": "ObolSilver2",
            "displayName": new GameText("Silver_WIS_Obol")
        }),
        new SlabItemBase(1394, <SlabItemModel>{
            "order": 1394,
            "internalName": "ObolGold2",
            "displayName": new GameText("Gold_WIS_Obol")
        }),
        new SlabItemBase(1395, <SlabItemModel>{
            "order": 1395,
            "internalName": "ObolPlatinum2",
            "displayName": new GameText("Platinum_WIS_Obol")
        }),
        new SlabItemBase(1396, <SlabItemModel>{
            "order": 1396,
            "internalName": "ObolPink2",
            "displayName": new GameText("Dementia_WIS_Obol")
        }),
        new SlabItemBase(1397, <SlabItemModel>{
            "order": 1397,
            "internalName": "ObolBronze3",
            "displayName": new GameText("Bronze_LUK_Obol")
        }),
        new SlabItemBase(1398, <SlabItemModel>{
            "order": 1398,
            "internalName": "ObolSilver3",
            "displayName": new GameText("Silver_LUK_Obol")
        }),
        new SlabItemBase(1399, <SlabItemModel>{
            "order": 1399,
            "internalName": "ObolGold3",
            "displayName": new GameText("Gold_LUK_Obol")
        }),
        new SlabItemBase(1400, <SlabItemModel>{
            "order": 1400,
            "internalName": "ObolPlatinum3",
            "displayName": new GameText("Platinum_LUK_Obol")
        }),
        new SlabItemBase(1401, <SlabItemModel>{
            "order": 1401,
            "internalName": "ObolPink3",
            "displayName": new GameText("Dementia_LUK_Obol")
        }),
        new SlabItemBase(1402, <SlabItemModel>{
            "order": 1402,
            "internalName": "ObolBronzeDamage",
            "displayName": new GameText("Bronze_Obol_of|Puny_Damage")
        }),
        new SlabItemBase(1403, <SlabItemModel>{
            "order": 1403,
            "internalName": "ObolSilverDamage",
            "displayName": new GameText("Silver_Obol_of|Little_Damage")
        }),
        new SlabItemBase(1404, <SlabItemModel>{
            "order": 1404,
            "internalName": "ObolGoldDamage",
            "displayName": new GameText("Golden_Obol_of|Big_Boy_Damage")
        }),
        new SlabItemBase(1405, <SlabItemModel>{
            "order": 1405,
            "internalName": "ObolPlatinumDamage",
            "displayName": new GameText("Platinum_Obol_of|Lethal_Damage")
        }),
        new SlabItemBase(1406, <SlabItemModel>{
            "order": 1406,
            "internalName": "ObolPinkDamage",
            "displayName": new GameText("Dementia_Obol_of|Infinite_Damage")
        }),
        new SlabItemBase(1407, <SlabItemModel>{
            "order": 1407,
            "internalName": "ObolSilverMoney",
            "displayName": new GameText("Silver_Obol_of|Pocket_Change")
        }),
        new SlabItemBase(1408, <SlabItemModel>{
            "order": 1408,
            "internalName": "ObolGoldMoney",
            "displayName": new GameText("Golden_Obol_of|Plentiful_Riches")
        }),
        new SlabItemBase(1409, <SlabItemModel>{
            "order": 1409,
            "internalName": "ObolBronzeMining",
            "displayName": new GameText("Bronze_Obol_of|Small_Swings")
        }),
        new SlabItemBase(1410, <SlabItemModel>{
            "order": 1410,
            "internalName": "ObolSilverMining",
            "displayName": new GameText("Silver_Obol_of|Moderate_Mining")
        }),
        new SlabItemBase(1411, <SlabItemModel>{
            "order": 1411,
            "internalName": "ObolGoldMining",
            "displayName": new GameText("Golden_Obol_of|Diligent_Digging")
        }),
        new SlabItemBase(1412, <SlabItemModel>{
            "order": 1412,
            "internalName": "ObolPlatinumMining",
            "displayName": new GameText("Platinum_Obol_of|Dwarven_Delving")
        }),
        new SlabItemBase(1413, <SlabItemModel>{
            "order": 1413,
            "internalName": "ObolPinkMining",
            "displayName": new GameText("Dementia_Obol_of|Magisterial_Metals")
        }),
        new SlabItemBase(1414, <SlabItemModel>{
            "order": 1414,
            "internalName": "ObolBronzeChoppin",
            "displayName": new GameText("Bronze_Obol_of|Chippin_Chops")
        }),
        new SlabItemBase(1415, <SlabItemModel>{
            "order": 1415,
            "internalName": "ObolSilverChoppin",
            "displayName": new GameText("Silver_Obol_of|Big_Bark")
        }),
        new SlabItemBase(1416, <SlabItemModel>{
            "order": 1416,
            "internalName": "ObolGoldChoppin",
            "displayName": new GameText("Golden_Obol_of|Huge_Hackin")
        }),
        new SlabItemBase(1417, <SlabItemModel>{
            "order": 1417,
            "internalName": "ObolPlatinumChoppin",
            "displayName": new GameText("Platinum_Obol_of|Lumby_Loggo")
        }),
        new SlabItemBase(1418, <SlabItemModel>{
            "order": 1418,
            "internalName": "ObolPinkChoppin",
            "displayName": new GameText("Dementia_Obol_of|WOWOWOWWO")
        }),
        new SlabItemBase(1419, <SlabItemModel>{
            "order": 1419,
            "internalName": "ObolBronzeFishing",
            "displayName": new GameText("Bronze_Obol_of|Finite_Fish")
        }),
        new SlabItemBase(1420, <SlabItemModel>{
            "order": 1420,
            "internalName": "ObolSilverFishing",
            "displayName": new GameText("Silver_Obol_of|Puny_Pikes")
        }),
        new SlabItemBase(1421, <SlabItemModel>{
            "order": 1421,
            "internalName": "ObolGoldFishing",
            "displayName": new GameText("Golden_Obol_of|Crazy_Carp")
        }),
        new SlabItemBase(1422, <SlabItemModel>{
            "order": 1422,
            "internalName": "ObolPlatinumFishing",
            "displayName": new GameText("Platinum_Obol_of|Tremendous_Trout")
        }),
        new SlabItemBase(1423, <SlabItemModel>{
            "order": 1423,
            "internalName": "ObolPinkFishing",
            "displayName": new GameText("Dementia_Obol_of|Monument_Marlins")
        }),
        new SlabItemBase(1424, <SlabItemModel>{
            "order": 1424,
            "internalName": "ObolBronzeCatching",
            "displayName": new GameText("Bronze_Obol_of|Few_Flies")
        }),
        new SlabItemBase(1425, <SlabItemModel>{
            "order": 1425,
            "internalName": "ObolSilverCatching",
            "displayName": new GameText("Silver_Obol_of|Big_Bugs")
        }),
        new SlabItemBase(1426, <SlabItemModel>{
            "order": 1426,
            "internalName": "ObolGoldCatching",
            "displayName": new GameText("Golden_Obol_of|Insane_Insects")
        }),
        new SlabItemBase(1427, <SlabItemModel>{
            "order": 1427,
            "internalName": "ObolPlatinumCatching",
            "displayName": new GameText("Platinum_Obol_of|Ample_Anthropods")
        }),
        new SlabItemBase(1428, <SlabItemModel>{
            "order": 1428,
            "internalName": "ObolPinkCatching",
            "displayName": new GameText("Dementia_Obol_of|Colossal_Crawlies")
        }),
        new SlabItemBase(1429, <SlabItemModel>{
            "order": 1429,
            "internalName": "ObolSilverLuck",
            "displayName": new GameText("Silver_Obol_of|Double_Sixes")
        }),
        new SlabItemBase(1430, <SlabItemModel>{
            "order": 1430,
            "internalName": "ObolGoldLuck",
            "displayName": new GameText("Golden_Obol_of|Triple_Sixes")
        }),
        new SlabItemBase(1431, <SlabItemModel>{
            "order": 1431,
            "internalName": "ObolPlatinumLuck",
            "displayName": new GameText("Platinum_Obol_of|Yahtzee_Sixes")
        }),
        new SlabItemBase(1432, <SlabItemModel>{
            "order": 1432,
            "internalName": "ObolPinkLuck",
            "displayName": new GameText("Dementia_Obol_of|Infinisixes")
        }),
        new SlabItemBase(1433, <SlabItemModel>{
            "order": 1433,
            "internalName": "ObolBronzePop",
            "displayName": new GameText("Bronze_Obol_of|Pop")
        }),
        new SlabItemBase(1434, <SlabItemModel>{
            "order": 1434,
            "internalName": "ObolSilverPop",
            "displayName": new GameText("Silver_Obol_of|Pop_Pop")
        }),
        new SlabItemBase(1435, <SlabItemModel>{
            "order": 1435,
            "internalName": "ObolGoldPop",
            "displayName": new GameText("Golden_Obol_of|Poppity_Pop")
        }),
        new SlabItemBase(1436, <SlabItemModel>{
            "order": 1436,
            "internalName": "ObolPlatinumPop",
            "displayName": new GameText("Platinum_Obol_of|Poppity_Poppy")
        }),
        new SlabItemBase(1437, <SlabItemModel>{
            "order": 1437,
            "internalName": "ObolPinkPop",
            "displayName": new GameText("Dementia_Obol_of|Pop_Pop_Pop_Pop")
        }),
        new SlabItemBase(1438, <SlabItemModel>{
            "order": 1438,
            "internalName": "ObolBronzeKill",
            "displayName": new GameText("Bronze_Obol_of|Multikill")
        }),
        new SlabItemBase(1439, <SlabItemModel>{
            "order": 1439,
            "internalName": "ObolSilverKill",
            "displayName": new GameText("Silver_Obol_of|Megakill")
        }),
        new SlabItemBase(1440, <SlabItemModel>{
            "order": 1440,
            "internalName": "ObolGoldKill",
            "displayName": new GameText("Golden_Obol_of|Ultrakill")
        }),
        new SlabItemBase(1441, <SlabItemModel>{
            "order": 1441,
            "internalName": "ObolPlatinumKill",
            "displayName": new GameText("Platinum_Obol_of|Killimanjaro")
        }),
        new SlabItemBase(1442, <SlabItemModel>{
            "order": 1442,
            "internalName": "ObolPinkKill",
            "displayName": new GameText("Dementia_Obol_of|Killionaire")
        }),
        new SlabItemBase(1443, <SlabItemModel>{
            "order": 1443,
            "internalName": "ObolBronzeEXP",
            "displayName": new GameText("Bronze_Obol_of|Experience")
        }),
        new SlabItemBase(1444, <SlabItemModel>{
            "order": 1444,
            "internalName": "ObolSilverEXP",
            "displayName": new GameText("Silver_Obol_of|Experience")
        }),
        new SlabItemBase(1445, <SlabItemModel>{
            "order": 1445,
            "internalName": "ObolGoldEXP",
            "displayName": new GameText("Golden_Obol_of|Experience")
        }),
        new SlabItemBase(1446, <SlabItemModel>{
            "order": 1446,
            "internalName": "ObolPlatinumEXP",
            "displayName": new GameText("Platinum_Obol_of|Experience")
        }),
        new SlabItemBase(1447, <SlabItemModel>{
            "order": 1447,
            "internalName": "ObolPinkEXP",
            "displayName": new GameText("Dementia_Obol_of|Experience")
        }),
        new SlabItemBase(1448, <SlabItemModel>{
            "order": 1448,
            "internalName": "ObolBronzeCard",
            "displayName": new GameText("Bronze_Obol_of|Cards")
        }),
        new SlabItemBase(1449, <SlabItemModel>{
            "order": 1449,
            "internalName": "ObolSilverCard",
            "displayName": new GameText("Silver_Obol_of|Cards")
        }),
        new SlabItemBase(1450, <SlabItemModel>{
            "order": 1450,
            "internalName": "ObolGoldCard",
            "displayName": new GameText("Golden_Obol_of|Cards")
        }),
        new SlabItemBase(1451, <SlabItemModel>{
            "order": 1451,
            "internalName": "ObolPlatinumCard",
            "displayName": new GameText("Platinum_Obol_of|Cards")
        }),
        new SlabItemBase(1452, <SlabItemModel>{
            "order": 1452,
            "internalName": "ObolPinkCard",
            "displayName": new GameText("Dementia_Obol_of|Cards")
        }),
        new SlabItemBase(1453, <SlabItemModel>{
            "order": 1453,
            "internalName": "ObolBronzeDef",
            "displayName": new GameText("Bronze_Obol_of|Defence")
        }),
        new SlabItemBase(1454, <SlabItemModel>{
            "order": 1454,
            "internalName": "ObolSilverDef",
            "displayName": new GameText("Silver_Obol_of|Defence")
        }),
        new SlabItemBase(1455, <SlabItemModel>{
            "order": 1455,
            "internalName": "ObolGoldDef",
            "displayName": new GameText("Golden_Obol_of|Defence")
        }),
        new SlabItemBase(1456, <SlabItemModel>{
            "order": 1456,
            "internalName": "ObolPlatinumDef",
            "displayName": new GameText("Platinum_Obol_of|Defense_with_an_S")
        }),
        new SlabItemBase(1457, <SlabItemModel>{
            "order": 1457,
            "internalName": "ObolPinkDef",
            "displayName": new GameText("Dementia_Obol_of|Defence")
        }),
        new SlabItemBase(1458, <SlabItemModel>{
            "order": 1458,
            "internalName": "ObolBronzeTrapping",
            "displayName": new GameText("Bronze_Obol_of|Trapping")
        }),
        new SlabItemBase(1459, <SlabItemModel>{
            "order": 1459,
            "internalName": "ObolSilverTrapping",
            "displayName": new GameText("Silver_Obol_of|Trapping")
        }),
        new SlabItemBase(1460, <SlabItemModel>{
            "order": 1460,
            "internalName": "ObolGoldTrapping",
            "displayName": new GameText("Golden_Obol_of|Trapping")
        }),
        new SlabItemBase(1461, <SlabItemModel>{
            "order": 1461,
            "internalName": "ObolPlatinumTrapping",
            "displayName": new GameText("Platinum_Obol_of|Trapping")
        }),
        new SlabItemBase(1462, <SlabItemModel>{
            "order": 1462,
            "internalName": "ObolPinkTrapping",
            "displayName": new GameText("Dementia_Obol_of|Trapping")
        }),
        new SlabItemBase(1463, <SlabItemModel>{
            "order": 1463,
            "internalName": "ObolBronzeCons",
            "displayName": new GameText("Bronze_Obol_of|Construction")
        }),
        new SlabItemBase(1464, <SlabItemModel>{
            "order": 1464,
            "internalName": "ObolSilverCons",
            "displayName": new GameText("Silver_Obol_of|Construction")
        }),
        new SlabItemBase(1465, <SlabItemModel>{
            "order": 1465,
            "internalName": "ObolGoldCons",
            "displayName": new GameText("Golden_Obol_of|Construction")
        }),
        new SlabItemBase(1466, <SlabItemModel>{
            "order": 1466,
            "internalName": "ObolPlatinumCons",
            "displayName": new GameText("Platinum_Obol_of|Construction")
        }),
        new SlabItemBase(1467, <SlabItemModel>{
            "order": 1467,
            "internalName": "ObolPinkCons",
            "displayName": new GameText("Dementia_Obol_of|Construction")
        }),
        new SlabItemBase(1468, <SlabItemModel>{
            "order": 1468,
            "internalName": "ObolBronzeWorship",
            "displayName": new GameText("Bronze_Obol_of|Worship")
        }),
        new SlabItemBase(1469, <SlabItemModel>{
            "order": 1469,
            "internalName": "ObolSilverWorship",
            "displayName": new GameText("Silver_Obol_of|Worship")
        }),
        new SlabItemBase(1470, <SlabItemModel>{
            "order": 1470,
            "internalName": "ObolGoldWorship",
            "displayName": new GameText("Golden_Obol_of|Worship")
        }),
        new SlabItemBase(1471, <SlabItemModel>{
            "order": 1471,
            "internalName": "ObolPlatinumWorship",
            "displayName": new GameText("Platinum_Obol_of|Worship")
        }),
        new SlabItemBase(1472, <SlabItemModel>{
            "order": 1472,
            "internalName": "ObolPinkWorship",
            "displayName": new GameText("Dementia_Obol_of|Worship")
        }),
        new SlabItemBase(1473, <SlabItemModel>{
            "order": 1473,
            "internalName": "ObolFrog",
            "displayName": new GameText("Grumpy_Obol_of|the_Grandfrogger")
        }),
        new SlabItemBase(1474, <SlabItemModel>{
            "order": 1474,
            "internalName": "ObolAmarokA",
            "displayName": new GameText("Granite_Obol_of|Amarok's_Stare")
        }),
        new SlabItemBase(1475, <SlabItemModel>{
            "order": 1475,
            "internalName": "ObolEfauntA",
            "displayName": new GameText("Skeletal_Obol_of|Efaunt's_Gaze")
        }),
        new SlabItemBase(1476, <SlabItemModel>{
            "order": 1476,
            "internalName": "ObolKnight",
            "displayName": new GameText("Vigilant_Obol_of|Ice_Guard")
        }),
        new SlabItemBase(1477, <SlabItemModel>{
            "order": 1477,
            "internalName": "ObolSlush",
            "displayName": new GameText("Slushy_Obol_of|Much_Dilapidation")
        }),
        new SlabItemBase(1478, <SlabItemModel>{
            "order": 1478,
            "internalName": "ObolChizoarA",
            "displayName": new GameText("Frozen_Obol_of|Chizoar's_Rage")
        }),
        new SlabItemBase(1479, <SlabItemModel>{
            "order": 1479,
            "internalName": "ObolTroll",
            "displayName": new GameText("Jagged_Obol_of|Massive_Trolling")
        }),
        new SlabItemBase(1480, <SlabItemModel>{
            "order": 1480,
            "internalName": "ObolLava",
            "displayName": new GameText("Magma_Obol_of|Big_Time_Domeo")
        }),
        new SlabItemBase(1481, <SlabItemModel>{
            "order": 1481,
            "internalName": "ObolKruk",
            "displayName": new GameText("Molten_Obol_of|Dead_Divine")
        }),
        new SlabItemBase(1482, <SlabItemModel>{
            "order": 1482,
            "internalName": "ObolEmp",
            "displayName": new GameText("Gilded_Obol_of|the_Emperor")
        }),
        new SlabItemBase(1483, <SlabItemModel>{
            "order": 1483,
            "internalName": "ObolHyper0",
            "displayName": new GameText("Hyper_Obol_of|Lucky_Rolls")
        }),
        new SlabItemBase(1484, <SlabItemModel>{
            "order": 1484,
            "internalName": "ObolHyper1",
            "displayName": new GameText("Hyper_Obol_of|Stragiwisluk")
        }),
        new SlabItemBase(1485, <SlabItemModel>{
            "order": 1485,
            "internalName": "ObolHyper2",
            "displayName": new GameText("Hyper_Obol_of|Supa_Damagio")
        }),
        new SlabItemBase(1486, <SlabItemModel>{
            "order": 1486,
            "internalName": "ObolHyper3",
            "displayName": new GameText("Hyper_Obol_of|Destruction")
        }),
        new SlabItemBase(1487, <SlabItemModel>{
            "order": 1487,
            "internalName": "ObolHyperB0",
            "displayName": new GameText("Hyper_Obol_of|Rare_Drops")
        }),
        new SlabItemBase(1488, <SlabItemModel>{
            "order": 1488,
            "internalName": "ObolHyperB1",
            "displayName": new GameText("Hyper_Obol_of|All_Statisticals")
        }),
        new SlabItemBase(1489, <SlabItemModel>{
            "order": 1489,
            "internalName": "ObolHyperB2",
            "displayName": new GameText("Hyper_Obol_of|Mega_Damagio")
        }),
        new SlabItemBase(1490, <SlabItemModel>{
            "order": 1490,
            "internalName": "ObolHyperB3",
            "displayName": new GameText("Hyper_Obol_of|Decimation")
        }),
        new SlabItemBase(1491, <SlabItemModel>{
            "order": 1491,
            "internalName": "StampA1",
            "displayName": new GameText("Sword_Stamp")
        }),
        new SlabItemBase(1492, <SlabItemModel>{
            "order": 1492,
            "internalName": "StampA2",
            "displayName": new GameText("Heart_Stamp")
        }),
        new SlabItemBase(1493, <SlabItemModel>{
            "order": 1493,
            "internalName": "StampA3",
            "displayName": new GameText("Mana_Stamp")
        }),
        new SlabItemBase(1494, <SlabItemModel>{
            "order": 1494,
            "internalName": "StampA4",
            "displayName": new GameText("Tomahawk_Stamp")
        }),
        new SlabItemBase(1495, <SlabItemModel>{
            "order": 1495,
            "internalName": "StampA5",
            "displayName": new GameText("Target_Stamp")
        }),
        new SlabItemBase(1496, <SlabItemModel>{
            "order": 1496,
            "internalName": "StampA6",
            "displayName": new GameText("Shield_Stamp")
        }),
        new SlabItemBase(1497, <SlabItemModel>{
            "order": 1497,
            "internalName": "StampA7",
            "displayName": new GameText("Longsword_Stamp")
        }),
        new SlabItemBase(1498, <SlabItemModel>{
            "order": 1498,
            "internalName": "StampA8",
            "displayName": new GameText("Kapow_Stamp")
        }),
        new SlabItemBase(1499, <SlabItemModel>{
            "order": 1499,
            "internalName": "StampA9",
            "displayName": new GameText("Fist_Stamp")
        }),
        new SlabItemBase(1500, <SlabItemModel>{
            "order": 1500,
            "internalName": "StampA10",
            "displayName": new GameText("Battleaxe_Stamp")
        }),
        new SlabItemBase(1501, <SlabItemModel>{
            "order": 1501,
            "internalName": "StampA11",
            "displayName": new GameText("Agile_Stamp")
        }),
        new SlabItemBase(1502, <SlabItemModel>{
            "order": 1502,
            "internalName": "StampA12",
            "displayName": new GameText("Vitality_Stamp")
        }),
        new SlabItemBase(1503, <SlabItemModel>{
            "order": 1503,
            "internalName": "StampA13",
            "displayName": new GameText("Book_Stamp")
        }),
        new SlabItemBase(1504, <SlabItemModel>{
            "order": 1504,
            "internalName": "StampA14",
            "displayName": new GameText("Manamoar_Stamp")
        }),
        new SlabItemBase(1505, <SlabItemModel>{
            "order": 1505,
            "internalName": "StampA15",
            "displayName": new GameText("Clover_Stamp")
        }),
        new SlabItemBase(1506, <SlabItemModel>{
            "order": 1506,
            "internalName": "StampA16",
            "displayName": new GameText("Scimitar_Stamp")
        }),
        new SlabItemBase(1507, <SlabItemModel>{
            "order": 1507,
            "internalName": "StampA17",
            "displayName": new GameText("Bullseye_Stamp")
        }),
        new SlabItemBase(1508, <SlabItemModel>{
            "order": 1508,
            "internalName": "StampA18",
            "displayName": new GameText("Feather_Stamp")
        }),
        new SlabItemBase(1509, <SlabItemModel>{
            "order": 1509,
            "internalName": "StampA19",
            "displayName": new GameText("Polearm_Stamp")
        }),
        new SlabItemBase(1510, <SlabItemModel>{
            "order": 1510,
            "internalName": "StampA20",
            "displayName": new GameText("Violence_Stamp")
        }),
        new SlabItemBase(1511, <SlabItemModel>{
            "order": 1511,
            "internalName": "StampA21",
            "displayName": new GameText("Buckler_Stamp")
        }),
        new SlabItemBase(1512, <SlabItemModel>{
            "order": 1512,
            "internalName": "StampA22",
            "displayName": new GameText("Hermes_Stamp")
        }),
        new SlabItemBase(1513, <SlabItemModel>{
            "order": 1513,
            "internalName": "StampA23",
            "displayName": new GameText("Sukka_Foo")
        }),
        new SlabItemBase(1514, <SlabItemModel>{
            "order": 1514,
            "internalName": "StampA24",
            "displayName": new GameText("Arcane_Stamp")
        }),
        new SlabItemBase(1515, <SlabItemModel>{
            "order": 1515,
            "internalName": "StampA25",
            "displayName": new GameText("Avast_Yar_Stamp")
        }),
        new SlabItemBase(1516, <SlabItemModel>{
            "order": 1516,
            "internalName": "StampA26",
            "displayName": new GameText("Steve_Sword")
        }),
        new SlabItemBase(1517, <SlabItemModel>{
            "order": 1517,
            "internalName": "StampA27",
            "displayName": new GameText("Blover_Stamp")
        }),
        new SlabItemBase(1518, <SlabItemModel>{
            "order": 1518,
            "internalName": "StampA28",
            "displayName": new GameText("Stat_Graph_Stamp")
        }),
        new SlabItemBase(1519, <SlabItemModel>{
            "order": 1519,
            "internalName": "StampA29",
            "displayName": new GameText("Gilded_Axe_Stamp")
        }),
        new SlabItemBase(1520, <SlabItemModel>{
            "order": 1520,
            "internalName": "StampA30",
            "displayName": new GameText("Diamond_Axe_Stamp")
        }),
        new SlabItemBase(1521, <SlabItemModel>{
            "order": 1521,
            "internalName": "StampA31",
            "displayName": new GameText("Tripleshot_Stamp")
        }),
        new SlabItemBase(1522, <SlabItemModel>{
            "order": 1522,
            "internalName": "StampA32",
            "displayName": new GameText("Blackheart_Stamp")
        }),
        new SlabItemBase(1523, <SlabItemModel>{
            "order": 1523,
            "internalName": "StampA33",
            "displayName": new GameText("Maxo_Slappo_Stamp")
        }),
        new SlabItemBase(1524, <SlabItemModel>{
            "order": 1524,
            "internalName": "StampA34",
            "displayName": new GameText("Sashe_Sidestamp")
        }),
        new SlabItemBase(1525, <SlabItemModel>{
            "order": 1525,
            "internalName": "StampA35",
            "displayName": new GameText("Intellectostampo")
        }),
        new SlabItemBase(1526, <SlabItemModel>{
            "order": 1526,
            "internalName": "StampA36",
            "displayName": new GameText("Conjocharmo_Stamp")
        }),
        new SlabItemBase(1527, <SlabItemModel>{
            "order": 1527,
            "internalName": "StampA37",
            "displayName": new GameText("Dementia_Sword|Stamp")
        }),
        new SlabItemBase(1528, <SlabItemModel>{
            "order": 1528,
            "internalName": "StampA38",
            "displayName": new GameText("Golden_Sixes|Stamp")
        }),
        new SlabItemBase(1529, <SlabItemModel>{
            "order": 1529,
            "internalName": "StampA39",
            "displayName": new GameText("Stat_Wallstreet|Stamp")
        }),
        new SlabItemBase(1530, <SlabItemModel>{
            "order": 1530,
            "internalName": "StampA40",
            "displayName": new GameText("Void_Sword|Stamp")
        }),
        new SlabItemBase(1531, <SlabItemModel>{
            "order": 1531,
            "internalName": "StampA41",
            "displayName": new GameText("Void_Axe|Stamp")
        }),
        new SlabItemBase(1532, <SlabItemModel>{
            "order": 1532,
            "internalName": "StampA42",
            "displayName": new GameText("Captalist_Stats|Stamp")
        }),
        new SlabItemBase(1533, <SlabItemModel>{
            "order": 1533,
            "internalName": "StampA43",
            "displayName": new GameText("Splosion_Stamp")
        }),
        new SlabItemBase(1534, <SlabItemModel>{
            "order": 1534,
            "internalName": "StampA44",
            "displayName": new GameText("Gud_EXP|Stamp")
        }),
        new SlabItemBase(1535, <SlabItemModel>{
            "order": 1535,
            "internalName": "StampB1",
            "displayName": new GameText("Pickaxe_Stamp")
        }),
        new SlabItemBase(1536, <SlabItemModel>{
            "order": 1536,
            "internalName": "StampB2",
            "displayName": new GameText("Hatchet_Stamp")
        }),
        new SlabItemBase(1537, <SlabItemModel>{
            "order": 1537,
            "internalName": "StampB3",
            "displayName": new GameText("Anvil_Zoomer|Stamp")
        }),
        new SlabItemBase(1538, <SlabItemModel>{
            "order": 1538,
            "internalName": "StampB4",
            "displayName": new GameText("Lil'_Mining_Baggy|Stamp")
        }),
        new SlabItemBase(1539, <SlabItemModel>{
            "order": 1539,
            "internalName": "StampB5",
            "displayName": new GameText("Twin_Ores_Stamp")
        }),
        new SlabItemBase(1540, <SlabItemModel>{
            "order": 1540,
            "internalName": "StampB6",
            "displayName": new GameText("Choppin'_Bag|Stamp")
        }),
        new SlabItemBase(1541, <SlabItemModel>{
            "order": 1541,
            "internalName": "StampB7",
            "displayName": new GameText("Duplogs_Stamp")
        }),
        new SlabItemBase(1542, <SlabItemModel>{
            "order": 1542,
            "internalName": "StampB8",
            "displayName": new GameText("Matty_Bag_Stamp")
        }),
        new SlabItemBase(1543, <SlabItemModel>{
            "order": 1543,
            "internalName": "StampB9",
            "displayName": new GameText("Smart_Dirt_Stamp")
        }),
        new SlabItemBase(1544, <SlabItemModel>{
            "order": 1544,
            "internalName": "StampB10",
            "displayName": new GameText("Cool_Diggy_Tool|Stamp")
        }),
        new SlabItemBase(1545, <SlabItemModel>{
            "order": 1545,
            "internalName": "StampB11",
            "displayName": new GameText("High_IQ_Lumber|Stamp")
        }),
        new SlabItemBase(1546, <SlabItemModel>{
            "order": 1546,
            "internalName": "StampB12",
            "displayName": new GameText("Swag_Swingy_Tool|Stamp")
        }),
        new SlabItemBase(1547, <SlabItemModel>{
            "order": 1547,
            "internalName": "StampB13",
            "displayName": new GameText("Alch_Go_Brrr|Stamp")
        }),
        new SlabItemBase(1548, <SlabItemModel>{
            "order": 1548,
            "internalName": "StampB14",
            "displayName": new GameText("Brainstew_Stamps")
        }),
        new SlabItemBase(1549, <SlabItemModel>{
            "order": 1549,
            "internalName": "StampB15",
            "displayName": new GameText("Drippy_Drop_Stamp")
        }),
        new SlabItemBase(1550, <SlabItemModel>{
            "order": 1550,
            "internalName": "StampB16",
            "displayName": new GameText("Droplots_Stamp")
        }),
        new SlabItemBase(1551, <SlabItemModel>{
            "order": 1551,
            "internalName": "StampB17",
            "displayName": new GameText("Fishing_Rod_Stamp")
        }),
        new SlabItemBase(1552, <SlabItemModel>{
            "order": 1552,
            "internalName": "StampB18",
            "displayName": new GameText("Fishhead_Stamp")
        }),
        new SlabItemBase(1553, <SlabItemModel>{
            "order": 1553,
            "internalName": "StampB19",
            "displayName": new GameText("Catch_Net_Stamp")
        }),
        new SlabItemBase(1554, <SlabItemModel>{
            "order": 1554,
            "internalName": "StampB20",
            "displayName": new GameText("Fly_Intel_Stamp")
        }),
        new SlabItemBase(1555, <SlabItemModel>{
            "order": 1555,
            "internalName": "StampB21",
            "displayName": new GameText("Bag_o_Heads_Stamp")
        }),
        new SlabItemBase(1556, <SlabItemModel>{
            "order": 1556,
            "internalName": "StampB22",
            "displayName": new GameText("Holy_Mackerel|Stamp")
        }),
        new SlabItemBase(1557, <SlabItemModel>{
            "order": 1557,
            "internalName": "StampB23",
            "displayName": new GameText("Bugsack_Stamp")
        }),
        new SlabItemBase(1558, <SlabItemModel>{
            "order": 1558,
            "internalName": "StampB24",
            "displayName": new GameText("Buzz_Buzz_Stamp")
        }),
        new SlabItemBase(1559, <SlabItemModel>{
            "order": 1559,
            "internalName": "StampB25",
            "displayName": new GameText("Hidey_Box_Stamp")
        }),
        new SlabItemBase(1560, <SlabItemModel>{
            "order": 1560,
            "internalName": "StampB26",
            "displayName": new GameText("Purp_Froge_Stamp")
        }),
        new SlabItemBase(1561, <SlabItemModel>{
            "order": 1561,
            "internalName": "StampB27",
            "displayName": new GameText("Spikemouth_Stamp")
        }),
        new SlabItemBase(1562, <SlabItemModel>{
            "order": 1562,
            "internalName": "StampB28",
            "displayName": new GameText("Shiny_Crab_Stamp")
        }),
        new SlabItemBase(1563, <SlabItemModel>{
            "order": 1563,
            "internalName": "StampB29",
            "displayName": new GameText("Gear_Stamp")
        }),
        new SlabItemBase(1564, <SlabItemModel>{
            "order": 1564,
            "internalName": "StampB30",
            "displayName": new GameText("Stample_Stamp")
        }),
        new SlabItemBase(1565, <SlabItemModel>{
            "order": 1565,
            "internalName": "StampB31",
            "displayName": new GameText("Saw_Stamp")
        }),
        new SlabItemBase(1566, <SlabItemModel>{
            "order": 1566,
            "internalName": "StampB32",
            "displayName": new GameText("Amplestample_Stamp")
        }),
        new SlabItemBase(1567, <SlabItemModel>{
            "order": 1567,
            "internalName": "StampB33",
            "displayName": new GameText("SpoOoky_Stamp")
        }),
        new SlabItemBase(1568, <SlabItemModel>{
            "order": 1568,
            "internalName": "StampB34",
            "displayName": new GameText("Flowin_Stamp")
        }),
        new SlabItemBase(1569, <SlabItemModel>{
            "order": 1569,
            "internalName": "StampB35",
            "displayName": new GameText("Prayday_Stamp")
        }),
        new SlabItemBase(1570, <SlabItemModel>{
            "order": 1570,
            "internalName": "StampB36",
            "displayName": new GameText("Banked_Pts_Stamp")
        }),
        new SlabItemBase(1571, <SlabItemModel>{
            "order": 1571,
            "internalName": "StampB37",
            "displayName": new GameText("Cooked_Meal_Stamp")
        }),
        new SlabItemBase(1572, <SlabItemModel>{
            "order": 1572,
            "internalName": "StampB38",
            "displayName": new GameText("Spice_Stamp")
        }),
        new SlabItemBase(1573, <SlabItemModel>{
            "order": 1573,
            "internalName": "StampB39",
            "displayName": new GameText("Ladle_Stamp")
        }),
        new SlabItemBase(1574, <SlabItemModel>{
            "order": 1574,
            "internalName": "StampB40",
            "displayName": new GameText("Nest_Eggs_Stamp")
        }),
        new SlabItemBase(1575, <SlabItemModel>{
            "order": 1575,
            "internalName": "StampB41",
            "displayName": new GameText("Egg_Stamp")
        }),
        new SlabItemBase(1576, <SlabItemModel>{
            "order": 1576,
            "internalName": "StampB42",
            "displayName": new GameText("Lab_Tube_Stamp")
        }),
        new SlabItemBase(1577, <SlabItemModel>{
            "order": 1577,
            "internalName": "StampB43",
            "displayName": new GameText("Sailboat_Stamp")
        }),
        new SlabItemBase(1578, <SlabItemModel>{
            "order": 1578,
            "internalName": "StampB44",
            "displayName": new GameText("Gamejoy_Stamp")
        }),
        new SlabItemBase(1579, <SlabItemModel>{
            "order": 1579,
            "internalName": "StampB45",
            "displayName": new GameText("Divine_Stamp")
        }),
        new SlabItemBase(1580, <SlabItemModel>{
            "order": 1580,
            "internalName": "StampB46",
            "displayName": new GameText("Multitool_Stamp")
        }),
        new SlabItemBase(1581, <SlabItemModel>{
            "order": 1581,
            "internalName": "StampB47",
            "displayName": new GameText("Skelefish_Stamp")
        }),
        new SlabItemBase(1582, <SlabItemModel>{
            "order": 1582,
            "internalName": "StampB48",
            "displayName": new GameText("Crop_Evo_Stamp")
        }),
        new SlabItemBase(1583, <SlabItemModel>{
            "order": 1583,
            "internalName": "StampB49",
            "displayName": new GameText("Sneaky_Peeky|Stamp")
        }),
        new SlabItemBase(1584, <SlabItemModel>{
            "order": 1584,
            "internalName": "StampB50",
            "displayName": new GameText("Jade_Mint|Stamp")
        }),
        new SlabItemBase(1585, <SlabItemModel>{
            "order": 1585,
            "internalName": "StampB51",
            "displayName": new GameText("Summoner_Stone|Stamp")
        }),
        new SlabItemBase(1586, <SlabItemModel>{
            "order": 1586,
            "internalName": "StampB52",
            "displayName": new GameText("White_Essence|Stamp")
        }),
        new SlabItemBase(1587, <SlabItemModel>{
            "order": 1587,
            "internalName": "StampB53",
            "displayName": new GameText("Triad_Essence|Stamp")
        }),
        new SlabItemBase(1588, <SlabItemModel>{
            "order": 1588,
            "internalName": "StampB54",
            "displayName": new GameText("Dark_Triad|Essence_Stamp")
        }),
        new SlabItemBase(1589, <SlabItemModel>{
            "order": 1589,
            "internalName": "StampB55",
            "displayName": new GameText("Amber_Stamp")
        }),
        new SlabItemBase(1590, <SlabItemModel>{
            "order": 1590,
            "internalName": "StampB56",
            "displayName": new GameText("Little_Rock|Stamp")
        }),
        new SlabItemBase(1591, <SlabItemModel>{
            "order": 1591,
            "internalName": "StampB57",
            "displayName": new GameText("Hardhat_Stamp")
        }),
        new SlabItemBase(1592, <SlabItemModel>{
            "order": 1592,
            "internalName": "StampC1",
            "displayName": new GameText("Questin_Stamp")
        }),
        new SlabItemBase(1593, <SlabItemModel>{
            "order": 1593,
            "internalName": "StampC2",
            "displayName": new GameText("Mason_Jar_Stamp")
        }),
        new SlabItemBase(1594, <SlabItemModel>{
            "order": 1594,
            "internalName": "StampC3",
            "displayName": new GameText("Crystallin")
        }),
        new SlabItemBase(1595, <SlabItemModel>{
            "order": 1595,
            "internalName": "StampC4",
            "displayName": new GameText("Arcade_Ball_Stamp")
        }),
        new SlabItemBase(1596, <SlabItemModel>{
            "order": 1596,
            "internalName": "StampC5",
            "displayName": new GameText("Gold_Ball_Stamp")
        }),
        new SlabItemBase(1597, <SlabItemModel>{
            "order": 1597,
            "internalName": "StampC6",
            "displayName": new GameText("Potion_Stamp")
        }),
        new SlabItemBase(1598, <SlabItemModel>{
            "order": 1598,
            "internalName": "StampC7",
            "displayName": new GameText("Golden_Apple|Stamp")
        }),
        new SlabItemBase(1599, <SlabItemModel>{
            "order": 1599,
            "internalName": "StampC8",
            "displayName": new GameText("Ball_Timer_Stamp")
        }),
        new SlabItemBase(1600, <SlabItemModel>{
            "order": 1600,
            "internalName": "StampC9",
            "displayName": new GameText("Card_Stamp")
        }),
        new SlabItemBase(1601, <SlabItemModel>{
            "order": 1601,
            "internalName": "StampC10",
            "displayName": new GameText("Forge_Stamp")
        }),
        new SlabItemBase(1602, <SlabItemModel>{
            "order": 1602,
            "internalName": "StampC11",
            "displayName": new GameText("Vendor_Stamp")
        }),
        new SlabItemBase(1603, <SlabItemModel>{
            "order": 1603,
            "internalName": "StampC12",
            "displayName": new GameText("Sigil_Stamp")
        }),
        new SlabItemBase(1604, <SlabItemModel>{
            "order": 1604,
            "internalName": "StampC13",
            "displayName": new GameText("Talent_I_Stamp")
        }),
        new SlabItemBase(1605, <SlabItemModel>{
            "order": 1605,
            "internalName": "StampC14",
            "displayName": new GameText("Talent_II_Stamp")
        }),
        new SlabItemBase(1606, <SlabItemModel>{
            "order": 1606,
            "internalName": "StampC15",
            "displayName": new GameText("Talent_III_Stamp")
        }),
        new SlabItemBase(1607, <SlabItemModel>{
            "order": 1607,
            "internalName": "StampC16",
            "displayName": new GameText("Talent_IV_Stamp")
        }),
        new SlabItemBase(1608, <SlabItemModel>{
            "order": 1608,
            "internalName": "StampC17",
            "displayName": new GameText("Talent_V_Stamp")
        }),
        new SlabItemBase(1609, <SlabItemModel>{
            "order": 1609,
            "internalName": "StampC18",
            "displayName": new GameText("Talent_S_Stamp")
        }),
        new SlabItemBase(1610, <SlabItemModel>{
            "order": 1610,
            "internalName": "StampC19",
            "displayName": new GameText("Multikill_Stamp")
        }),
        new SlabItemBase(1611, <SlabItemModel>{
            "order": 1611,
            "internalName": "StampC20",
            "displayName": new GameText("Biblio_Stamp")
        }),
        new SlabItemBase(1612, <SlabItemModel>{
            "order": 1612,
            "internalName": "StampC21",
            "displayName": new GameText("DNA_Stamp")
        }),
        new SlabItemBase(1613, <SlabItemModel>{
            "order": 1613,
            "internalName": "StampC22",
            "displayName": new GameText("Refinery_Stamp")
        }),
        new SlabItemBase(1614, <SlabItemModel>{
            "order": 1614,
            "internalName": "StampC23",
            "displayName": new GameText("Atomic_Stamp")
        }),
        new SlabItemBase(1615, <SlabItemModel>{
            "order": 1615,
            "internalName": "StampC24",
            "displayName": new GameText("Cavern_Resource|Stamp")
        }),
        new SlabItemBase(1616, <SlabItemModel>{
            "order": 1616,
            "internalName": "StampC25",
            "displayName": new GameText("Study_Hall|Stamp")
        }),
        new SlabItemBase(1617, <SlabItemModel>{
            "order": 1617,
            "internalName": "StampC26",
            "displayName": new GameText("Kruker_Stamp")
        }),
        new SlabItemBase(1618, <SlabItemModel>{
            "order": 1618,
            "internalName": "StampC27",
            "displayName": new GameText("Corale_Stamp")
        }),
        new SlabItemBase(1619, <SlabItemModel>{
            "order": 1619,
            "internalName": "InvBag1",
            "displayName": new GameText("Inventory_Bag_A")
        }),
        new SlabItemBase(1620, <SlabItemModel>{
            "order": 1620,
            "internalName": "InvBag2",
            "displayName": new GameText("Inventory_Bag_B")
        }),
        new SlabItemBase(1621, <SlabItemModel>{
            "order": 1621,
            "internalName": "InvBag3",
            "displayName": new GameText("Inventory_Bag_C")
        }),
        new SlabItemBase(1622, <SlabItemModel>{
            "order": 1622,
            "internalName": "InvBag4",
            "displayName": new GameText("Inventory_Bag_D")
        }),
        new SlabItemBase(1623, <SlabItemModel>{
            "order": 1623,
            "internalName": "InvBag5",
            "displayName": new GameText("Inventory_Bag_E")
        }),
        new SlabItemBase(1624, <SlabItemModel>{
            "order": 1624,
            "internalName": "InvBag6",
            "displayName": new GameText("Inventory_Bag_F")
        }),
        new SlabItemBase(1625, <SlabItemModel>{
            "order": 1625,
            "internalName": "InvBag7",
            "displayName": new GameText("Inventory_Bag_G")
        }),
        new SlabItemBase(1626, <SlabItemModel>{
            "order": 1626,
            "internalName": "InvBag8",
            "displayName": new GameText("Inventory_Bag_H")
        }),
        new SlabItemBase(1627, <SlabItemModel>{
            "order": 1627,
            "internalName": "InvBag100",
            "displayName": new GameText("Snakeskinventory|Bag")
        }),
        new SlabItemBase(1628, <SlabItemModel>{
            "order": 1628,
            "internalName": "InvBag101",
            "displayName": new GameText("Totally_Normal|and_not_fake_Bag")
        }),
        new SlabItemBase(1629, <SlabItemModel>{
            "order": 1629,
            "internalName": "InvBag102",
            "displayName": new GameText("Blunderbag")
        }),
        new SlabItemBase(1630, <SlabItemModel>{
            "order": 1630,
            "internalName": "InvBag103",
            "displayName": new GameText("Sandy_Satchel")
        }),
        new SlabItemBase(1631, <SlabItemModel>{
            "order": 1631,
            "internalName": "InvBag104",
            "displayName": new GameText("Bummo_Bag")
        }),
        new SlabItemBase(1632, <SlabItemModel>{
            "order": 1632,
            "internalName": "InvBag105",
            "displayName": new GameText("Capitalist_Case")
        }),
        new SlabItemBase(1633, <SlabItemModel>{
            "order": 1633,
            "internalName": "InvBag106",
            "displayName": new GameText("Wealthy_Wallet")
        }),
        new SlabItemBase(1634, <SlabItemModel>{
            "order": 1634,
            "internalName": "InvBag107",
            "displayName": new GameText("Prosperous_Pouch")
        }),
        new SlabItemBase(1635, <SlabItemModel>{
            "order": 1635,
            "internalName": "InvBag108",
            "displayName": new GameText("Sack_of_Success")
        }),
        new SlabItemBase(1636, <SlabItemModel>{
            "order": 1636,
            "internalName": "InvBag113",
            "displayName": new GameText("Treasure_Totebag")
        }),
        new SlabItemBase(1637, <SlabItemModel>{
            "order": 1637,
            "internalName": "InvBag114",
            "displayName": new GameText("Rucksack_of|Riches")
        }),
        new SlabItemBase(1638, <SlabItemModel>{
            "order": 1638,
            "internalName": "InvBag115",
            "displayName": new GameText("Loot_Luggage")
        }),
        new SlabItemBase(1639, <SlabItemModel>{
            "order": 1639,
            "internalName": "InvBag109",
            "displayName": new GameText("Shivering_Sack")
        }),
        new SlabItemBase(1640, <SlabItemModel>{
            "order": 1640,
            "internalName": "InvBag110",
            "displayName": new GameText("Mamooth_Hide_Bag")
        }),
        new SlabItemBase(1641, <SlabItemModel>{
            "order": 1641,
            "internalName": "InvBag111",
            "displayName": new GameText("Peeper_Pouch")
        }),
        new SlabItemBase(1642, <SlabItemModel>{
            "order": 1642,
            "internalName": "InvBag112",
            "displayName": new GameText("4th_Anniversary|Bag")
        }),
        new SlabItemBase(1643, <SlabItemModel>{
            "order": 1643,
            "internalName": "InvStorage1",
            "displayName": new GameText("Storage_Chest_1")
        }),
        new SlabItemBase(1644, <SlabItemModel>{
            "order": 1644,
            "internalName": "InvStorage2",
            "displayName": new GameText("Storage_Chest_2")
        }),
        new SlabItemBase(1645, <SlabItemModel>{
            "order": 1645,
            "internalName": "InvStorage3",
            "displayName": new GameText("Storage_Chest_3")
        }),
        new SlabItemBase(1646, <SlabItemModel>{
            "order": 1646,
            "internalName": "InvStorage4",
            "displayName": new GameText("Storage_Chest_4")
        }),
        new SlabItemBase(1647, <SlabItemModel>{
            "order": 1647,
            "internalName": "InvStorage5",
            "displayName": new GameText("Storage_Chest_5")
        }),
        new SlabItemBase(1648, <SlabItemModel>{
            "order": 1648,
            "internalName": "InvStorage6",
            "displayName": new GameText("Storage_Chest_6")
        }),
        new SlabItemBase(1649, <SlabItemModel>{
            "order": 1649,
            "internalName": "InvStorage7",
            "displayName": new GameText("Storage_Chest_7")
        }),
        new SlabItemBase(1650, <SlabItemModel>{
            "order": 1650,
            "internalName": "InvStorage8",
            "displayName": new GameText("Storage_Chest_8")
        }),
        new SlabItemBase(1651, <SlabItemModel>{
            "order": 1651,
            "internalName": "InvStorage9",
            "displayName": new GameText("Storage_Chest_9")
        }),
        new SlabItemBase(1652, <SlabItemModel>{
            "order": 1652,
            "internalName": "InvStorage10",
            "displayName": new GameText("Storage_Chest_10")
        }),
        new SlabItemBase(1653, <SlabItemModel>{
            "order": 1653,
            "internalName": "InvStorage11",
            "displayName": new GameText("Storage_Chest_11")
        }),
        new SlabItemBase(1654, <SlabItemModel>{
            "order": 1654,
            "internalName": "InvStorage12",
            "displayName": new GameText("Storage_Chest_12")
        }),
        new SlabItemBase(1655, <SlabItemModel>{
            "order": 1655,
            "internalName": "InvStorage13",
            "displayName": new GameText("Storage_Chest_13")
        }),
        new SlabItemBase(1656, <SlabItemModel>{
            "order": 1656,
            "internalName": "InvStorage14",
            "displayName": new GameText("Storage_Chest_14")
        }),
        new SlabItemBase(1657, <SlabItemModel>{
            "order": 1657,
            "internalName": "InvStorage15",
            "displayName": new GameText("Storage_Chest_15")
        }),
        new SlabItemBase(1658, <SlabItemModel>{
            "order": 1658,
            "internalName": "InvStorage16",
            "displayName": new GameText("Storage_Chest_16")
        }),
        new SlabItemBase(1659, <SlabItemModel>{
            "order": 1659,
            "internalName": "InvStorage17",
            "displayName": new GameText("Storage_Chest_17")
        }),
        new SlabItemBase(1660, <SlabItemModel>{
            "order": 1660,
            "internalName": "InvStorage18",
            "displayName": new GameText("Storage_Chest_18")
        }),
        new SlabItemBase(1661, <SlabItemModel>{
            "order": 1661,
            "internalName": "InvStorage19",
            "displayName": new GameText("Storage_Chest_19")
        }),
        new SlabItemBase(1662, <SlabItemModel>{
            "order": 1662,
            "internalName": "InvStorage20",
            "displayName": new GameText("Storage_Chest_20")
        }),
        new SlabItemBase(1663, <SlabItemModel>{
            "order": 1663,
            "internalName": "InvStorage21",
            "displayName": new GameText("Storage_Chest_21")
        }),
        new SlabItemBase(1664, <SlabItemModel>{
            "order": 1664,
            "internalName": "InvStorage22",
            "displayName": new GameText("Storage_Chest_22")
        }),
        new SlabItemBase(1665, <SlabItemModel>{
            "order": 1665,
            "internalName": "InvStorage23",
            "displayName": new GameText("Storage_Chest_23")
        }),
        new SlabItemBase(1666, <SlabItemModel>{
            "order": 1666,
            "internalName": "InvStorage24",
            "displayName": new GameText("Storage_Chest_24")
        }),
        new SlabItemBase(1667, <SlabItemModel>{
            "order": 1667,
            "internalName": "InvStorage25",
            "displayName": new GameText("Storage_Chest_25")
        }),
        new SlabItemBase(1668, <SlabItemModel>{
            "order": 1668,
            "internalName": "InvStorage26",
            "displayName": new GameText("Storage_Chest_26")
        }),
        new SlabItemBase(1669, <SlabItemModel>{
            "order": 1669,
            "internalName": "InvStorage27",
            "displayName": new GameText("Storage_Chest_27")
        }),
        new SlabItemBase(1670, <SlabItemModel>{
            "order": 1670,
            "internalName": "InvStorage28",
            "displayName": new GameText("Storage_Chest_28")
        }),
        new SlabItemBase(1671, <SlabItemModel>{
            "order": 1671,
            "internalName": "InvStorage29",
            "displayName": new GameText("Storage_Chest_29")
        }),
        new SlabItemBase(1672, <SlabItemModel>{
            "order": 1672,
            "internalName": "InvStorage30",
            "displayName": new GameText("Storage_Chest_30")
        }),
        new SlabItemBase(1673, <SlabItemModel>{
            "order": 1673,
            "internalName": "InvStorageF",
            "displayName": new GameText("Dank_Paypay_Chest")
        }),
        new SlabItemBase(1674, <SlabItemModel>{
            "order": 1674,
            "internalName": "InvStorageS",
            "displayName": new GameText("Gelatinous_Chest")
        }),
        new SlabItemBase(1675, <SlabItemModel>{
            "order": 1675,
            "internalName": "InvStorageC",
            "displayName": new GameText("Cheesy_Chest")
        }),
        new SlabItemBase(1676, <SlabItemModel>{
            "order": 1676,
            "internalName": "InvStorageD",
            "displayName": new GameText("Woodlin_Chest")
        }),
        new SlabItemBase(1677, <SlabItemModel>{
            "order": 1677,
            "internalName": "InvStorageN",
            "displayName": new GameText("Ninja_Chest")
        }),
        new SlabItemBase(1678, <SlabItemModel>{
            "order": 1678,
            "internalName": "InvStorageH",
            "displayName": new GameText("Holiday_Chest")
        }),
        new SlabItemBase(1679, <SlabItemModel>{
            "order": 1679,
            "internalName": "InvStorageL",
            "displayName": new GameText("Valenslime_Chest")
        }),
        new SlabItemBase(1680, <SlabItemModel>{
            "order": 1680,
            "internalName": "InvStorageZ",
            "displayName": new GameText("Buried_Treasure|Chest")
        }),
        new SlabItemBase(1681, <SlabItemModel>{
            "order": 1681,
            "internalName": "Weight1",
            "displayName": new GameText("Wormie_Weight")
        }),
        new SlabItemBase(1682, <SlabItemModel>{
            "order": 1682,
            "internalName": "Weight2",
            "displayName": new GameText("Iron_Hook")
        }),
        new SlabItemBase(1683, <SlabItemModel>{
            "order": 1683,
            "internalName": "Weight3",
            "displayName": new GameText("Basic_Bobber")
        }),
        new SlabItemBase(1684, <SlabItemModel>{
            "order": 1684,
            "internalName": "Weight4",
            "displayName": new GameText("Dualhook_Prongs")
        }),
        new SlabItemBase(1685, <SlabItemModel>{
            "order": 1685,
            "internalName": "Weight5",
            "displayName": new GameText("One_Pound_of|Steel")
        }),
        new SlabItemBase(1686, <SlabItemModel>{
            "order": 1686,
            "internalName": "Weight6",
            "displayName": new GameText("One_Pound_of|Feathers")
        }),
        new SlabItemBase(1687, <SlabItemModel>{
            "order": 1687,
            "internalName": "Weight7",
            "displayName": new GameText("Massless_Unit_for|Physics_Questions")
        }),
        new SlabItemBase(1688, <SlabItemModel>{
            "order": 1688,
            "internalName": "Weight8",
            "displayName": new GameText("Literal_Elephant")
        }),
        new SlabItemBase(1689, <SlabItemModel>{
            "order": 1689,
            "internalName": "Weight9",
            "displayName": new GameText("Valve_Patented|Circle_Thingies")
        }),
        new SlabItemBase(1690, <SlabItemModel>{
            "order": 1690,
            "internalName": "Weight10",
            "displayName": new GameText("Dynamite")
        }),
        new SlabItemBase(1691, <SlabItemModel>{
            "order": 1691,
            "internalName": "Weight11",
            "displayName": new GameText("Not_Dynamite")
        }),
        new SlabItemBase(1692, <SlabItemModel>{
            "order": 1692,
            "internalName": "Weight12",
            "displayName": new GameText("Triple_Threat")
        }),
        new SlabItemBase(1693, <SlabItemModel>{
            "order": 1693,
            "internalName": "Weight13",
            "displayName": new GameText("Crash_Box")
        }),
        new SlabItemBase(1694, <SlabItemModel>{
            "order": 1694,
            "internalName": "Weight14",
            "displayName": new GameText("Fat_Albert")
        }),
        new SlabItemBase(1695, <SlabItemModel>{
            "order": 1695,
            "internalName": "Line1",
            "displayName": new GameText("Copper_Twine")
        }),
        new SlabItemBase(1696, <SlabItemModel>{
            "order": 1696,
            "internalName": "Line2",
            "displayName": new GameText("Silver_Twine")
        }),
        new SlabItemBase(1697, <SlabItemModel>{
            "order": 1697,
            "internalName": "Line3",
            "displayName": new GameText("Gold_Twine")
        }),
        new SlabItemBase(1698, <SlabItemModel>{
            "order": 1698,
            "internalName": "Line4",
            "displayName": new GameText("Platinum_Twine")
        }),
        new SlabItemBase(1699, <SlabItemModel>{
            "order": 1699,
            "internalName": "Line5",
            "displayName": new GameText("Leafy_Vines")
        }),
        new SlabItemBase(1700, <SlabItemModel>{
            "order": 1700,
            "internalName": "Line6",
            "displayName": new GameText("Fun_Flags")
        }),
        new SlabItemBase(1701, <SlabItemModel>{
            "order": 1701,
            "internalName": "Line7",
            "displayName": new GameText("Electrical_Wiring")
        }),
        new SlabItemBase(1702, <SlabItemModel>{
            "order": 1702,
            "internalName": "Line8",
            "displayName": new GameText("Wiener_Links")
        }),
        new SlabItemBase(1703, <SlabItemModel>{
            "order": 1703,
            "internalName": "Line9",
            "displayName": new GameText("Zeus_Gon_Fishin")
        }),
        new SlabItemBase(1704, <SlabItemModel>{
            "order": 1704,
            "internalName": "Line10",
            "displayName": new GameText("Needledrop")
        }),
        new SlabItemBase(1705, <SlabItemModel>{
            "order": 1705,
            "internalName": "Line11",
            "displayName": new GameText("Scripticus|Spoons")
        }),
        new SlabItemBase(1706, <SlabItemModel>{
            "order": 1706,
            "internalName": "Line12",
            "displayName": new GameText("Its_a_Boy|Celebration")
        }),
        new SlabItemBase(1707, <SlabItemModel>{
            "order": 1707,
            "internalName": "Line13",
            "displayName": new GameText("Its_a_Girl|Celebration")
        }),
        new SlabItemBase(1708, <SlabItemModel>{
            "order": 1708,
            "internalName": "Line14",
            "displayName": new GameText("Its_Alright|Celebration")
        }),
        new SlabItemBase(1709, <SlabItemModel>{
            "order": 1709,
            "internalName": "Ladle",
            "displayName": new GameText("Cooking_Ladle")
        }),
        new SlabItemBase(1710, <SlabItemModel>{
            "order": 1710,
            "internalName": "PetEgg",
            "displayName": new GameText("Mob_Egg")
        }),
        new SlabItemBase(1711, <SlabItemModel>{
            "order": 1711,
            "internalName": "Genetic0",
            "displayName": new GameText("Grassy_Gene|Spiral")
        }),
        new SlabItemBase(1712, <SlabItemModel>{
            "order": 1712,
            "internalName": "Genetic1",
            "displayName": new GameText("YumYumy_Gene|Spiral")
        }),
        new SlabItemBase(1713, <SlabItemModel>{
            "order": 1713,
            "internalName": "Genetic2",
            "displayName": new GameText("Tundric_Gene|Spiral")
        }),
        new SlabItemBase(1714, <SlabItemModel>{
            "order": 1714,
            "internalName": "Genetic3",
            "displayName": new GameText("Nebulous_Gene|Spiral")
        }),
        new SlabItemBase(1715, <SlabItemModel>{
            "order": 1715,
            "internalName": "CardPack1",
            "displayName": new GameText("Newbie_Card_Pack")
        }),
        new SlabItemBase(1716, <SlabItemModel>{
            "order": 1716,
            "internalName": "CardPack2",
            "displayName": new GameText("Ancient_Card_Pack")
        }),
        new SlabItemBase(1717, <SlabItemModel>{
            "order": 1717,
            "internalName": "CardPack3",
            "displayName": new GameText("Eternal_Card_Pack")
        }),
        new SlabItemBase(1718, <SlabItemModel>{
            "order": 1718,
            "internalName": "CardPack4",
            "displayName": new GameText("Dungeon_Card_Pack")
        }),
        new SlabItemBase(1719, <SlabItemModel>{
            "order": 1719,
            "internalName": "CardPack5",
            "displayName": new GameText("Galaxy_Card_Pack")
        }),
        new SlabItemBase(1720, <SlabItemModel>{
            "order": 1720,
            "internalName": "CardPack6",
            "displayName": new GameText("Smolderin|Card_Pack")
        }),
        new SlabItemBase(1721, <SlabItemModel>{
            "order": 1721,
            "internalName": "CardPack7",
            "displayName": new GameText("Spirit_Card_Pack")
        }),
        new SlabItemBase(1722, <SlabItemModel>{
            "order": 1722,
            "internalName": "EquipmentBowsTempest0",
            "displayName": new GameText("Tempest_Bow|of_Dust")
        }),
        new SlabItemBase(1723, <SlabItemModel>{
            "order": 1723,
            "internalName": "EquipmentBowsTempest1",
            "displayName": new GameText("Tempest_Bow|of_Ice")
        }),
        new SlabItemBase(1724, <SlabItemModel>{
            "order": 1724,
            "internalName": "EquipmentBowsTempest2",
            "displayName": new GameText("Tempest_Bow|of_Fire")
        }),
        new SlabItemBase(1725, <SlabItemModel>{
            "order": 1725,
            "internalName": "EquipmentBowsTempest3",
            "displayName": new GameText("Tempest_Bow|of_Wind")
        }),
        new SlabItemBase(1726, <SlabItemModel>{
            "order": 1726,
            "internalName": "EquipmentBowsTempest4",
            "displayName": new GameText("Tempest_Bow|of_Grass")
        }),
        new SlabItemBase(1727, <SlabItemModel>{
            "order": 1727,
            "internalName": "EquipmentRingsTempest0",
            "displayName": new GameText("Tempest_Ring|of_Leef")
        }),
        new SlabItemBase(1728, <SlabItemModel>{
            "order": 1728,
            "internalName": "EquipmentRingsTempest1",
            "displayName": new GameText("Tempest_Ring|of_Ice")
        }),
        new SlabItemBase(1729, <SlabItemModel>{
            "order": 1729,
            "internalName": "EquipmentRingsTempest2",
            "displayName": new GameText("Tempest_Ring|of_Lava")
        }),
        new SlabItemBase(1730, <SlabItemModel>{
            "order": 1730,
            "internalName": "EquipmentRingsTempest3",
            "displayName": new GameText("Tempest_Ring|of_Carbon")
        }),
        new SlabItemBase(1731, <SlabItemModel>{
            "order": 1731,
            "internalName": "EquipmentRingsTempest4",
            "displayName": new GameText("Tempest_Ring|of_Power")
        }),
        new SlabItemBase(1732, <SlabItemModel>{
            "order": 1732,
            "internalName": "EquipmentRingsTempest5",
            "displayName": new GameText("Tempest_Ring|of_Defense")
        }),
        new SlabItemBase(1733, <SlabItemModel>{
            "order": 1733,
            "internalName": "EquipmentRingsTempest6",
            "displayName": new GameText("Tempest_Ring|of_Gold")
        }),
        new SlabItemBase(1734, <SlabItemModel>{
            "order": 1734,
            "internalName": "EquipmentRingsTempest7",
            "displayName": new GameText("Tempest_Ring|of_Death")
        }),
        new SlabItemBase(1735, <SlabItemModel>{
            "order": 1735,
            "internalName": "EquipmentRingsTempest8",
            "displayName": new GameText("Tempest_Ring|of_Punchies")
        }),
        new SlabItemBase(1736, <SlabItemModel>{
            "order": 1736,
            "internalName": "StoneTempestB0",
            "displayName": new GameText("Tempest_Bow|Stone_60_PCT")
        }),
        new SlabItemBase(1737, <SlabItemModel>{
            "order": 1737,
            "internalName": "StoneTempestB1",
            "displayName": new GameText("Tempest_Bow|Stone_30_PCT")
        }),
        new SlabItemBase(1738, <SlabItemModel>{
            "order": 1738,
            "internalName": "StoneTempestB2",
            "displayName": new GameText("Tempest_Bow|Stone_10_PCT")
        }),
        new SlabItemBase(1739, <SlabItemModel>{
            "order": 1739,
            "internalName": "StoneTempestR0",
            "displayName": new GameText("Tempest_Ring|Stone_60_PCT")
        }),
        new SlabItemBase(1740, <SlabItemModel>{
            "order": 1740,
            "internalName": "StoneTempestR1",
            "displayName": new GameText("Tempest_Ring|Stone_30_PCT")
        }),
        new SlabItemBase(1741, <SlabItemModel>{
            "order": 1741,
            "internalName": "StoneTempestR2",
            "displayName": new GameText("Tempest_Ring|Stone_10_PCT")
        }),
        new SlabItemBase(1742, <SlabItemModel>{
            "order": 1742,
            "internalName": "WWcoin",
            "displayName": new GameText("Commemorative_Coin")
        }),
        new SlabItemBase(1743, <SlabItemModel>{
            "order": 1743,
            "internalName": "EquipmentWandsArc0",
            "displayName": new GameText("Arcanist_Staff")
        }),
        new SlabItemBase(1744, <SlabItemModel>{
            "order": 1744,
            "internalName": "EquipmentRingsArc0",
            "displayName": new GameText("Cultist_Ring")
        }),
        new SlabItemBase(1745, <SlabItemModel>{
            "order": 1745,
            "internalName": "DungCredits2",
            "displayName": new GameText("Dungeon_Credits|Flurbo_Edition")
        }),
        new SlabItemBase(1746, <SlabItemModel>{
            "order": 1746,
            "internalName": "Cash",
            "displayName": new GameText("Cash")
        }),
        new SlabItemBase(1747, <SlabItemModel>{
            "order": 1747,
            "internalName": "XP",
            "displayName": new GameText("Experience")
        }),
        new SlabItemBase(1748, <SlabItemModel>{
            "order": 1748,
            "internalName": "XPskill",
            "displayName": new GameText("Skill_Experience")
        }),
        new SlabItemBase(1749, <SlabItemModel>{
            "order": 1749,
            "internalName": "DungEnhancer0",
            "displayName": new GameText("Weapon_Enhancer")
        }),
        new SlabItemBase(1750, <SlabItemModel>{
            "order": 1750,
            "internalName": "DungEnhancer1",
            "displayName": new GameText("Armor_Enhancer")
        }),
        new SlabItemBase(1751, <SlabItemModel>{
            "order": 1751,
            "internalName": "DungEnhancer2",
            "displayName": new GameText("Jewelry_Enhancer")
        }),
        new SlabItemBase(1752, <SlabItemModel>{
            "order": 1752,
            "internalName": "DungRNG0",
            "displayName": new GameText("Common_RNG|Item")
        }),
        new SlabItemBase(1753, <SlabItemModel>{
            "order": 1753,
            "internalName": "DungRNG1",
            "displayName": new GameText("Uncommon_RNG|Item")
        }),
        new SlabItemBase(1754, <SlabItemModel>{
            "order": 1754,
            "internalName": "DungRNG2",
            "displayName": new GameText("Rare_RNG|Item")
        }),
        new SlabItemBase(1755, <SlabItemModel>{
            "order": 1755,
            "internalName": "DungRNG3",
            "displayName": new GameText("Epic_RNG|Item")
        }),
        new SlabItemBase(1756, <SlabItemModel>{
            "order": 1756,
            "internalName": "DungRNG4",
            "displayName": new GameText("Legendary_RNG|Item")
        }),
        new SlabItemBase(1757, <SlabItemModel>{
            "order": 1757,
            "internalName": "DungeonA1",
            "displayName": new GameText("Poisoned_Leg")
        }),
        new SlabItemBase(1758, <SlabItemModel>{
            "order": 1758,
            "internalName": "DungeonA2",
            "displayName": new GameText("Minced_Bluebeef")
        }),
        new SlabItemBase(1759, <SlabItemModel>{
            "order": 1759,
            "internalName": "DungeonA3",
            "displayName": new GameText("Bloated_Cyst")
        }),
        new SlabItemBase(1760, <SlabItemModel>{
            "order": 1760,
            "internalName": "DungeonA4",
            "displayName": new GameText("Floppy_Gizard")
        }),
        new SlabItemBase(1761, <SlabItemModel>{
            "order": 1761,
            "internalName": "DungeonA5",
            "displayName": new GameText("Molted_Tail")
        }),
        new SlabItemBase(1762, <SlabItemModel>{
            "order": 1762,
            "internalName": "DungeonA6",
            "displayName": new GameText("Decomposing_Skull")
        }),
        new SlabItemBase(1763, <SlabItemModel>{
            "order": 1763,
            "internalName": "DungeonA7",
            "displayName": new GameText("Giant_Frog_Eye")
        }),
        new SlabItemBase(1764, <SlabItemModel>{
            "order": 1764,
            "internalName": "DungeonA8",
            "displayName": new GameText("Eldritch_Ripcage")
        }),
        new SlabItemBase(1765, <SlabItemModel>{
            "order": 1765,
            "internalName": "KeyFrag",
            "displayName": new GameText("Keychain_Fragment")
        }),
        new SlabItemBase(1766, <SlabItemModel>{
            "order": 1766,
            "internalName": "DungCredits1",
            "displayName": new GameText("Dungeon_Credits")
        }),
        new SlabItemBase(1767, <SlabItemModel>{
            "order": 1767,
            "internalName": "LootDice",
            "displayName": new GameText("Loot_Dice")
        }),
        new SlabItemBase(1768, <SlabItemModel>{
            "order": 1768,
            "internalName": "Tree7D",
            "displayName": new GameText("Wispy_Tree_Log")
        }),
        new SlabItemBase(1769, <SlabItemModel>{
            "order": 1769,
            "internalName": "PlatD",
            "displayName": new GameText("Platinum_Ore")
        }),
        new SlabItemBase(1770, <SlabItemModel>{
            "order": 1770,
            "internalName": "Fish1D",
            "displayName": new GameText("Goldfish")
        }),
        new SlabItemBase(1771, <SlabItemModel>{
            "order": 1771,
            "internalName": "Fish3D",
            "displayName": new GameText("Jellyfish")
        }),
        new SlabItemBase(1772, <SlabItemModel>{
            "order": 1772,
            "internalName": "Cashb",
            "displayName": new GameText("Ice_Dollar")
        }),
        new SlabItemBase(1773, <SlabItemModel>{
            "order": 1773,
            "internalName": "Dung3Ice",
            "displayName": new GameText("Basement_Cube")
        }),
        new SlabItemBase(1774, <SlabItemModel>{
            "order": 1774,
            "internalName": "FoodHealth1d",
            "displayName": new GameText("Nomwich")
        }),
        new SlabItemBase(1775, <SlabItemModel>{
            "order": 1775,
            "internalName": "FoodHealth2d",
            "displayName": new GameText("Hotdog")
        }),
        new SlabItemBase(1776, <SlabItemModel>{
            "order": 1776,
            "internalName": "FoodHealth3d",
            "displayName": new GameText("Big_Cake")
        }),
        new SlabItemBase(1777, <SlabItemModel>{
            "order": 1777,
            "internalName": "DungWeaponPunchA1",
            "displayName": new GameText("Boxing_Gloves_I")
        }),
        new SlabItemBase(1778, <SlabItemModel>{
            "order": 1778,
            "internalName": "DungWeaponPunchA2",
            "displayName": new GameText("Boxing_Gloves_II")
        }),
        new SlabItemBase(1779, <SlabItemModel>{
            "order": 1779,
            "internalName": "DungWeaponPunchA3",
            "displayName": new GameText("Boxing_Gloves_III")
        }),
        new SlabItemBase(1780, <SlabItemModel>{
            "order": 1780,
            "internalName": "DungWeaponPunchA4",
            "displayName": new GameText("Boxing_Gloves_IV")
        }),
        new SlabItemBase(1781, <SlabItemModel>{
            "order": 1781,
            "internalName": "DungWeaponPunchA5",
            "displayName": new GameText("Boxing_Gloves_V")
        }),
        new SlabItemBase(1782, <SlabItemModel>{
            "order": 1782,
            "internalName": "DungWeaponPunchB1",
            "displayName": new GameText("The_Stingers_I")
        }),
        new SlabItemBase(1783, <SlabItemModel>{
            "order": 1783,
            "internalName": "DungWeaponPunchB2",
            "displayName": new GameText("The_Stingers_II")
        }),
        new SlabItemBase(1784, <SlabItemModel>{
            "order": 1784,
            "internalName": "DungWeaponPunchB3",
            "displayName": new GameText("The_Stingers_III")
        }),
        new SlabItemBase(1785, <SlabItemModel>{
            "order": 1785,
            "internalName": "DungWeaponPunchB4",
            "displayName": new GameText("The_Stingers_IV")
        }),
        new SlabItemBase(1786, <SlabItemModel>{
            "order": 1786,
            "internalName": "DungWeaponPunchB5",
            "displayName": new GameText("The_Stingers_V")
        }),
        new SlabItemBase(1787, <SlabItemModel>{
            "order": 1787,
            "internalName": "DungWeaponPunchC1",
            "displayName": new GameText("Bandage_Wraps_I")
        }),
        new SlabItemBase(1788, <SlabItemModel>{
            "order": 1788,
            "internalName": "DungWeaponPunchC2",
            "displayName": new GameText("Bandage_Wraps_II")
        }),
        new SlabItemBase(1789, <SlabItemModel>{
            "order": 1789,
            "internalName": "DungWeaponPunchC3",
            "displayName": new GameText("Bandage_Wraps_III")
        }),
        new SlabItemBase(1790, <SlabItemModel>{
            "order": 1790,
            "internalName": "DungWeaponPunchC4",
            "displayName": new GameText("Bandage_Wraps_IV")
        }),
        new SlabItemBase(1791, <SlabItemModel>{
            "order": 1791,
            "internalName": "DungWeaponPunchC5",
            "displayName": new GameText("Bandage_Wraps_V")
        }),
        new SlabItemBase(1792, <SlabItemModel>{
            "order": 1792,
            "internalName": "DungWeaponPunchD1",
            "displayName": new GameText("Uninflated_Glove_I")
        }),
        new SlabItemBase(1793, <SlabItemModel>{
            "order": 1793,
            "internalName": "DungWeaponPunchD2",
            "displayName": new GameText("Uninflated_Glove_II")
        }),
        new SlabItemBase(1794, <SlabItemModel>{
            "order": 1794,
            "internalName": "DungWeaponPunchD3",
            "displayName": new GameText("Uninflated_Glove_III")
        }),
        new SlabItemBase(1795, <SlabItemModel>{
            "order": 1795,
            "internalName": "DungWeaponPunchD4",
            "displayName": new GameText("Uninflated_Glove_IV")
        }),
        new SlabItemBase(1796, <SlabItemModel>{
            "order": 1796,
            "internalName": "DungWeaponPunchD5",
            "displayName": new GameText("Uninflated_Glove_V")
        }),
        new SlabItemBase(1797, <SlabItemModel>{
            "order": 1797,
            "internalName": "DungWeaponPunchE1",
            "displayName": new GameText("Eclectic_Ordeal_I")
        }),
        new SlabItemBase(1798, <SlabItemModel>{
            "order": 1798,
            "internalName": "DungWeaponPunchE2",
            "displayName": new GameText("Eclectic_Ordeal_II")
        }),
        new SlabItemBase(1799, <SlabItemModel>{
            "order": 1799,
            "internalName": "DungWeaponPunchE3",
            "displayName": new GameText("Eclectic_Ordeal_III")
        }),
        new SlabItemBase(1800, <SlabItemModel>{
            "order": 1800,
            "internalName": "DungWeaponPunchE4",
            "displayName": new GameText("Eclectic_Ordeal_IV")
        }),
        new SlabItemBase(1801, <SlabItemModel>{
            "order": 1801,
            "internalName": "DungWeaponPunchE5",
            "displayName": new GameText("Eclectic_Ordeal_V")
        }),
        new SlabItemBase(1802, <SlabItemModel>{
            "order": 1802,
            "internalName": "DungWeaponPunchF1",
            "displayName": new GameText("Eclectic_Ordeal_I")
        }),
        new SlabItemBase(1803, <SlabItemModel>{
            "order": 1803,
            "internalName": "DungWeaponPunchF2",
            "displayName": new GameText("Eclectic_Ordeal_II")
        }),
        new SlabItemBase(1804, <SlabItemModel>{
            "order": 1804,
            "internalName": "DungWeaponPunchF3",
            "displayName": new GameText("Eclectic_Ordeal_III")
        }),
        new SlabItemBase(1805, <SlabItemModel>{
            "order": 1805,
            "internalName": "DungWeaponPunchF4",
            "displayName": new GameText("Eclectic_Ordeal_IV")
        }),
        new SlabItemBase(1806, <SlabItemModel>{
            "order": 1806,
            "internalName": "DungWeaponPunchF5",
            "displayName": new GameText("Eclectic_Ordeal_V")
        }),
        new SlabItemBase(1807, <SlabItemModel>{
            "order": 1807,
            "internalName": "DungWeaponSwordA1",
            "displayName": new GameText("Wooden_Spear_I")
        }),
        new SlabItemBase(1808, <SlabItemModel>{
            "order": 1808,
            "internalName": "DungWeaponSwordA2",
            "displayName": new GameText("Wooden_Spear_II")
        }),
        new SlabItemBase(1809, <SlabItemModel>{
            "order": 1809,
            "internalName": "DungWeaponSwordA3",
            "displayName": new GameText("Wooden_Spear_III")
        }),
        new SlabItemBase(1810, <SlabItemModel>{
            "order": 1810,
            "internalName": "DungWeaponSwordA4",
            "displayName": new GameText("Wooden_Spear_IV")
        }),
        new SlabItemBase(1811, <SlabItemModel>{
            "order": 1811,
            "internalName": "DungWeaponSwordA5",
            "displayName": new GameText("Wooden_Spear_V")
        }),
        new SlabItemBase(1812, <SlabItemModel>{
            "order": 1812,
            "internalName": "DungWeaponSwordB1",
            "displayName": new GameText("Steel_Axe_I")
        }),
        new SlabItemBase(1813, <SlabItemModel>{
            "order": 1813,
            "internalName": "DungWeaponSwordB2",
            "displayName": new GameText("Steel_Axe_II")
        }),
        new SlabItemBase(1814, <SlabItemModel>{
            "order": 1814,
            "internalName": "DungWeaponSwordB3",
            "displayName": new GameText("Steel_Axe_III")
        }),
        new SlabItemBase(1815, <SlabItemModel>{
            "order": 1815,
            "internalName": "DungWeaponSwordB4",
            "displayName": new GameText("Steel_Axe_IV")
        }),
        new SlabItemBase(1816, <SlabItemModel>{
            "order": 1816,
            "internalName": "DungWeaponSwordB5",
            "displayName": new GameText("Steel_Axe_V")
        }),
        new SlabItemBase(1817, <SlabItemModel>{
            "order": 1817,
            "internalName": "DungWeaponSwordC1",
            "displayName": new GameText("Royal_Bayonet_I")
        }),
        new SlabItemBase(1818, <SlabItemModel>{
            "order": 1818,
            "internalName": "DungWeaponSwordC2",
            "displayName": new GameText("Royal_Bayonet_II")
        }),
        new SlabItemBase(1819, <SlabItemModel>{
            "order": 1819,
            "internalName": "DungWeaponSwordC3",
            "displayName": new GameText("Royal_Bayonet_III")
        }),
        new SlabItemBase(1820, <SlabItemModel>{
            "order": 1820,
            "internalName": "DungWeaponSwordC4",
            "displayName": new GameText("Royal_Bayonet_IV")
        }),
        new SlabItemBase(1821, <SlabItemModel>{
            "order": 1821,
            "internalName": "DungWeaponSwordC5",
            "displayName": new GameText("Royal_Bayonet_V")
        }),
        new SlabItemBase(1822, <SlabItemModel>{
            "order": 1822,
            "internalName": "DungWeaponSwordD1",
            "displayName": new GameText("Enforced_Slasher_I")
        }),
        new SlabItemBase(1823, <SlabItemModel>{
            "order": 1823,
            "internalName": "DungWeaponSwordD2",
            "displayName": new GameText("Enforced_Slasher_II")
        }),
        new SlabItemBase(1824, <SlabItemModel>{
            "order": 1824,
            "internalName": "DungWeaponSwordD3",
            "displayName": new GameText("Enforced_Slasher_III")
        }),
        new SlabItemBase(1825, <SlabItemModel>{
            "order": 1825,
            "internalName": "DungWeaponSwordD4",
            "displayName": new GameText("Enforced_Slasher_IV")
        }),
        new SlabItemBase(1826, <SlabItemModel>{
            "order": 1826,
            "internalName": "DungWeaponSwordD5",
            "displayName": new GameText("Enforced_Slasher_V")
        }),
        new SlabItemBase(1827, <SlabItemModel>{
            "order": 1827,
            "internalName": "DungWeaponSwordE1",
            "displayName": new GameText("The_Ice_Breaker_I")
        }),
        new SlabItemBase(1828, <SlabItemModel>{
            "order": 1828,
            "internalName": "DungWeaponSwordE2",
            "displayName": new GameText("The_Ice_Breaker_II")
        }),
        new SlabItemBase(1829, <SlabItemModel>{
            "order": 1829,
            "internalName": "DungWeaponSwordE3",
            "displayName": new GameText("The_Ice_Breaker_III")
        }),
        new SlabItemBase(1830, <SlabItemModel>{
            "order": 1830,
            "internalName": "DungWeaponSwordE4",
            "displayName": new GameText("The_Ice_Breaker_IV")
        }),
        new SlabItemBase(1831, <SlabItemModel>{
            "order": 1831,
            "internalName": "DungWeaponSwordE5",
            "displayName": new GameText("The_Ice_Breaker_V")
        }),
        new SlabItemBase(1832, <SlabItemModel>{
            "order": 1832,
            "internalName": "DungWeaponSwordF1",
            "displayName": new GameText("Deuscythe_I")
        }),
        new SlabItemBase(1833, <SlabItemModel>{
            "order": 1833,
            "internalName": "DungWeaponSwordF2",
            "displayName": new GameText("Deuscythe_II")
        }),
        new SlabItemBase(1834, <SlabItemModel>{
            "order": 1834,
            "internalName": "DungWeaponSwordF3",
            "displayName": new GameText("Deuscythe_III")
        }),
        new SlabItemBase(1835, <SlabItemModel>{
            "order": 1835,
            "internalName": "DungWeaponSwordF4",
            "displayName": new GameText("Deuscythe_IV")
        }),
        new SlabItemBase(1836, <SlabItemModel>{
            "order": 1836,
            "internalName": "DungWeaponSwordF5",
            "displayName": new GameText("Deuscythe_V")
        }),
        new SlabItemBase(1837, <SlabItemModel>{
            "order": 1837,
            "internalName": "DungWeaponBowA1",
            "displayName": new GameText("Wooden_Bow_I")
        }),
        new SlabItemBase(1838, <SlabItemModel>{
            "order": 1838,
            "internalName": "DungWeaponBowA2",
            "displayName": new GameText("Wooden_Bow_II")
        }),
        new SlabItemBase(1839, <SlabItemModel>{
            "order": 1839,
            "internalName": "DungWeaponBowA3",
            "displayName": new GameText("Wooden_Bow_III")
        }),
        new SlabItemBase(1840, <SlabItemModel>{
            "order": 1840,
            "internalName": "DungWeaponBowA4",
            "displayName": new GameText("Wooden_Bow_IV")
        }),
        new SlabItemBase(1841, <SlabItemModel>{
            "order": 1841,
            "internalName": "DungWeaponBowA5",
            "displayName": new GameText("Wooden_Bow_V")
        }),
        new SlabItemBase(1842, <SlabItemModel>{
            "order": 1842,
            "internalName": "DungWeaponBowB1",
            "displayName": new GameText("Birch_Longbow_I")
        }),
        new SlabItemBase(1843, <SlabItemModel>{
            "order": 1843,
            "internalName": "DungWeaponBowB2",
            "displayName": new GameText("Birch_Longbow_II")
        }),
        new SlabItemBase(1844, <SlabItemModel>{
            "order": 1844,
            "internalName": "DungWeaponBowB3",
            "displayName": new GameText("Birch_Longbow_III")
        }),
        new SlabItemBase(1845, <SlabItemModel>{
            "order": 1845,
            "internalName": "DungWeaponBowB4",
            "displayName": new GameText("Birch_Longbow_IV")
        }),
        new SlabItemBase(1846, <SlabItemModel>{
            "order": 1846,
            "internalName": "DungWeaponBowB5",
            "displayName": new GameText("Birch_Longbow_V")
        }),
        new SlabItemBase(1847, <SlabItemModel>{
            "order": 1847,
            "internalName": "DungWeaponBowC1",
            "displayName": new GameText("Spiked_Menace_I")
        }),
        new SlabItemBase(1848, <SlabItemModel>{
            "order": 1848,
            "internalName": "DungWeaponBowC2",
            "displayName": new GameText("Spiked_Menace_II")
        }),
        new SlabItemBase(1849, <SlabItemModel>{
            "order": 1849,
            "internalName": "DungWeaponBowC3",
            "displayName": new GameText("Spiked_Menace_III")
        }),
        new SlabItemBase(1850, <SlabItemModel>{
            "order": 1850,
            "internalName": "DungWeaponBowC4",
            "displayName": new GameText("Spiked_Menace_IV")
        }),
        new SlabItemBase(1851, <SlabItemModel>{
            "order": 1851,
            "internalName": "DungWeaponBowC5",
            "displayName": new GameText("Spiked_Menace_V")
        }),
        new SlabItemBase(1852, <SlabItemModel>{
            "order": 1852,
            "internalName": "DungWeaponBowD1",
            "displayName": new GameText("Pharoah_Bow_I")
        }),
        new SlabItemBase(1853, <SlabItemModel>{
            "order": 1853,
            "internalName": "DungWeaponBowD2",
            "displayName": new GameText("Pharoah_Bow_II")
        }),
        new SlabItemBase(1854, <SlabItemModel>{
            "order": 1854,
            "internalName": "DungWeaponBowD3",
            "displayName": new GameText("Pharoah_Bow_III")
        }),
        new SlabItemBase(1855, <SlabItemModel>{
            "order": 1855,
            "internalName": "DungWeaponBowD4",
            "displayName": new GameText("Pharoah_Bow_IV")
        }),
        new SlabItemBase(1856, <SlabItemModel>{
            "order": 1856,
            "internalName": "DungWeaponBowD5",
            "displayName": new GameText("Pharoah_Bow_V")
        }),
        new SlabItemBase(1857, <SlabItemModel>{
            "order": 1857,
            "internalName": "DungWeaponBowE1",
            "displayName": new GameText("Blizzard_Bow_I")
        }),
        new SlabItemBase(1858, <SlabItemModel>{
            "order": 1858,
            "internalName": "DungWeaponBowE2",
            "displayName": new GameText("Blizzard_Bow_II")
        }),
        new SlabItemBase(1859, <SlabItemModel>{
            "order": 1859,
            "internalName": "DungWeaponBowE3",
            "displayName": new GameText("Blizzard_Bow_III")
        }),
        new SlabItemBase(1860, <SlabItemModel>{
            "order": 1860,
            "internalName": "DungWeaponBowE4",
            "displayName": new GameText("Blizzard_Bow_IV")
        }),
        new SlabItemBase(1861, <SlabItemModel>{
            "order": 1861,
            "internalName": "DungWeaponBowE5",
            "displayName": new GameText("Blizzard_Bow_V")
        }),
        new SlabItemBase(1862, <SlabItemModel>{
            "order": 1862,
            "internalName": "DungWeaponBowF1",
            "displayName": new GameText("Blackhole_Bow_I")
        }),
        new SlabItemBase(1863, <SlabItemModel>{
            "order": 1863,
            "internalName": "DungWeaponBowF2",
            "displayName": new GameText("Blackhole_Bow_II")
        }),
        new SlabItemBase(1864, <SlabItemModel>{
            "order": 1864,
            "internalName": "DungWeaponBowF3",
            "displayName": new GameText("Blackhole_Bow_III")
        }),
        new SlabItemBase(1865, <SlabItemModel>{
            "order": 1865,
            "internalName": "DungWeaponBowF4",
            "displayName": new GameText("Blackhole_Bow_IV")
        }),
        new SlabItemBase(1866, <SlabItemModel>{
            "order": 1866,
            "internalName": "DungWeaponBowF5",
            "displayName": new GameText("Blackhole_Bow_V")
        }),
        new SlabItemBase(1867, <SlabItemModel>{
            "order": 1867,
            "internalName": "DungWeaponWandA1",
            "displayName": new GameText("Gnarled_Wand_I")
        }),
        new SlabItemBase(1868, <SlabItemModel>{
            "order": 1868,
            "internalName": "DungWeaponWandA2",
            "displayName": new GameText("Gnarled_Wand_II")
        }),
        new SlabItemBase(1869, <SlabItemModel>{
            "order": 1869,
            "internalName": "DungWeaponWandA3",
            "displayName": new GameText("Gnarled_Wand_III")
        }),
        new SlabItemBase(1870, <SlabItemModel>{
            "order": 1870,
            "internalName": "DungWeaponWandA4",
            "displayName": new GameText("Gnarled_Wand_IV")
        }),
        new SlabItemBase(1871, <SlabItemModel>{
            "order": 1871,
            "internalName": "DungWeaponWandA5",
            "displayName": new GameText("Gnarled_Wand_V")
        }),
        new SlabItemBase(1872, <SlabItemModel>{
            "order": 1872,
            "internalName": "DungWeaponWandB1",
            "displayName": new GameText("Quarterstaff_I")
        }),
        new SlabItemBase(1873, <SlabItemModel>{
            "order": 1873,
            "internalName": "DungWeaponWandB2",
            "displayName": new GameText("Quarterstaff_II")
        }),
        new SlabItemBase(1874, <SlabItemModel>{
            "order": 1874,
            "internalName": "DungWeaponWandB3",
            "displayName": new GameText("Quarterstaff_III")
        }),
        new SlabItemBase(1875, <SlabItemModel>{
            "order": 1875,
            "internalName": "DungWeaponWandB4",
            "displayName": new GameText("Quarterstaff_IV")
        }),
        new SlabItemBase(1876, <SlabItemModel>{
            "order": 1876,
            "internalName": "DungWeaponWandB5",
            "displayName": new GameText("Quarterstaff_V")
        }),
        new SlabItemBase(1877, <SlabItemModel>{
            "order": 1877,
            "internalName": "DungWeaponWandC1",
            "displayName": new GameText("Starlight_I")
        }),
        new SlabItemBase(1878, <SlabItemModel>{
            "order": 1878,
            "internalName": "DungWeaponWandC2",
            "displayName": new GameText("Starlight_II")
        }),
        new SlabItemBase(1879, <SlabItemModel>{
            "order": 1879,
            "internalName": "DungWeaponWandC3",
            "displayName": new GameText("Starlight_III")
        }),
        new SlabItemBase(1880, <SlabItemModel>{
            "order": 1880,
            "internalName": "DungWeaponWandC4",
            "displayName": new GameText("Starlight_IV")
        }),
        new SlabItemBase(1881, <SlabItemModel>{
            "order": 1881,
            "internalName": "DungWeaponWandC5",
            "displayName": new GameText("Starlight_V")
        }),
        new SlabItemBase(1882, <SlabItemModel>{
            "order": 1882,
            "internalName": "DungWeaponWandD1",
            "displayName": new GameText("Crows_Nest_I")
        }),
        new SlabItemBase(1883, <SlabItemModel>{
            "order": 1883,
            "internalName": "DungWeaponWandD2",
            "displayName": new GameText("Crows_Nest_II")
        }),
        new SlabItemBase(1884, <SlabItemModel>{
            "order": 1884,
            "internalName": "DungWeaponWandD3",
            "displayName": new GameText("Crows_Nest_III")
        }),
        new SlabItemBase(1885, <SlabItemModel>{
            "order": 1885,
            "internalName": "DungWeaponWandD4",
            "displayName": new GameText("Crows_Nest_IV")
        }),
        new SlabItemBase(1886, <SlabItemModel>{
            "order": 1886,
            "internalName": "DungWeaponWandD5",
            "displayName": new GameText("Crows_Nest_V")
        }),
        new SlabItemBase(1887, <SlabItemModel>{
            "order": 1887,
            "internalName": "DungWeaponWandE1",
            "displayName": new GameText("Spriggly_Storm_I")
        }),
        new SlabItemBase(1888, <SlabItemModel>{
            "order": 1888,
            "internalName": "DungWeaponWandE2",
            "displayName": new GameText("Spriggly_Storm_II")
        }),
        new SlabItemBase(1889, <SlabItemModel>{
            "order": 1889,
            "internalName": "DungWeaponWandE3",
            "displayName": new GameText("Spriggly_Storm_III")
        }),
        new SlabItemBase(1890, <SlabItemModel>{
            "order": 1890,
            "internalName": "DungWeaponWandE4",
            "displayName": new GameText("Spriggly_Storm_IV")
        }),
        new SlabItemBase(1891, <SlabItemModel>{
            "order": 1891,
            "internalName": "DungWeaponWandE5",
            "displayName": new GameText("Spriggly_Storm_V")
        }),
        new SlabItemBase(1892, <SlabItemModel>{
            "order": 1892,
            "internalName": "DungWeaponWandF1",
            "displayName": new GameText("Grey_Gatsby_I")
        }),
        new SlabItemBase(1893, <SlabItemModel>{
            "order": 1893,
            "internalName": "DungWeaponWandF2",
            "displayName": new GameText("Grey_Gatsby_II")
        }),
        new SlabItemBase(1894, <SlabItemModel>{
            "order": 1894,
            "internalName": "DungWeaponWandF3",
            "displayName": new GameText("Grey_Gatsby_III")
        }),
        new SlabItemBase(1895, <SlabItemModel>{
            "order": 1895,
            "internalName": "DungWeaponWandF4",
            "displayName": new GameText("Grey_Gatsby_IV")
        }),
        new SlabItemBase(1896, <SlabItemModel>{
            "order": 1896,
            "internalName": "DungWeaponWandF5",
            "displayName": new GameText("Grey_Gatsby_V")
        }),
        new SlabItemBase(1897, <SlabItemModel>{
            "order": 1897,
            "internalName": "DungEquipmentHats0",
            "displayName": new GameText("Field_Brim")
        }),
        new SlabItemBase(1898, <SlabItemModel>{
            "order": 1898,
            "internalName": "DungEquipmentHats1",
            "displayName": new GameText("Grassy_Brim")
        }),
        new SlabItemBase(1899, <SlabItemModel>{
            "order": 1899,
            "internalName": "DungEquipmentHats2",
            "displayName": new GameText("Winter_Brim")
        }),
        new SlabItemBase(1900, <SlabItemModel>{
            "order": 1900,
            "internalName": "DungEquipmentHats3",
            "displayName": new GameText("Maize_Brim")
        }),
        new SlabItemBase(1901, <SlabItemModel>{
            "order": 1901,
            "internalName": "DungEquipmentHats4",
            "displayName": new GameText("The_Crow_Perch")
        }),
        new SlabItemBase(1902, <SlabItemModel>{
            "order": 1902,
            "internalName": "DungEquipmentShirt0",
            "displayName": new GameText("White_Tee")
        }),
        new SlabItemBase(1903, <SlabItemModel>{
            "order": 1903,
            "internalName": "DungEquipmentShirt1",
            "displayName": new GameText("Green_Shirt")
        }),
        new SlabItemBase(1904, <SlabItemModel>{
            "order": 1904,
            "internalName": "DungEquipmentShirt2",
            "displayName": new GameText("Blue_Stripe_Tee")
        }),
        new SlabItemBase(1905, <SlabItemModel>{
            "order": 1905,
            "internalName": "DungEquipmentShirt3",
            "displayName": new GameText("Purple_Diagonal|Striped_Shirt")
        }),
        new SlabItemBase(1906, <SlabItemModel>{
            "order": 1906,
            "internalName": "DungEquipmentShirt4",
            "displayName": new GameText("Solar_Shirt")
        }),
        new SlabItemBase(1907, <SlabItemModel>{
            "order": 1907,
            "internalName": "DungEquipmentPants0",
            "displayName": new GameText("Boring_Jeans")
        }),
        new SlabItemBase(1908, <SlabItemModel>{
            "order": 1908,
            "internalName": "DungEquipmentPants1",
            "displayName": new GameText("Camo_Jeans")
        }),
        new SlabItemBase(1909, <SlabItemModel>{
            "order": 1909,
            "internalName": "DungEquipmentPants2",
            "displayName": new GameText("Sandblasted_Jeans")
        }),
        new SlabItemBase(1910, <SlabItemModel>{
            "order": 1910,
            "internalName": "DungEquipmentPants3",
            "displayName": new GameText("Royale_Jeans")
        }),
        new SlabItemBase(1911, <SlabItemModel>{
            "order": 1911,
            "internalName": "DungEquipmentPants4",
            "displayName": new GameText("Pop_Lock_and|Drop_Jeans")
        }),
        new SlabItemBase(1912, <SlabItemModel>{
            "order": 1912,
            "internalName": "DungEquipmentShoes0",
            "displayName": new GameText("Dull_Flops")
        }),
        new SlabItemBase(1913, <SlabItemModel>{
            "order": 1913,
            "internalName": "DungEquipmentShoes1",
            "displayName": new GameText("Flap_Flops")
        }),
        new SlabItemBase(1914, <SlabItemModel>{
            "order": 1914,
            "internalName": "DungEquipmentShoes2",
            "displayName": new GameText("Floop_Floops")
        }),
        new SlabItemBase(1915, <SlabItemModel>{
            "order": 1915,
            "internalName": "DungEquipmentShoes3",
            "displayName": new GameText("Fluppo_Wuppos")
        }),
        new SlabItemBase(1916, <SlabItemModel>{
            "order": 1916,
            "internalName": "DungEquipmentShoes4",
            "displayName": new GameText("Flipper_Snapper|Slipper_Floppers")
        }),
        new SlabItemBase(1917, <SlabItemModel>{
            "order": 1917,
            "internalName": "DungEquipmentPendant0",
            "displayName": new GameText("Quartz_Pendant")
        }),
        new SlabItemBase(1918, <SlabItemModel>{
            "order": 1918,
            "internalName": "DungEquipmentPendant1",
            "displayName": new GameText("Shruck_Stone|Pendant")
        }),
        new SlabItemBase(1919, <SlabItemModel>{
            "order": 1919,
            "internalName": "DungEquipmentPendant2",
            "displayName": new GameText("Skydive_Pendant")
        }),
        new SlabItemBase(1920, <SlabItemModel>{
            "order": 1920,
            "internalName": "DungEquipmentPendant3",
            "displayName": new GameText("Maegatia_Pendant")
        }),
        new SlabItemBase(1921, <SlabItemModel>{
            "order": 1921,
            "internalName": "DungEquipmentPendant4",
            "displayName": new GameText("Lava_Diamond|Double_Pendant")
        }),
        new SlabItemBase(1922, <SlabItemModel>{
            "order": 1922,
            "internalName": "DungEquipmentRings0",
            "displayName": new GameText("Silver_Ring")
        }),
        new SlabItemBase(1923, <SlabItemModel>{
            "order": 1923,
            "internalName": "DungEquipmentRings1",
            "displayName": new GameText("Booger_Ring")
        }),
        new SlabItemBase(1924, <SlabItemModel>{
            "order": 1924,
            "internalName": "DungEquipmentRings2",
            "displayName": new GameText("Cold_Fusion|Rock_Ring")
        }),
        new SlabItemBase(1925, <SlabItemModel>{
            "order": 1925,
            "internalName": "DungEquipmentRings3",
            "displayName": new GameText("Creeper_Peeper|Ring")
        }),
        new SlabItemBase(1926, <SlabItemModel>{
            "order": 1926,
            "internalName": "DungEquipmentRings4",
            "displayName": new GameText("Jewels_of_the|Setting_Sun")
        })    
]
}
