import { DecidedByEnum } from '../enum/decidedByEnum';
import { DisplayNameModel } from '../model/displayNameModel';

export class DisplayNameBase { constructor(public id: string, public data: DisplayNameModel) { } }



export const initDisplayNameRepo = () => {
    return [    
        new DisplayNameBase("item:LockedInvSpace", <DisplayNameModel>{
            "key": "item:LockedInvSpace",
            "namespace": "item",
            "internalName": "LockedInvSpace",
            "displayName": "ERROR",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:COIN", <DisplayNameModel>{
            "key": "item:COIN",
            "namespace": "item",
            "internalName": "COIN",
            "displayName": "Coins",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EXP", <DisplayNameModel>{
            "key": "item:EXP",
            "namespace": "item",
            "internalName": "EXP",
            "displayName": "Exp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Copper", <DisplayNameModel>{
            "key": "item:Copper",
            "namespace": "item",
            "internalName": "Copper",
            "displayName": "Copper Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Iron", <DisplayNameModel>{
            "key": "item:Iron",
            "namespace": "item",
            "internalName": "Iron",
            "displayName": "Iron Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Gold", <DisplayNameModel>{
            "key": "item:Gold",
            "namespace": "item",
            "internalName": "Gold",
            "displayName": "Gold Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Plat", <DisplayNameModel>{
            "key": "item:Plat",
            "namespace": "item",
            "internalName": "Plat",
            "displayName": "Platinum Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Dementia", <DisplayNameModel>{
            "key": "item:Dementia",
            "namespace": "item",
            "internalName": "Dementia",
            "displayName": "Dementia Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Void", <DisplayNameModel>{
            "key": "item:Void",
            "namespace": "item",
            "internalName": "Void",
            "displayName": "Void Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Lustre", <DisplayNameModel>{
            "key": "item:Lustre",
            "namespace": "item",
            "internalName": "Lustre",
            "displayName": "Lustre Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Starfire", <DisplayNameModel>{
            "key": "item:Starfire",
            "namespace": "item",
            "internalName": "Starfire",
            "displayName": "Starfire Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Dreadlo", <DisplayNameModel>{
            "key": "item:Dreadlo",
            "namespace": "item",
            "internalName": "Dreadlo",
            "displayName": "Dreadlo Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Marble", <DisplayNameModel>{
            "key": "item:Marble",
            "namespace": "item",
            "internalName": "Marble",
            "displayName": "Marble Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Godshard", <DisplayNameModel>{
            "key": "item:Godshard",
            "namespace": "item",
            "internalName": "Godshard",
            "displayName": "Godshard Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Prehistrium", <DisplayNameModel>{
            "key": "item:Prehistrium",
            "namespace": "item",
            "internalName": "Prehistrium",
            "displayName": "Prehistrium Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore1", <DisplayNameModel>{
            "key": "item:Ore1",
            "namespace": "item",
            "internalName": "Ore1",
            "displayName": "Sparkie Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore2", <DisplayNameModel>{
            "key": "item:Ore2",
            "namespace": "item",
            "internalName": "Ore2",
            "displayName": "Flintil Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore3", <DisplayNameModel>{
            "key": "item:Ore3",
            "namespace": "item",
            "internalName": "Ore3",
            "displayName": "Lunarite Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore4", <DisplayNameModel>{
            "key": "item:Ore4",
            "namespace": "item",
            "internalName": "Ore4",
            "displayName": "Celestium Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore5", <DisplayNameModel>{
            "key": "item:Ore5",
            "namespace": "item",
            "internalName": "Ore5",
            "displayName": "Faberge Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore6", <DisplayNameModel>{
            "key": "item:Ore6",
            "namespace": "item",
            "internalName": "Ore6",
            "displayName": "Vampirium Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore7", <DisplayNameModel>{
            "key": "item:Ore7",
            "namespace": "item",
            "internalName": "Ore7",
            "displayName": "Glausse Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore8", <DisplayNameModel>{
            "key": "item:Ore8",
            "namespace": "item",
            "internalName": "Ore8",
            "displayName": "Evermere Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore9", <DisplayNameModel>{
            "key": "item:Ore9",
            "namespace": "item",
            "internalName": "Ore9",
            "displayName": "Molt Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore10", <DisplayNameModel>{
            "key": "item:Ore10",
            "namespace": "item",
            "internalName": "Ore10",
            "displayName": "Bauble Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore11", <DisplayNameModel>{
            "key": "item:Ore11",
            "namespace": "item",
            "internalName": "Ore11",
            "displayName": "Gemerald Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore12", <DisplayNameModel>{
            "key": "item:Ore12",
            "namespace": "item",
            "internalName": "Ore12",
            "displayName": "Topazium Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore13", <DisplayNameModel>{
            "key": "item:Ore13",
            "namespace": "item",
            "internalName": "Ore13",
            "displayName": "Quartz Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore14", <DisplayNameModel>{
            "key": "item:Ore14",
            "namespace": "item",
            "internalName": "Ore14",
            "displayName": "Behemoure Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Motherlode", <DisplayNameModel>{
            "key": "item:Motherlode",
            "namespace": "item",
            "internalName": "Motherlode",
            "displayName": "Motherlode Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug14", <DisplayNameModel>{
            "key": "item:Bug14",
            "namespace": "item",
            "internalName": "Bug14",
            "displayName": "Fractal Fly",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MotherlodeTREE", <DisplayNameModel>{
            "key": "item:MotherlodeTREE",
            "namespace": "item",
            "internalName": "MotherlodeTREE",
            "displayName": "Everlog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish14", <DisplayNameModel>{
            "key": "item:Fish14",
            "namespace": "item",
            "internalName": "Fish14",
            "displayName": "Trench fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CopperBar", <DisplayNameModel>{
            "key": "item:CopperBar",
            "namespace": "item",
            "internalName": "CopperBar",
            "displayName": "Copper Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:IronBar", <DisplayNameModel>{
            "key": "item:IronBar",
            "namespace": "item",
            "internalName": "IronBar",
            "displayName": "Iron Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GoldBar", <DisplayNameModel>{
            "key": "item:GoldBar",
            "namespace": "item",
            "internalName": "GoldBar",
            "displayName": "Gold Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PlatBar", <DisplayNameModel>{
            "key": "item:PlatBar",
            "namespace": "item",
            "internalName": "PlatBar",
            "displayName": "Platinum Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DementiaBar", <DisplayNameModel>{
            "key": "item:DementiaBar",
            "namespace": "item",
            "internalName": "DementiaBar",
            "displayName": "Dementia Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:VoidBar", <DisplayNameModel>{
            "key": "item:VoidBar",
            "namespace": "item",
            "internalName": "VoidBar",
            "displayName": "Void Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LustreBar", <DisplayNameModel>{
            "key": "item:LustreBar",
            "namespace": "item",
            "internalName": "LustreBar",
            "displayName": "Lustre Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StarfireBar", <DisplayNameModel>{
            "key": "item:StarfireBar",
            "namespace": "item",
            "internalName": "StarfireBar",
            "displayName": "Starfire Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DreadloBar", <DisplayNameModel>{
            "key": "item:DreadloBar",
            "namespace": "item",
            "internalName": "DreadloBar",
            "displayName": "Dreadlo Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GodshardBar", <DisplayNameModel>{
            "key": "item:GodshardBar",
            "namespace": "item",
            "internalName": "GodshardBar",
            "displayName": "Godshard Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MarbleBar", <DisplayNameModel>{
            "key": "item:MarbleBar",
            "namespace": "item",
            "internalName": "MarbleBar",
            "displayName": "Marble Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PrehistriumBar", <DisplayNameModel>{
            "key": "item:PrehistriumBar",
            "namespace": "item",
            "internalName": "PrehistriumBar",
            "displayName": "Prehistrium Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore1Bar", <DisplayNameModel>{
            "key": "item:Ore1Bar",
            "namespace": "item",
            "internalName": "Ore1Bar",
            "displayName": "Sparkie Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore2Bar", <DisplayNameModel>{
            "key": "item:Ore2Bar",
            "namespace": "item",
            "internalName": "Ore2Bar",
            "displayName": "Flintil Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore3Bar", <DisplayNameModel>{
            "key": "item:Ore3Bar",
            "namespace": "item",
            "internalName": "Ore3Bar",
            "displayName": "Lunarite Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore4Bar", <DisplayNameModel>{
            "key": "item:Ore4Bar",
            "namespace": "item",
            "internalName": "Ore4Bar",
            "displayName": "Celestium Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore5Bar", <DisplayNameModel>{
            "key": "item:Ore5Bar",
            "namespace": "item",
            "internalName": "Ore5Bar",
            "displayName": "Faberge Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore6Bar", <DisplayNameModel>{
            "key": "item:Ore6Bar",
            "namespace": "item",
            "internalName": "Ore6Bar",
            "displayName": "Vampirium Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore7Bar", <DisplayNameModel>{
            "key": "item:Ore7Bar",
            "namespace": "item",
            "internalName": "Ore7Bar",
            "displayName": "Glausse Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore8Bar", <DisplayNameModel>{
            "key": "item:Ore8Bar",
            "namespace": "item",
            "internalName": "Ore8Bar",
            "displayName": "Evermere Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore9Bar", <DisplayNameModel>{
            "key": "item:Ore9Bar",
            "namespace": "item",
            "internalName": "Ore9Bar",
            "displayName": "Molt Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore10Bar", <DisplayNameModel>{
            "key": "item:Ore10Bar",
            "namespace": "item",
            "internalName": "Ore10Bar",
            "displayName": "Bauble Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore11Bar", <DisplayNameModel>{
            "key": "item:Ore11Bar",
            "namespace": "item",
            "internalName": "Ore11Bar",
            "displayName": "Gemerald Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore12Bar", <DisplayNameModel>{
            "key": "item:Ore12Bar",
            "namespace": "item",
            "internalName": "Ore12Bar",
            "displayName": "Topazium Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore13Bar", <DisplayNameModel>{
            "key": "item:Ore13Bar",
            "namespace": "item",
            "internalName": "Ore13Bar",
            "displayName": "Quartz Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ore14Bar", <DisplayNameModel>{
            "key": "item:Ore14Bar",
            "namespace": "item",
            "internalName": "Ore14Bar",
            "displayName": "Behemoure Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:OilBarrel1", <DisplayNameModel>{
            "key": "item:OilBarrel1",
            "namespace": "item",
            "internalName": "OilBarrel1",
            "displayName": "Crude Oil",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:OilBarrel2", <DisplayNameModel>{
            "key": "item:OilBarrel2",
            "namespace": "item",
            "internalName": "OilBarrel2",
            "displayName": "Toxic Sludge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:OilBarrel3", <DisplayNameModel>{
            "key": "item:OilBarrel3",
            "namespace": "item",
            "internalName": "OilBarrel3",
            "displayName": "Radioactive Waste",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:OilBarrel4", <DisplayNameModel>{
            "key": "item:OilBarrel4",
            "namespace": "item",
            "internalName": "OilBarrel4",
            "displayName": "Glumlee's Special Tutorial Oil",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:OilBarrel5", <DisplayNameModel>{
            "key": "item:OilBarrel5",
            "namespace": "item",
            "internalName": "OilBarrel5",
            "displayName": "Eco Friendly Oil",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:OilBarrel6", <DisplayNameModel>{
            "key": "item:OilBarrel6",
            "namespace": "item",
            "internalName": "OilBarrel6",
            "displayName": "Magma Barrel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:OilBarrel7", <DisplayNameModel>{
            "key": "item:OilBarrel7",
            "namespace": "item",
            "internalName": "OilBarrel7",
            "displayName": "Plasma Barrel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:OakTree", <DisplayNameModel>{
            "key": "item:OakTree",
            "namespace": "item",
            "internalName": "OakTree",
            "displayName": "Oak Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BirchTree", <DisplayNameModel>{
            "key": "item:BirchTree",
            "namespace": "item",
            "internalName": "BirchTree",
            "displayName": "Bleach Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:JungleTree", <DisplayNameModel>{
            "key": "item:JungleTree",
            "namespace": "item",
            "internalName": "JungleTree",
            "displayName": "Jungle Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ForestTree", <DisplayNameModel>{
            "key": "item:ForestTree",
            "namespace": "item",
            "internalName": "ForestTree",
            "displayName": "Forest Fibres",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ToiletTree", <DisplayNameModel>{
            "key": "item:ToiletTree",
            "namespace": "item",
            "internalName": "ToiletTree",
            "displayName": "Potty Rolls",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PalmTree", <DisplayNameModel>{
            "key": "item:PalmTree",
            "namespace": "item",
            "internalName": "PalmTree",
            "displayName": "Tropilogs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StumpTree", <DisplayNameModel>{
            "key": "item:StumpTree",
            "namespace": "item",
            "internalName": "StumpTree",
            "displayName": "Veiny Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SaharanFoal", <DisplayNameModel>{
            "key": "item:SaharanFoal",
            "namespace": "item",
            "internalName": "SaharanFoal",
            "displayName": "Tundra Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree7", <DisplayNameModel>{
            "key": "item:Tree7",
            "namespace": "item",
            "internalName": "Tree7",
            "displayName": "Wispy Lumber",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:AlienTree", <DisplayNameModel>{
            "key": "item:AlienTree",
            "namespace": "item",
            "internalName": "AlienTree",
            "displayName": "Alien Hive Chunk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree8", <DisplayNameModel>{
            "key": "item:Tree8",
            "namespace": "item",
            "internalName": "Tree8",
            "displayName": "Cubed Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree9", <DisplayNameModel>{
            "key": "item:Tree9",
            "namespace": "item",
            "internalName": "Tree9",
            "displayName": "Maple Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree10", <DisplayNameModel>{
            "key": "item:Tree10",
            "namespace": "item",
            "internalName": "Tree10",
            "displayName": "Dandielogs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree11", <DisplayNameModel>{
            "key": "item:Tree11",
            "namespace": "item",
            "internalName": "Tree11",
            "displayName": "Willow Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree12", <DisplayNameModel>{
            "key": "item:Tree12",
            "namespace": "item",
            "internalName": "Tree12",
            "displayName": "Bamboo Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree13", <DisplayNameModel>{
            "key": "item:Tree13",
            "namespace": "item",
            "internalName": "Tree13",
            "displayName": "Effervescent Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree14", <DisplayNameModel>{
            "key": "item:Tree14",
            "namespace": "item",
            "internalName": "Tree14",
            "displayName": "Seaweed Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Leaf1", <DisplayNameModel>{
            "key": "item:Leaf1",
            "namespace": "item",
            "internalName": "Leaf1",
            "displayName": "Grass Leaf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Leaf2", <DisplayNameModel>{
            "key": "item:Leaf2",
            "namespace": "item",
            "internalName": "Leaf2",
            "displayName": "Twisty Leaf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Leaf3", <DisplayNameModel>{
            "key": "item:Leaf3",
            "namespace": "item",
            "internalName": "Leaf3",
            "displayName": "Arctic Leaf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Leaf4", <DisplayNameModel>{
            "key": "item:Leaf4",
            "namespace": "item",
            "internalName": "Leaf4",
            "displayName": "Galactic Leaf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Leaf5", <DisplayNameModel>{
            "key": "item:Leaf5",
            "namespace": "item",
            "internalName": "Leaf5",
            "displayName": "Magma Leaf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Leaf6", <DisplayNameModel>{
            "key": "item:Leaf6",
            "namespace": "item",
            "internalName": "Leaf6",
            "displayName": "Spirit Leaf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FillerMaterial", <DisplayNameModel>{
            "key": "item:FillerMaterial",
            "namespace": "item",
            "internalName": "FillerMaterial",
            "displayName": "Not Yet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish1", <DisplayNameModel>{
            "key": "item:Fish1",
            "namespace": "item",
            "internalName": "Fish1",
            "displayName": "Goldfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish2", <DisplayNameModel>{
            "key": "item:Fish2",
            "namespace": "item",
            "internalName": "Fish2",
            "displayName": "Hermit Can",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish3", <DisplayNameModel>{
            "key": "item:Fish3",
            "namespace": "item",
            "internalName": "Fish3",
            "displayName": "Jellyfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish4", <DisplayNameModel>{
            "key": "item:Fish4",
            "namespace": "item",
            "internalName": "Fish4",
            "displayName": "Bloach",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish5", <DisplayNameModel>{
            "key": "item:Fish5",
            "namespace": "item",
            "internalName": "Fish5",
            "displayName": "Skelefish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish6", <DisplayNameModel>{
            "key": "item:Fish6",
            "namespace": "item",
            "internalName": "Fish6",
            "displayName": "Sand Shark",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish7", <DisplayNameModel>{
            "key": "item:Fish7",
            "namespace": "item",
            "internalName": "Fish7",
            "displayName": "Manta Ray",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish8", <DisplayNameModel>{
            "key": "item:Fish8",
            "namespace": "item",
            "internalName": "Fish8",
            "displayName": "Kraken",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish9", <DisplayNameModel>{
            "key": "item:Fish9",
            "namespace": "item",
            "internalName": "Fish9",
            "displayName": "Icefish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish10", <DisplayNameModel>{
            "key": "item:Fish10",
            "namespace": "item",
            "internalName": "Fish10",
            "displayName": "Shellfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish11", <DisplayNameModel>{
            "key": "item:Fish11",
            "namespace": "item",
            "internalName": "Fish11",
            "displayName": "Jumbo Shrimp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish12", <DisplayNameModel>{
            "key": "item:Fish12",
            "namespace": "item",
            "internalName": "Fish12",
            "displayName": "Caulifish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish13", <DisplayNameModel>{
            "key": "item:Fish13",
            "namespace": "item",
            "internalName": "Fish13",
            "displayName": "Equinox Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug1", <DisplayNameModel>{
            "key": "item:Bug1",
            "namespace": "item",
            "internalName": "Bug1",
            "displayName": "Fly",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug2", <DisplayNameModel>{
            "key": "item:Bug2",
            "namespace": "item",
            "internalName": "Bug2",
            "displayName": "Butterfly",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug3", <DisplayNameModel>{
            "key": "item:Bug3",
            "namespace": "item",
            "internalName": "Bug3",
            "displayName": "Sentient Cereal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug4", <DisplayNameModel>{
            "key": "item:Bug4",
            "namespace": "item",
            "internalName": "Bug4",
            "displayName": "Fruitfly",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug5", <DisplayNameModel>{
            "key": "item:Bug5",
            "namespace": "item",
            "internalName": "Bug5",
            "displayName": "Mosquisnow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug6", <DisplayNameModel>{
            "key": "item:Bug6",
            "namespace": "item",
            "internalName": "Bug6",
            "displayName": "Flycicle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug7", <DisplayNameModel>{
            "key": "item:Bug7",
            "namespace": "item",
            "internalName": "Bug7",
            "displayName": "Worker Bee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug8", <DisplayNameModel>{
            "key": "item:Bug8",
            "namespace": "item",
            "internalName": "Bug8",
            "displayName": "Fairy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug9", <DisplayNameModel>{
            "key": "item:Bug9",
            "namespace": "item",
            "internalName": "Bug9",
            "displayName": "Scarab",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug10", <DisplayNameModel>{
            "key": "item:Bug10",
            "namespace": "item",
            "internalName": "Bug10",
            "displayName": "Dust Mote",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug11", <DisplayNameModel>{
            "key": "item:Bug11",
            "namespace": "item",
            "internalName": "Bug11",
            "displayName": "Dream Particulate",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug12", <DisplayNameModel>{
            "key": "item:Bug12",
            "namespace": "item",
            "internalName": "Bug12",
            "displayName": "Ladybug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug13", <DisplayNameModel>{
            "key": "item:Bug13",
            "namespace": "item",
            "internalName": "Bug13",
            "displayName": "Firefly",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bug15", <DisplayNameModel>{
            "key": "item:Bug15",
            "namespace": "item",
            "internalName": "Bug15",
            "displayName": "Litterbug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter1", <DisplayNameModel>{
            "key": "item:Critter1",
            "namespace": "item",
            "internalName": "Critter1",
            "displayName": "Froge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter1A", <DisplayNameModel>{
            "key": "item:Critter1A",
            "namespace": "item",
            "internalName": "Critter1A",
            "displayName": "Poison Froge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter2", <DisplayNameModel>{
            "key": "item:Critter2",
            "namespace": "item",
            "internalName": "Critter2",
            "displayName": "Crabbo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter2A", <DisplayNameModel>{
            "key": "item:Critter2A",
            "namespace": "item",
            "internalName": "Critter2A",
            "displayName": "Mutant Crabbo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter3", <DisplayNameModel>{
            "key": "item:Critter3",
            "namespace": "item",
            "internalName": "Critter3",
            "displayName": "Scorpie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter3A", <DisplayNameModel>{
            "key": "item:Critter3A",
            "namespace": "item",
            "internalName": "Critter3A",
            "displayName": "Crescent Scorpie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter4", <DisplayNameModel>{
            "key": "item:Critter4",
            "namespace": "item",
            "internalName": "Critter4",
            "displayName": "Mousey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter4A", <DisplayNameModel>{
            "key": "item:Critter4A",
            "namespace": "item",
            "internalName": "Critter4A",
            "displayName": "Nakeo Moleo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter5", <DisplayNameModel>{
            "key": "item:Critter5",
            "namespace": "item",
            "internalName": "Critter5",
            "displayName": "Owlio",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter5A", <DisplayNameModel>{
            "key": "item:Critter5A",
            "namespace": "item",
            "internalName": "Critter5A",
            "displayName": "Minervowl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter6", <DisplayNameModel>{
            "key": "item:Critter6",
            "namespace": "item",
            "internalName": "Critter6",
            "displayName": "Pingy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter6A", <DisplayNameModel>{
            "key": "item:Critter6A",
            "namespace": "item",
            "internalName": "Critter6A",
            "displayName": "Eternal Lord of The Undying Ember",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter7", <DisplayNameModel>{
            "key": "item:Critter7",
            "namespace": "item",
            "internalName": "Critter7",
            "displayName": "Bunny",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter7A", <DisplayNameModel>{
            "key": "item:Critter7A",
            "namespace": "item",
            "internalName": "Critter7A",
            "displayName": "Purbunni",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter8", <DisplayNameModel>{
            "key": "item:Critter8",
            "namespace": "item",
            "internalName": "Critter8",
            "displayName": "Dung Beat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter8A", <DisplayNameModel>{
            "key": "item:Critter8A",
            "namespace": "item",
            "internalName": "Critter8A",
            "displayName": "Jade Scarab",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter9", <DisplayNameModel>{
            "key": "item:Critter9",
            "namespace": "item",
            "internalName": "Critter9",
            "displayName": "Honker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter9A", <DisplayNameModel>{
            "key": "item:Critter9A",
            "namespace": "item",
            "internalName": "Critter9A",
            "displayName": "Diamond Duck",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter10", <DisplayNameModel>{
            "key": "item:Critter10",
            "namespace": "item",
            "internalName": "Critter10",
            "displayName": "Blobfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter10A", <DisplayNameModel>{
            "key": "item:Critter10A",
            "namespace": "item",
            "internalName": "Critter10A",
            "displayName": "Voodofish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter11", <DisplayNameModel>{
            "key": "item:Critter11",
            "namespace": "item",
            "internalName": "Critter11",
            "displayName": "Tuttle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Critter11A", <DisplayNameModel>{
            "key": "item:Critter11A",
            "namespace": "item",
            "internalName": "Critter11A",
            "displayName": "Tottoise",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Soul1", <DisplayNameModel>{
            "key": "item:Soul1",
            "namespace": "item",
            "internalName": "Soul1",
            "displayName": "Forest Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Soul2", <DisplayNameModel>{
            "key": "item:Soul2",
            "namespace": "item",
            "internalName": "Soul2",
            "displayName": "Dune Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Soul3", <DisplayNameModel>{
            "key": "item:Soul3",
            "namespace": "item",
            "internalName": "Soul3",
            "displayName": "Rooted Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Soul4", <DisplayNameModel>{
            "key": "item:Soul4",
            "namespace": "item",
            "internalName": "Soul4",
            "displayName": "Frigid Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Soul5", <DisplayNameModel>{
            "key": "item:Soul5",
            "namespace": "item",
            "internalName": "Soul5",
            "displayName": "Squishy Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Soul6", <DisplayNameModel>{
            "key": "item:Soul6",
            "namespace": "item",
            "internalName": "Soul6",
            "displayName": "Oozie Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Soul7", <DisplayNameModel>{
            "key": "item:Soul7",
            "namespace": "item",
            "internalName": "Soul7",
            "displayName": "Breezy Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Soul8", <DisplayNameModel>{
            "key": "item:Soul8",
            "namespace": "item",
            "internalName": "Soul8",
            "displayName": "Deepsea Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spelunking0", <DisplayNameModel>{
            "key": "item:Spelunking0",
            "namespace": "item",
            "internalName": "Spelunking0",
            "displayName": "Chapter One 'The Fear Within'",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spelunking1", <DisplayNameModel>{
            "key": "item:Spelunking1",
            "namespace": "item",
            "internalName": "Spelunking1",
            "displayName": "Chapter Two 'Decay Surrounds'",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spelunking2", <DisplayNameModel>{
            "key": "item:Spelunking2",
            "namespace": "item",
            "internalName": "Spelunking2",
            "displayName": "Chapter Three 'This is Gospel'",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spelunking3", <DisplayNameModel>{
            "key": "item:Spelunking3",
            "namespace": "item",
            "internalName": "Spelunking3",
            "displayName": "Chapter Four 'No Escape'",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spelunking4", <DisplayNameModel>{
            "key": "item:Spelunking4",
            "namespace": "item",
            "internalName": "Spelunking4",
            "displayName": "Chapter Five 'Sunken Plunder'",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spelunking5", <DisplayNameModel>{
            "key": "item:Spelunking5",
            "namespace": "item",
            "internalName": "Spelunking5",
            "displayName": "Chapter Six 'Kelp Primeval'",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spelunking6", <DisplayNameModel>{
            "key": "item:Spelunking6",
            "namespace": "item",
            "internalName": "Spelunking6",
            "displayName": "Chapter Seven 'Burning Crusade'",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats1", <DisplayNameModel>{
            "key": "item:EquipmentHats1",
            "namespace": "item",
            "internalName": "EquipmentHats1",
            "displayName": "Farmer Brim",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj15", <DisplayNameModel>{
            "key": "item:TestObj15",
            "namespace": "item",
            "internalName": "TestObj15",
            "displayName": "Slime Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHatsBeg1", <DisplayNameModel>{
            "key": "item:EquipmentHatsBeg1",
            "namespace": "item",
            "internalName": "EquipmentHatsBeg1",
            "displayName": "Ice Cream Sundae",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats61", <DisplayNameModel>{
            "key": "item:EquipmentHats61",
            "namespace": "item",
            "internalName": "EquipmentHats61",
            "displayName": "Mark of Member",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats15", <DisplayNameModel>{
            "key": "item:EquipmentHats15",
            "namespace": "item",
            "internalName": "EquipmentHats15",
            "displayName": "Leather Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats5", <DisplayNameModel>{
            "key": "item:EquipmentHats5",
            "namespace": "item",
            "internalName": "EquipmentHats5",
            "displayName": "White Headband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats6", <DisplayNameModel>{
            "key": "item:EquipmentHats6",
            "namespace": "item",
            "internalName": "EquipmentHats6",
            "displayName": "Green Headband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats7", <DisplayNameModel>{
            "key": "item:EquipmentHats7",
            "namespace": "item",
            "internalName": "EquipmentHats7",
            "displayName": "Red Headband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats8", <DisplayNameModel>{
            "key": "item:EquipmentHats8",
            "namespace": "item",
            "internalName": "EquipmentHats8",
            "displayName": "Purple Tupacband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats9", <DisplayNameModel>{
            "key": "item:EquipmentHats9",
            "namespace": "item",
            "internalName": "EquipmentHats9",
            "displayName": "Yellow Headband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats10", <DisplayNameModel>{
            "key": "item:EquipmentHats10",
            "namespace": "item",
            "internalName": "EquipmentHats10",
            "displayName": "Pink Headband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats11", <DisplayNameModel>{
            "key": "item:EquipmentHats11",
            "namespace": "item",
            "internalName": "EquipmentHats11",
            "displayName": "Grey Beret",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats12", <DisplayNameModel>{
            "key": "item:EquipmentHats12",
            "namespace": "item",
            "internalName": "EquipmentHats12",
            "displayName": "Traffic Cone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats13", <DisplayNameModel>{
            "key": "item:EquipmentHats13",
            "namespace": "item",
            "internalName": "EquipmentHats13",
            "displayName": "Propeller Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats14", <DisplayNameModel>{
            "key": "item:EquipmentHats14",
            "namespace": "item",
            "internalName": "EquipmentHats14",
            "displayName": "Baseball Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj14", <DisplayNameModel>{
            "key": "item:TestObj14",
            "namespace": "item",
            "internalName": "TestObj14",
            "displayName": "Trojan Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj16", <DisplayNameModel>{
            "key": "item:TestObj16",
            "namespace": "item",
            "internalName": "TestObj16",
            "displayName": "Demon Horns",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats4Choppin", <DisplayNameModel>{
            "key": "item:EquipmentHats4Choppin",
            "namespace": "item",
            "internalName": "EquipmentHats4Choppin",
            "displayName": "Stump Prop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats17", <DisplayNameModel>{
            "key": "item:EquipmentHats17",
            "namespace": "item",
            "internalName": "EquipmentHats17",
            "displayName": "Copper Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats18", <DisplayNameModel>{
            "key": "item:EquipmentHats18",
            "namespace": "item",
            "internalName": "EquipmentHats18",
            "displayName": "Iron Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats28", <DisplayNameModel>{
            "key": "item:EquipmentHats28",
            "namespace": "item",
            "internalName": "EquipmentHats28",
            "displayName": "Gold Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats22", <DisplayNameModel>{
            "key": "item:EquipmentHats22",
            "namespace": "item",
            "internalName": "EquipmentHats22",
            "displayName": "Amarok Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats19", <DisplayNameModel>{
            "key": "item:EquipmentHats19",
            "namespace": "item",
            "internalName": "EquipmentHats19",
            "displayName": "Platinum Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats53", <DisplayNameModel>{
            "key": "item:EquipmentHats53",
            "namespace": "item",
            "internalName": "EquipmentHats53",
            "displayName": "Dementia Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats52", <DisplayNameModel>{
            "key": "item:EquipmentHats52",
            "namespace": "item",
            "internalName": "EquipmentHats52",
            "displayName": "Efaunt Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats54", <DisplayNameModel>{
            "key": "item:EquipmentHats54",
            "namespace": "item",
            "internalName": "EquipmentHats54",
            "displayName": "Void Imperium Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats68", <DisplayNameModel>{
            "key": "item:EquipmentHats68",
            "namespace": "item",
            "internalName": "EquipmentHats68",
            "displayName": "Chizoar Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats70", <DisplayNameModel>{
            "key": "item:EquipmentHats70",
            "namespace": "item",
            "internalName": "EquipmentHats70",
            "displayName": "Lustre Veil",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats71", <DisplayNameModel>{
            "key": "item:EquipmentHats71",
            "namespace": "item",
            "internalName": "EquipmentHats71",
            "displayName": "Diabolical Headcase",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats74", <DisplayNameModel>{
            "key": "item:EquipmentHats74",
            "namespace": "item",
            "internalName": "EquipmentHats74",
            "displayName": "Thin Veil of The Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats77", <DisplayNameModel>{
            "key": "item:EquipmentHats77",
            "namespace": "item",
            "internalName": "EquipmentHats77",
            "displayName": "Magma Core Headdress",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats83", <DisplayNameModel>{
            "key": "item:EquipmentHats83",
            "namespace": "item",
            "internalName": "EquipmentHats83",
            "displayName": "Skulled Helmet of the Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats105", <DisplayNameModel>{
            "key": "item:EquipmentHats105",
            "namespace": "item",
            "internalName": "EquipmentHats105",
            "displayName": "Marbiglass Headdress",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats106", <DisplayNameModel>{
            "key": "item:EquipmentHats106",
            "namespace": "item",
            "internalName": "EquipmentHats106",
            "displayName": "Crown of the Gods",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats119", <DisplayNameModel>{
            "key": "item:EquipmentHats119",
            "namespace": "item",
            "internalName": "EquipmentHats119",
            "displayName": "Emperor Kabuto",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats123", <DisplayNameModel>{
            "key": "item:EquipmentHats123",
            "namespace": "item",
            "internalName": "EquipmentHats123",
            "displayName": "Prehistoric Battlehair",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats151", <DisplayNameModel>{
            "key": "item:EquipmentHats151",
            "namespace": "item",
            "internalName": "EquipmentHats151",
            "displayName": "Brimstone Fullhelm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats84", <DisplayNameModel>{
            "key": "item:EquipmentHats84",
            "namespace": "item",
            "internalName": "EquipmentHats84",
            "displayName": "The Crow Perch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats21", <DisplayNameModel>{
            "key": "item:EquipmentHats21",
            "namespace": "item",
            "internalName": "EquipmentHats21",
            "displayName": "Birthday Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats23", <DisplayNameModel>{
            "key": "item:EquipmentHats23",
            "namespace": "item",
            "internalName": "EquipmentHats23",
            "displayName": "Farmer Brimer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats24", <DisplayNameModel>{
            "key": "item:EquipmentHats24",
            "namespace": "item",
            "internalName": "EquipmentHats24",
            "displayName": "Farmer Brimest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats25", <DisplayNameModel>{
            "key": "item:EquipmentHats25",
            "namespace": "item",
            "internalName": "EquipmentHats25",
            "displayName": "Bored Beanie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats107", <DisplayNameModel>{
            "key": "item:EquipmentHats107",
            "namespace": "item",
            "internalName": "EquipmentHats107",
            "displayName": "Shiny Bored Beanie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats2", <DisplayNameModel>{
            "key": "item:EquipmentHats2",
            "namespace": "item",
            "internalName": "EquipmentHats2",
            "displayName": "Royal Turban",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats27", <DisplayNameModel>{
            "key": "item:EquipmentHats27",
            "namespace": "item",
            "internalName": "EquipmentHats27",
            "displayName": "Paper Boat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats29", <DisplayNameModel>{
            "key": "item:EquipmentHats29",
            "namespace": "item",
            "internalName": "EquipmentHats29",
            "displayName": "Alien Headband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats30", <DisplayNameModel>{
            "key": "item:EquipmentHats30",
            "namespace": "item",
            "internalName": "EquipmentHats30",
            "displayName": "Cowbo Galloneer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats39", <DisplayNameModel>{
            "key": "item:EquipmentHats39",
            "namespace": "item",
            "internalName": "EquipmentHats39",
            "displayName": "Grandma Disguise",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats42", <DisplayNameModel>{
            "key": "item:EquipmentHats42",
            "namespace": "item",
            "internalName": "EquipmentHats42",
            "displayName": "Santa Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats111", <DisplayNameModel>{
            "key": "item:EquipmentHats111",
            "namespace": "item",
            "internalName": "EquipmentHats111",
            "displayName": "Epic Santa Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats44", <DisplayNameModel>{
            "key": "item:EquipmentHats44",
            "namespace": "item",
            "internalName": "EquipmentHats44",
            "displayName": "Jar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats51", <DisplayNameModel>{
            "key": "item:EquipmentHats51",
            "namespace": "item",
            "internalName": "EquipmentHats51",
            "displayName": "Big Pretty Bow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats55", <DisplayNameModel>{
            "key": "item:EquipmentHats55",
            "namespace": "item",
            "internalName": "EquipmentHats55",
            "displayName": "Steam Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats108", <DisplayNameModel>{
            "key": "item:EquipmentHats108",
            "namespace": "item",
            "internalName": "EquipmentHats108",
            "displayName": "3rd Anniversary Ice Cream Topper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats56", <DisplayNameModel>{
            "key": "item:EquipmentHats56",
            "namespace": "item",
            "internalName": "EquipmentHats56",
            "displayName": "Bunny Ears",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats63", <DisplayNameModel>{
            "key": "item:EquipmentHats63",
            "namespace": "item",
            "internalName": "EquipmentHats63",
            "displayName": "Summer Shell",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats64", <DisplayNameModel>{
            "key": "item:EquipmentHats64",
            "namespace": "item",
            "internalName": "EquipmentHats64",
            "displayName": "Nuget Cake Fedora",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats66", <DisplayNameModel>{
            "key": "item:EquipmentHats66",
            "namespace": "item",
            "internalName": "EquipmentHats66",
            "displayName": "Honker Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats67", <DisplayNameModel>{
            "key": "item:EquipmentHats67",
            "namespace": "item",
            "internalName": "EquipmentHats67",
            "displayName": "Acorn Topper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats72", <DisplayNameModel>{
            "key": "item:EquipmentHats72",
            "namespace": "item",
            "internalName": "EquipmentHats72",
            "displayName": "Nondescript Game Show Host Hair",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats73", <DisplayNameModel>{
            "key": "item:EquipmentHats73",
            "namespace": "item",
            "internalName": "EquipmentHats73",
            "displayName": "Engineer Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats75", <DisplayNameModel>{
            "key": "item:EquipmentHats75",
            "namespace": "item",
            "internalName": "EquipmentHats75",
            "displayName": "Apple Launch Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats76", <DisplayNameModel>{
            "key": "item:EquipmentHats76",
            "namespace": "item",
            "internalName": "EquipmentHats76",
            "displayName": "Funny Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats78", <DisplayNameModel>{
            "key": "item:EquipmentHats78",
            "namespace": "item",
            "internalName": "EquipmentHats78",
            "displayName": "Meteorhead",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats79", <DisplayNameModel>{
            "key": "item:EquipmentHats79",
            "namespace": "item",
            "internalName": "EquipmentHats79",
            "displayName": "Ice Guard Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats20", <DisplayNameModel>{
            "key": "item:EquipmentHats20",
            "namespace": "item",
            "internalName": "EquipmentHats20",
            "displayName": "Militia Helm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj13", <DisplayNameModel>{
            "key": "item:TestObj13",
            "namespace": "item",
            "internalName": "TestObj13",
            "displayName": "Viking Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats58", <DisplayNameModel>{
            "key": "item:EquipmentHats58",
            "namespace": "item",
            "internalName": "EquipmentHats58",
            "displayName": "Murmillo Helm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats3", <DisplayNameModel>{
            "key": "item:EquipmentHats3",
            "namespace": "item",
            "internalName": "EquipmentHats3",
            "displayName": "Thief Hood",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats41", <DisplayNameModel>{
            "key": "item:EquipmentHats41",
            "namespace": "item",
            "internalName": "EquipmentHats41",
            "displayName": "Sleek Coif",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats59", <DisplayNameModel>{
            "key": "item:EquipmentHats59",
            "namespace": "item",
            "internalName": "EquipmentHats59",
            "displayName": "Conquistador Plume",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats16", <DisplayNameModel>{
            "key": "item:EquipmentHats16",
            "namespace": "item",
            "internalName": "EquipmentHats16",
            "displayName": "Top Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats26", <DisplayNameModel>{
            "key": "item:EquipmentHats26",
            "namespace": "item",
            "internalName": "EquipmentHats26",
            "displayName": "Witch Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats60", <DisplayNameModel>{
            "key": "item:EquipmentHats60",
            "namespace": "item",
            "internalName": "EquipmentHats60",
            "displayName": "Adornment of the High Priest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching1", <DisplayNameModel>{
            "key": "item:EquipmentPunching1",
            "namespace": "item",
            "internalName": "EquipmentPunching1",
            "displayName": "Boxing Gloves",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching2", <DisplayNameModel>{
            "key": "item:EquipmentPunching2",
            "namespace": "item",
            "internalName": "EquipmentPunching2",
            "displayName": "The Stingers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching3", <DisplayNameModel>{
            "key": "item:EquipmentPunching3",
            "namespace": "item",
            "internalName": "EquipmentPunching3",
            "displayName": "Bandage Wraps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching4", <DisplayNameModel>{
            "key": "item:EquipmentPunching4",
            "namespace": "item",
            "internalName": "EquipmentPunching4",
            "displayName": "Uninflated Glove",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching5", <DisplayNameModel>{
            "key": "item:EquipmentPunching5",
            "namespace": "item",
            "internalName": "EquipmentPunching5",
            "displayName": "Eclectic Ordeal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching6", <DisplayNameModel>{
            "key": "item:EquipmentPunching6",
            "namespace": "item",
            "internalName": "EquipmentPunching6",
            "displayName": "Knuckle Sabers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching7", <DisplayNameModel>{
            "key": "item:EquipmentPunching7",
            "namespace": "item",
            "internalName": "EquipmentPunching7",
            "displayName": "Diabolical Gauntlet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching8", <DisplayNameModel>{
            "key": "item:EquipmentPunching8",
            "namespace": "item",
            "internalName": "EquipmentPunching8",
            "displayName": "Molten Core Knucklers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching9", <DisplayNameModel>{
            "key": "item:EquipmentPunching9",
            "namespace": "item",
            "internalName": "EquipmentPunching9",
            "displayName": "Crackled Skull Destroyer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching10", <DisplayNameModel>{
            "key": "item:EquipmentPunching10",
            "namespace": "item",
            "internalName": "EquipmentPunching10",
            "displayName": "Pentastud Slapper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching11", <DisplayNameModel>{
            "key": "item:EquipmentPunching11",
            "namespace": "item",
            "internalName": "EquipmentPunching11",
            "displayName": "Mittens of the Gods",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching12", <DisplayNameModel>{
            "key": "item:EquipmentPunching12",
            "namespace": "item",
            "internalName": "EquipmentPunching12",
            "displayName": "Talon of the Hawk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPunching13", <DisplayNameModel>{
            "key": "item:EquipmentPunching13",
            "namespace": "item",
            "internalName": "EquipmentPunching13",
            "displayName": "Brimstone Bruisers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj1", <DisplayNameModel>{
            "key": "item:TestObj1",
            "namespace": "item",
            "internalName": "TestObj1",
            "displayName": "Wooden Spear",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj7", <DisplayNameModel>{
            "key": "item:TestObj7",
            "namespace": "item",
            "internalName": "TestObj7",
            "displayName": "Steel Axe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj3", <DisplayNameModel>{
            "key": "item:TestObj3",
            "namespace": "item",
            "internalName": "TestObj3",
            "displayName": "Royal Bayonet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword1", <DisplayNameModel>{
            "key": "item:EquipmentSword1",
            "namespace": "item",
            "internalName": "EquipmentSword1",
            "displayName": "Enforced Slasher",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword2", <DisplayNameModel>{
            "key": "item:EquipmentSword2",
            "namespace": "item",
            "internalName": "EquipmentSword2",
            "displayName": "The Ice Breaker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword3", <DisplayNameModel>{
            "key": "item:EquipmentSword3",
            "namespace": "item",
            "internalName": "EquipmentSword3",
            "displayName": "Deuscythe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword4", <DisplayNameModel>{
            "key": "item:EquipmentSword4",
            "namespace": "item",
            "internalName": "EquipmentSword4",
            "displayName": "Slimsharp Fin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword5", <DisplayNameModel>{
            "key": "item:EquipmentSword5",
            "namespace": "item",
            "internalName": "EquipmentSword5",
            "displayName": "Diabolical Flesh Ripper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword6", <DisplayNameModel>{
            "key": "item:EquipmentSword6",
            "namespace": "item",
            "internalName": "EquipmentSword6",
            "displayName": "Magma Maul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword7", <DisplayNameModel>{
            "key": "item:EquipmentSword7",
            "namespace": "item",
            "internalName": "EquipmentSword7",
            "displayName": "Skull Lance",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword8", <DisplayNameModel>{
            "key": "item:EquipmentSword8",
            "namespace": "item",
            "internalName": "EquipmentSword8",
            "displayName": "Elegant Spear",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword9", <DisplayNameModel>{
            "key": "item:EquipmentSword9",
            "namespace": "item",
            "internalName": "EquipmentSword9",
            "displayName": "Massive Godbreaker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword10", <DisplayNameModel>{
            "key": "item:EquipmentSword10",
            "namespace": "item",
            "internalName": "EquipmentSword10",
            "displayName": "Sabertoothed Gorehacker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSword11", <DisplayNameModel>{
            "key": "item:EquipmentSword11",
            "namespace": "item",
            "internalName": "EquipmentSword11",
            "displayName": "Brimstone Warraxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj4", <DisplayNameModel>{
            "key": "item:TestObj4",
            "namespace": "item",
            "internalName": "TestObj4",
            "displayName": "Frozen Impaler",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj5", <DisplayNameModel>{
            "key": "item:TestObj5",
            "namespace": "item",
            "internalName": "TestObj5",
            "displayName": "Blood Screamer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj8", <DisplayNameModel>{
            "key": "item:TestObj8",
            "namespace": "item",
            "internalName": "TestObj8",
            "displayName": "Flaming Katana",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj9", <DisplayNameModel>{
            "key": "item:TestObj9",
            "namespace": "item",
            "internalName": "TestObj9",
            "displayName": "Emerald Eizon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj10", <DisplayNameModel>{
            "key": "item:TestObj10",
            "namespace": "item",
            "internalName": "TestObj10",
            "displayName": "Stalagmite",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWeapons1", <DisplayNameModel>{
            "key": "item:EquipmentWeapons1",
            "namespace": "item",
            "internalName": "EquipmentWeapons1",
            "displayName": "Iron Sword",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TestObj2", <DisplayNameModel>{
            "key": "item:TestObj2",
            "namespace": "item",
            "internalName": "TestObj2",
            "displayName": "Steel Spear",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows1", <DisplayNameModel>{
            "key": "item:EquipmentBows1",
            "namespace": "item",
            "internalName": "EquipmentBows1",
            "displayName": "Wooden Bow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows3", <DisplayNameModel>{
            "key": "item:EquipmentBows3",
            "namespace": "item",
            "internalName": "EquipmentBows3",
            "displayName": "Birch Longbow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows4", <DisplayNameModel>{
            "key": "item:EquipmentBows4",
            "namespace": "item",
            "internalName": "EquipmentBows4",
            "displayName": "Carrot Launcher",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows5", <DisplayNameModel>{
            "key": "item:EquipmentBows5",
            "namespace": "item",
            "internalName": "EquipmentBows5",
            "displayName": "Spiked Menace",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows6", <DisplayNameModel>{
            "key": "item:EquipmentBows6",
            "namespace": "item",
            "internalName": "EquipmentBows6",
            "displayName": "Pharaoh Bow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows7", <DisplayNameModel>{
            "key": "item:EquipmentBows7",
            "namespace": "item",
            "internalName": "EquipmentBows7",
            "displayName": "Blizzard Bow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows8", <DisplayNameModel>{
            "key": "item:EquipmentBows8",
            "namespace": "item",
            "internalName": "EquipmentBows8",
            "displayName": "Blackhole Bow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows9", <DisplayNameModel>{
            "key": "item:EquipmentBows9",
            "namespace": "item",
            "internalName": "EquipmentBows9",
            "displayName": "Shardsure Leif",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows10", <DisplayNameModel>{
            "key": "item:EquipmentBows10",
            "namespace": "item",
            "internalName": "EquipmentBows10",
            "displayName": "Diabolical Continuit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows11", <DisplayNameModel>{
            "key": "item:EquipmentBows11",
            "namespace": "item",
            "internalName": "EquipmentBows11",
            "displayName": "Sediment Core Grunkler",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows12", <DisplayNameModel>{
            "key": "item:EquipmentBows12",
            "namespace": "item",
            "internalName": "EquipmentBows12",
            "displayName": "Spine Tingler Sniper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows13", <DisplayNameModel>{
            "key": "item:EquipmentBows13",
            "namespace": "item",
            "internalName": "EquipmentBows13",
            "displayName": "Pristine Longbow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows14", <DisplayNameModel>{
            "key": "item:EquipmentBows14",
            "namespace": "item",
            "internalName": "EquipmentBows14",
            "displayName": "Doublestring Godshooter",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows15", <DisplayNameModel>{
            "key": "item:EquipmentBows15",
            "namespace": "item",
            "internalName": "EquipmentBows15",
            "displayName": "Raptor Shardslinger",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBows16", <DisplayNameModel>{
            "key": "item:EquipmentBows16",
            "namespace": "item",
            "internalName": "EquipmentBows16",
            "displayName": "Brimstone Launcher",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands1", <DisplayNameModel>{
            "key": "item:EquipmentWands1",
            "namespace": "item",
            "internalName": "EquipmentWands1",
            "displayName": "Gnarled Wand",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands2", <DisplayNameModel>{
            "key": "item:EquipmentWands2",
            "namespace": "item",
            "internalName": "EquipmentWands2",
            "displayName": "Quarterstaff",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands5", <DisplayNameModel>{
            "key": "item:EquipmentWands5",
            "namespace": "item",
            "internalName": "EquipmentWands5",
            "displayName": "Starlight",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands6", <DisplayNameModel>{
            "key": "item:EquipmentWands6",
            "namespace": "item",
            "internalName": "EquipmentWands6",
            "displayName": "Crows Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands3", <DisplayNameModel>{
            "key": "item:EquipmentWands3",
            "namespace": "item",
            "internalName": "EquipmentWands3",
            "displayName": "Spriggly Storm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands7", <DisplayNameModel>{
            "key": "item:EquipmentWands7",
            "namespace": "item",
            "internalName": "EquipmentWands7",
            "displayName": "Grey Gatsby",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands8", <DisplayNameModel>{
            "key": "item:EquipmentWands8",
            "namespace": "item",
            "internalName": "EquipmentWands8",
            "displayName": "Skullslip Hallow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands9", <DisplayNameModel>{
            "key": "item:EquipmentWands9",
            "namespace": "item",
            "internalName": "EquipmentWands9",
            "displayName": "Diabolical Opticule",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands10", <DisplayNameModel>{
            "key": "item:EquipmentWands10",
            "namespace": "item",
            "internalName": "EquipmentWands10",
            "displayName": "Cattle Core Soothsayer Staff",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands11", <DisplayNameModel>{
            "key": "item:EquipmentWands11",
            "namespace": "item",
            "internalName": "EquipmentWands11",
            "displayName": "Staff of the Undead Plague",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands12", <DisplayNameModel>{
            "key": "item:EquipmentWands12",
            "namespace": "item",
            "internalName": "EquipmentWands12",
            "displayName": "Sparky Marble Staff",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands13", <DisplayNameModel>{
            "key": "item:EquipmentWands13",
            "namespace": "item",
            "internalName": "EquipmentWands13",
            "displayName": "Magnifique Godcaster",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands14", <DisplayNameModel>{
            "key": "item:EquipmentWands14",
            "namespace": "item",
            "internalName": "EquipmentWands14",
            "displayName": "Beastly Orblauncher",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands15", <DisplayNameModel>{
            "key": "item:EquipmentWands15",
            "namespace": "item",
            "internalName": "EquipmentWands15",
            "displayName": "Brimstone Aegistaff",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWands4", <DisplayNameModel>{
            "key": "item:EquipmentWands4",
            "namespace": "item",
            "internalName": "EquipmentWands4",
            "displayName": "Microphone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts1", <DisplayNameModel>{
            "key": "item:EquipmentShirts1",
            "namespace": "item",
            "internalName": "EquipmentShirts1",
            "displayName": "Orange Tee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts17", <DisplayNameModel>{
            "key": "item:EquipmentShirts17",
            "namespace": "item",
            "internalName": "EquipmentShirts17",
            "displayName": "MCR Tshirt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts19", <DisplayNameModel>{
            "key": "item:EquipmentShirts19",
            "namespace": "item",
            "internalName": "EquipmentShirts19",
            "displayName": "Planktop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts20", <DisplayNameModel>{
            "key": "item:EquipmentShirts20",
            "namespace": "item",
            "internalName": "EquipmentShirts20",
            "displayName": "Hide Shirt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts24", <DisplayNameModel>{
            "key": "item:EquipmentShirts24",
            "namespace": "item",
            "internalName": "EquipmentShirts24",
            "displayName": "Green Tee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts25", <DisplayNameModel>{
            "key": "item:EquipmentShirts25",
            "namespace": "item",
            "internalName": "EquipmentShirts25",
            "displayName": "Purple Tee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts2", <DisplayNameModel>{
            "key": "item:EquipmentShirts2",
            "namespace": "item",
            "internalName": "EquipmentShirts2",
            "displayName": "Blue Tee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts16", <DisplayNameModel>{
            "key": "item:EquipmentShirts16",
            "namespace": "item",
            "internalName": "EquipmentShirts16",
            "displayName": "Spore Tee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts3", <DisplayNameModel>{
            "key": "item:EquipmentShirts3",
            "namespace": "item",
            "internalName": "EquipmentShirts3",
            "displayName": "Black Tee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts4", <DisplayNameModel>{
            "key": "item:EquipmentShirts4",
            "namespace": "item",
            "internalName": "EquipmentShirts4",
            "displayName": "Tanned Hide",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts7", <DisplayNameModel>{
            "key": "item:EquipmentShirts7",
            "namespace": "item",
            "internalName": "EquipmentShirts7",
            "displayName": "Molten Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts8", <DisplayNameModel>{
            "key": "item:EquipmentShirts8",
            "namespace": "item",
            "internalName": "EquipmentShirts8",
            "displayName": "REPLACE ME",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts9", <DisplayNameModel>{
            "key": "item:EquipmentShirts9",
            "namespace": "item",
            "internalName": "EquipmentShirts9",
            "displayName": "REPLACE ME",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts21", <DisplayNameModel>{
            "key": "item:EquipmentShirts21",
            "namespace": "item",
            "internalName": "EquipmentShirts21",
            "displayName": "Tattered Cloth",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts10", <DisplayNameModel>{
            "key": "item:EquipmentShirts10",
            "namespace": "item",
            "internalName": "EquipmentShirts10",
            "displayName": "Fur Shirt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts11", <DisplayNameModel>{
            "key": "item:EquipmentShirts11",
            "namespace": "item",
            "internalName": "EquipmentShirts11",
            "displayName": "Copper Platebody",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts12", <DisplayNameModel>{
            "key": "item:EquipmentShirts12",
            "namespace": "item",
            "internalName": "EquipmentShirts12",
            "displayName": "Iron Platebody",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts13", <DisplayNameModel>{
            "key": "item:EquipmentShirts13",
            "namespace": "item",
            "internalName": "EquipmentShirts13",
            "displayName": "Gold Platebody",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts18", <DisplayNameModel>{
            "key": "item:EquipmentShirts18",
            "namespace": "item",
            "internalName": "EquipmentShirts18",
            "displayName": "Amarok Bodyplate",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts14", <DisplayNameModel>{
            "key": "item:EquipmentShirts14",
            "namespace": "item",
            "internalName": "EquipmentShirts14",
            "displayName": "Platinum Platbody",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts40", <DisplayNameModel>{
            "key": "item:EquipmentShirts40",
            "namespace": "item",
            "internalName": "EquipmentShirts40",
            "displayName": "Mining Overalls",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts5", <DisplayNameModel>{
            "key": "item:EquipmentShirts5",
            "namespace": "item",
            "internalName": "EquipmentShirts5",
            "displayName": "Studded Hide",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts23", <DisplayNameModel>{
            "key": "item:EquipmentShirts23",
            "namespace": "item",
            "internalName": "EquipmentShirts23",
            "displayName": "Feral Leathering",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts22", <DisplayNameModel>{
            "key": "item:EquipmentShirts22",
            "namespace": "item",
            "internalName": "EquipmentShirts22",
            "displayName": "Furled Robes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts15", <DisplayNameModel>{
            "key": "item:EquipmentShirts15",
            "namespace": "item",
            "internalName": "EquipmentShirts15",
            "displayName": "Dementia Body",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts26", <DisplayNameModel>{
            "key": "item:EquipmentShirts26",
            "namespace": "item",
            "internalName": "EquipmentShirts26",
            "displayName": "Efaunt Ribcage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts27", <DisplayNameModel>{
            "key": "item:EquipmentShirts27",
            "namespace": "item",
            "internalName": "EquipmentShirts27",
            "displayName": "Void Imperium Platebody",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts31", <DisplayNameModel>{
            "key": "item:EquipmentShirts31",
            "namespace": "item",
            "internalName": "EquipmentShirts31",
            "displayName": "Member Hoodie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts28", <DisplayNameModel>{
            "key": "item:EquipmentShirts28",
            "namespace": "item",
            "internalName": "EquipmentShirts28",
            "displayName": "Damascus Plates",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts29", <DisplayNameModel>{
            "key": "item:EquipmentShirts29",
            "namespace": "item",
            "internalName": "EquipmentShirts29",
            "displayName": "Evergreen Wraps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts30", <DisplayNameModel>{
            "key": "item:EquipmentShirts30",
            "namespace": "item",
            "internalName": "EquipmentShirts30",
            "displayName": "Elegantine Robes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts6", <DisplayNameModel>{
            "key": "item:EquipmentShirts6",
            "namespace": "item",
            "internalName": "EquipmentShirts6",
            "displayName": "Chizoar Bodyplate",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts32", <DisplayNameModel>{
            "key": "item:EquipmentShirts32",
            "namespace": "item",
            "internalName": "EquipmentShirts32",
            "displayName": "Lustre Chestplate",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts33", <DisplayNameModel>{
            "key": "item:EquipmentShirts33",
            "namespace": "item",
            "internalName": "EquipmentShirts33",
            "displayName": "Diabolical Abdomen",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts34", <DisplayNameModel>{
            "key": "item:EquipmentShirts34",
            "namespace": "item",
            "internalName": "EquipmentShirts34",
            "displayName": "Trollish Garb",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts35", <DisplayNameModel>{
            "key": "item:EquipmentShirts35",
            "namespace": "item",
            "internalName": "EquipmentShirts35",
            "displayName": "Magma Core Wavemaille",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts36", <DisplayNameModel>{
            "key": "item:EquipmentShirts36",
            "namespace": "item",
            "internalName": "EquipmentShirts36",
            "displayName": "Serrated Chest of the Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts37", <DisplayNameModel>{
            "key": "item:EquipmentShirts37",
            "namespace": "item",
            "internalName": "EquipmentShirts37",
            "displayName": "Marbiglass Tunic",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts38", <DisplayNameModel>{
            "key": "item:EquipmentShirts38",
            "namespace": "item",
            "internalName": "EquipmentShirts38",
            "displayName": "Robe of the Gods",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts39", <DisplayNameModel>{
            "key": "item:EquipmentShirts39",
            "namespace": "item",
            "internalName": "EquipmentShirts39",
            "displayName": "Emperor Sokutai Ho",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts41", <DisplayNameModel>{
            "key": "item:EquipmentShirts41",
            "namespace": "item",
            "internalName": "EquipmentShirts41",
            "displayName": "Prehistoric Parka",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShirts42", <DisplayNameModel>{
            "key": "item:EquipmentShirts42",
            "namespace": "item",
            "internalName": "EquipmentShirts42",
            "displayName": "Brimstone Armament",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants1", <DisplayNameModel>{
            "key": "item:EquipmentPants1",
            "namespace": "item",
            "internalName": "EquipmentPants1",
            "displayName": "Torn Jeans",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants2", <DisplayNameModel>{
            "key": "item:EquipmentPants2",
            "namespace": "item",
            "internalName": "EquipmentPants2",
            "displayName": "Copper Platelegs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants3", <DisplayNameModel>{
            "key": "item:EquipmentPants3",
            "namespace": "item",
            "internalName": "EquipmentPants3",
            "displayName": "Iron Platelegs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants4", <DisplayNameModel>{
            "key": "item:EquipmentPants4",
            "namespace": "item",
            "internalName": "EquipmentPants4",
            "displayName": "Gold Platelegs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants17", <DisplayNameModel>{
            "key": "item:EquipmentPants17",
            "namespace": "item",
            "internalName": "EquipmentPants17",
            "displayName": "Amarok Hinds",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants5", <DisplayNameModel>{
            "key": "item:EquipmentPants5",
            "namespace": "item",
            "internalName": "EquipmentPants5",
            "displayName": "Platinum Shins",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants6", <DisplayNameModel>{
            "key": "item:EquipmentPants6",
            "namespace": "item",
            "internalName": "EquipmentPants6",
            "displayName": "Dementia Shins",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants20", <DisplayNameModel>{
            "key": "item:EquipmentPants20",
            "namespace": "item",
            "internalName": "EquipmentPants20",
            "displayName": "Efaunt Hipilium",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants21", <DisplayNameModel>{
            "key": "item:EquipmentPants21",
            "namespace": "item",
            "internalName": "EquipmentPants21",
            "displayName": "Void Imperium Shardshins",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants7", <DisplayNameModel>{
            "key": "item:EquipmentPants7",
            "namespace": "item",
            "internalName": "EquipmentPants7",
            "displayName": "Gilded Pilates",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants10", <DisplayNameModel>{
            "key": "item:EquipmentPants10",
            "namespace": "item",
            "internalName": "EquipmentPants10",
            "displayName": "Give Up On Life Pants",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants11", <DisplayNameModel>{
            "key": "item:EquipmentPants11",
            "namespace": "item",
            "internalName": "EquipmentPants11",
            "displayName": "Yellow Belt Ninja Pants",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants12", <DisplayNameModel>{
            "key": "item:EquipmentPants12",
            "namespace": "item",
            "internalName": "EquipmentPants12",
            "displayName": "Merchantile Pants",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants13", <DisplayNameModel>{
            "key": "item:EquipmentPants13",
            "namespace": "item",
            "internalName": "EquipmentPants13",
            "displayName": "Ancient Leggings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants14", <DisplayNameModel>{
            "key": "item:EquipmentPants14",
            "namespace": "item",
            "internalName": "EquipmentPants14",
            "displayName": "Forensic Leggings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants15", <DisplayNameModel>{
            "key": "item:EquipmentPants15",
            "namespace": "item",
            "internalName": "EquipmentPants15",
            "displayName": "Bleached Designer Wode Patch Pants",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants16", <DisplayNameModel>{
            "key": "item:EquipmentPants16",
            "namespace": "item",
            "internalName": "EquipmentPants16",
            "displayName": "Adam's Leaf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants18", <DisplayNameModel>{
            "key": "item:EquipmentPants18",
            "namespace": "item",
            "internalName": "EquipmentPants18",
            "displayName": "Dirty Coal Miner Baggy Soot Pants",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants19", <DisplayNameModel>{
            "key": "item:EquipmentPants19",
            "namespace": "item",
            "internalName": "EquipmentPants19",
            "displayName": "Trimmed Rune Platelegs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants22", <DisplayNameModel>{
            "key": "item:EquipmentPants22",
            "namespace": "item",
            "internalName": "EquipmentPants22",
            "displayName": "Fishing Overalls",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants23", <DisplayNameModel>{
            "key": "item:EquipmentPants23",
            "namespace": "item",
            "internalName": "EquipmentPants23",
            "displayName": "Bandito Pantaloon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants9", <DisplayNameModel>{
            "key": "item:EquipmentPants9",
            "namespace": "item",
            "internalName": "EquipmentPants9",
            "displayName": "Chizoar Scaled Leggings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants24", <DisplayNameModel>{
            "key": "item:EquipmentPants24",
            "namespace": "item",
            "internalName": "EquipmentPants24",
            "displayName": "Lustre Scales",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants25", <DisplayNameModel>{
            "key": "item:EquipmentPants25",
            "namespace": "item",
            "internalName": "EquipmentPants25",
            "displayName": "Diabolical Trimed Leg Guards",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants8", <DisplayNameModel>{
            "key": "item:EquipmentPants8",
            "namespace": "item",
            "internalName": "EquipmentPants8",
            "displayName": "Twisted Scales",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants26", <DisplayNameModel>{
            "key": "item:EquipmentPants26",
            "namespace": "item",
            "internalName": "EquipmentPants26",
            "displayName": "Magma Core Battleskirt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants27", <DisplayNameModel>{
            "key": "item:EquipmentPants27",
            "namespace": "item",
            "internalName": "EquipmentPants27",
            "displayName": "Spiked Leggings of the Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants29", <DisplayNameModel>{
            "key": "item:EquipmentPants29",
            "namespace": "item",
            "internalName": "EquipmentPants29",
            "displayName": "Marbiglass Legplates",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants30", <DisplayNameModel>{
            "key": "item:EquipmentPants30",
            "namespace": "item",
            "internalName": "EquipmentPants30",
            "displayName": "Tatters of the Gods",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants31", <DisplayNameModel>{
            "key": "item:EquipmentPants31",
            "namespace": "item",
            "internalName": "EquipmentPants31",
            "displayName": "Emperor Zubon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants32", <DisplayNameModel>{
            "key": "item:EquipmentPants32",
            "namespace": "item",
            "internalName": "EquipmentPants32",
            "displayName": "Prehistoric Pantaloons",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPants33", <DisplayNameModel>{
            "key": "item:EquipmentPants33",
            "namespace": "item",
            "internalName": "EquipmentPants33",
            "displayName": "Brimstone Stronguards",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes1", <DisplayNameModel>{
            "key": "item:EquipmentShoes1",
            "namespace": "item",
            "internalName": "EquipmentShoes1",
            "displayName": "Copper Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes9", <DisplayNameModel>{
            "key": "item:EquipmentShoes9",
            "namespace": "item",
            "internalName": "EquipmentShoes9",
            "displayName": "Flip Flops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes10", <DisplayNameModel>{
            "key": "item:EquipmentShoes10",
            "namespace": "item",
            "internalName": "EquipmentShoes10",
            "displayName": "Flap Flops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes11", <DisplayNameModel>{
            "key": "item:EquipmentShoes11",
            "namespace": "item",
            "internalName": "EquipmentShoes11",
            "displayName": "Floop Flops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes12", <DisplayNameModel>{
            "key": "item:EquipmentShoes12",
            "namespace": "item",
            "internalName": "EquipmentShoes12",
            "displayName": "Flux Flops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes15", <DisplayNameModel>{
            "key": "item:EquipmentShoes15",
            "namespace": "item",
            "internalName": "EquipmentShoes15",
            "displayName": "Iron Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes3", <DisplayNameModel>{
            "key": "item:EquipmentShoes3",
            "namespace": "item",
            "internalName": "EquipmentShoes3",
            "displayName": "Gold Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes20", <DisplayNameModel>{
            "key": "item:EquipmentShoes20",
            "namespace": "item",
            "internalName": "EquipmentShoes20",
            "displayName": "Amarok Paws",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes4", <DisplayNameModel>{
            "key": "item:EquipmentShoes4",
            "namespace": "item",
            "internalName": "EquipmentShoes4",
            "displayName": "Platinum Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes5", <DisplayNameModel>{
            "key": "item:EquipmentShoes5",
            "namespace": "item",
            "internalName": "EquipmentShoes5",
            "displayName": "Dementia Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes21", <DisplayNameModel>{
            "key": "item:EquipmentShoes21",
            "namespace": "item",
            "internalName": "EquipmentShoes21",
            "displayName": "Efaunts Broken Ankles",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes22", <DisplayNameModel>{
            "key": "item:EquipmentShoes22",
            "namespace": "item",
            "internalName": "EquipmentShoes22",
            "displayName": "Void Imperium Kicks",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes6", <DisplayNameModel>{
            "key": "item:EquipmentShoes6",
            "namespace": "item",
            "internalName": "EquipmentShoes6",
            "displayName": "Hermes Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes7", <DisplayNameModel>{
            "key": "item:EquipmentShoes7",
            "namespace": "item",
            "internalName": "EquipmentShoes7",
            "displayName": "Goo Galoshes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes8", <DisplayNameModel>{
            "key": "item:EquipmentShoes8",
            "namespace": "item",
            "internalName": "EquipmentShoes8",
            "displayName": "Yeti Walkers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes13", <DisplayNameModel>{
            "key": "item:EquipmentShoes13",
            "namespace": "item",
            "internalName": "EquipmentShoes13",
            "displayName": "Gaia Shoes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes14", <DisplayNameModel>{
            "key": "item:EquipmentShoes14",
            "namespace": "item",
            "internalName": "EquipmentShoes14",
            "displayName": "Cauldrunners",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes16", <DisplayNameModel>{
            "key": "item:EquipmentShoes16",
            "namespace": "item",
            "internalName": "EquipmentShoes16",
            "displayName": "Cavern Trekkers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes17", <DisplayNameModel>{
            "key": "item:EquipmentShoes17",
            "namespace": "item",
            "internalName": "EquipmentShoes17",
            "displayName": "Logger Heels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes18", <DisplayNameModel>{
            "key": "item:EquipmentShoes18",
            "namespace": "item",
            "internalName": "EquipmentShoes18",
            "displayName": "Angler Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes19", <DisplayNameModel>{
            "key": "item:EquipmentShoes19",
            "namespace": "item",
            "internalName": "EquipmentShoes19",
            "displayName": "Bandito Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes2", <DisplayNameModel>{
            "key": "item:EquipmentShoes2",
            "namespace": "item",
            "internalName": "EquipmentShoes2",
            "displayName": "Eyern Boots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes23", <DisplayNameModel>{
            "key": "item:EquipmentShoes23",
            "namespace": "item",
            "internalName": "EquipmentShoes23",
            "displayName": "Chizoar Walkers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes26", <DisplayNameModel>{
            "key": "item:EquipmentShoes26",
            "namespace": "item",
            "internalName": "EquipmentShoes26",
            "displayName": "Rough Rockers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes27", <DisplayNameModel>{
            "key": "item:EquipmentShoes27",
            "namespace": "item",
            "internalName": "EquipmentShoes27",
            "displayName": "Fiberous Footings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes28", <DisplayNameModel>{
            "key": "item:EquipmentShoes28",
            "namespace": "item",
            "internalName": "EquipmentShoes28",
            "displayName": "Deep Sea Galoshes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes29", <DisplayNameModel>{
            "key": "item:EquipmentShoes29",
            "namespace": "item",
            "internalName": "EquipmentShoes29",
            "displayName": "Spaggy Westerados",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes30", <DisplayNameModel>{
            "key": "item:EquipmentShoes30",
            "namespace": "item",
            "internalName": "EquipmentShoes30",
            "displayName": "Cooking Clogs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes31", <DisplayNameModel>{
            "key": "item:EquipmentShoes31",
            "namespace": "item",
            "internalName": "EquipmentShoes31",
            "displayName": "Chef Hat Shoes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes32", <DisplayNameModel>{
            "key": "item:EquipmentShoes32",
            "namespace": "item",
            "internalName": "EquipmentShoes32",
            "displayName": "Laboratory Scrubs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes33", <DisplayNameModel>{
            "key": "item:EquipmentShoes33",
            "namespace": "item",
            "internalName": "EquipmentShoes33",
            "displayName": "Sheek Scrubs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes39", <DisplayNameModel>{
            "key": "item:EquipmentShoes39",
            "namespace": "item",
            "internalName": "EquipmentShoes39",
            "displayName": "Divvy Slippers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes24", <DisplayNameModel>{
            "key": "item:EquipmentShoes24",
            "namespace": "item",
            "internalName": "EquipmentShoes24",
            "displayName": "Lustre Shieldshoe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes25", <DisplayNameModel>{
            "key": "item:EquipmentShoes25",
            "namespace": "item",
            "internalName": "EquipmentShoes25",
            "displayName": "Diabolical Toe Tips",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes34", <DisplayNameModel>{
            "key": "item:EquipmentShoes34",
            "namespace": "item",
            "internalName": "EquipmentShoes34",
            "displayName": "Soles of the Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes35", <DisplayNameModel>{
            "key": "item:EquipmentShoes35",
            "namespace": "item",
            "internalName": "EquipmentShoes35",
            "displayName": "Magma Core Lavarunners",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes36", <DisplayNameModel>{
            "key": "item:EquipmentShoes36",
            "namespace": "item",
            "internalName": "EquipmentShoes36",
            "displayName": "Devious Slippers of the Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes37", <DisplayNameModel>{
            "key": "item:EquipmentShoes37",
            "namespace": "item",
            "internalName": "EquipmentShoes37",
            "displayName": "Marbiglass Soles",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes38", <DisplayNameModel>{
            "key": "item:EquipmentShoes38",
            "namespace": "item",
            "internalName": "EquipmentShoes38",
            "displayName": "Drip of the Gods",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes40", <DisplayNameModel>{
            "key": "item:EquipmentShoes40",
            "namespace": "item",
            "internalName": "EquipmentShoes40",
            "displayName": "Emperor Geta",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes41", <DisplayNameModel>{
            "key": "item:EquipmentShoes41",
            "namespace": "item",
            "internalName": "EquipmentShoes41",
            "displayName": "Prehistoric Bracers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentShoes42", <DisplayNameModel>{
            "key": "item:EquipmentShoes42",
            "namespace": "item",
            "internalName": "EquipmentShoes42",
            "displayName": "Brimstone Battleboots",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant1", <DisplayNameModel>{
            "key": "item:EquipmentPendant1",
            "namespace": "item",
            "internalName": "EquipmentPendant1",
            "displayName": "Mint Icey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant2", <DisplayNameModel>{
            "key": "item:EquipmentPendant2",
            "namespace": "item",
            "internalName": "EquipmentPendant2",
            "displayName": "Strawbu Icey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant3", <DisplayNameModel>{
            "key": "item:EquipmentPendant3",
            "namespace": "item",
            "internalName": "EquipmentPendant3",
            "displayName": "Rok Road Icey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant4", <DisplayNameModel>{
            "key": "item:EquipmentPendant4",
            "namespace": "item",
            "internalName": "EquipmentPendant4",
            "displayName": "Rainbo Icey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant5", <DisplayNameModel>{
            "key": "item:EquipmentPendant5",
            "namespace": "item",
            "internalName": "EquipmentPendant5",
            "displayName": "Chocotastic Icey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant6", <DisplayNameModel>{
            "key": "item:EquipmentPendant6",
            "namespace": "item",
            "internalName": "EquipmentPendant6",
            "displayName": "Blubbery Icecream",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant7", <DisplayNameModel>{
            "key": "item:EquipmentPendant7",
            "namespace": "item",
            "internalName": "EquipmentPendant7",
            "displayName": "Lava Icey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant8", <DisplayNameModel>{
            "key": "item:EquipmentPendant8",
            "namespace": "item",
            "internalName": "EquipmentPendant8",
            "displayName": "Legends Icey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant9", <DisplayNameModel>{
            "key": "item:EquipmentPendant9",
            "namespace": "item",
            "internalName": "EquipmentPendant9",
            "displayName": "Little Wooden Katana",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant10", <DisplayNameModel>{
            "key": "item:EquipmentPendant10",
            "namespace": "item",
            "internalName": "EquipmentPendant10",
            "displayName": "Sleek Shank",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant11", <DisplayNameModel>{
            "key": "item:EquipmentPendant11",
            "namespace": "item",
            "internalName": "EquipmentPendant11",
            "displayName": "Carrot Horror",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant12", <DisplayNameModel>{
            "key": "item:EquipmentPendant12",
            "namespace": "item",
            "internalName": "EquipmentPendant12",
            "displayName": "Tarantulight",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant13", <DisplayNameModel>{
            "key": "item:EquipmentPendant13",
            "namespace": "item",
            "internalName": "EquipmentPendant13",
            "displayName": "Quartz Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant14", <DisplayNameModel>{
            "key": "item:EquipmentPendant14",
            "namespace": "item",
            "internalName": "EquipmentPendant14",
            "displayName": "Fuscismatia",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant15", <DisplayNameModel>{
            "key": "item:EquipmentPendant15",
            "namespace": "item",
            "internalName": "EquipmentPendant15",
            "displayName": "Lucky Fish Head",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant16", <DisplayNameModel>{
            "key": "item:EquipmentPendant16",
            "namespace": "item",
            "internalName": "EquipmentPendant16",
            "displayName": "Strung Bludgeon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant17", <DisplayNameModel>{
            "key": "item:EquipmentPendant17",
            "namespace": "item",
            "internalName": "EquipmentPendant17",
            "displayName": "Chaotic Amarok Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant18", <DisplayNameModel>{
            "key": "item:EquipmentPendant18",
            "namespace": "item",
            "internalName": "EquipmentPendant18",
            "displayName": "Strung Steamy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant19", <DisplayNameModel>{
            "key": "item:EquipmentPendant19",
            "namespace": "item",
            "internalName": "EquipmentPendant19",
            "displayName": "Cedar Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant20", <DisplayNameModel>{
            "key": "item:EquipmentPendant20",
            "namespace": "item",
            "internalName": "EquipmentPendant20",
            "displayName": "Fishhead Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant21", <DisplayNameModel>{
            "key": "item:EquipmentPendant21",
            "namespace": "item",
            "internalName": "EquipmentPendant21",
            "displayName": "Deathly Cluster Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant22", <DisplayNameModel>{
            "key": "item:EquipmentPendant22",
            "namespace": "item",
            "internalName": "EquipmentPendant22",
            "displayName": "Hallowed Tail Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant23", <DisplayNameModel>{
            "key": "item:EquipmentPendant23",
            "namespace": "item",
            "internalName": "EquipmentPendant23",
            "displayName": "Persephones Bouquet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant24", <DisplayNameModel>{
            "key": "item:EquipmentPendant24",
            "namespace": "item",
            "internalName": "EquipmentPendant24",
            "displayName": "Chizoars Blankie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant25", <DisplayNameModel>{
            "key": "item:EquipmentPendant25",
            "namespace": "item",
            "internalName": "EquipmentPendant25",
            "displayName": "Chizoars Caustic Scarf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant26", <DisplayNameModel>{
            "key": "item:EquipmentPendant26",
            "namespace": "item",
            "internalName": "EquipmentPendant26",
            "displayName": "Polished Bludgeon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant27", <DisplayNameModel>{
            "key": "item:EquipmentPendant27",
            "namespace": "item",
            "internalName": "EquipmentPendant27",
            "displayName": "Skullfish Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant28", <DisplayNameModel>{
            "key": "item:EquipmentPendant28",
            "namespace": "item",
            "internalName": "EquipmentPendant28",
            "displayName": "Crescent Moon Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant29", <DisplayNameModel>{
            "key": "item:EquipmentPendant29",
            "namespace": "item",
            "internalName": "EquipmentPendant29",
            "displayName": "Strung Tooth of the Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant30", <DisplayNameModel>{
            "key": "item:EquipmentPendant30",
            "namespace": "item",
            "internalName": "EquipmentPendant30",
            "displayName": "The Divine Scarf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant31", <DisplayNameModel>{
            "key": "item:EquipmentPendant31",
            "namespace": "item",
            "internalName": "EquipmentPendant31",
            "displayName": "Deathbloom Flower Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant32", <DisplayNameModel>{
            "key": "item:EquipmentPendant32",
            "namespace": "item",
            "internalName": "EquipmentPendant32",
            "displayName": "Slimy Necklace",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant33", <DisplayNameModel>{
            "key": "item:EquipmentPendant33",
            "namespace": "item",
            "internalName": "EquipmentPendant33",
            "displayName": "Emerald Bling Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant34", <DisplayNameModel>{
            "key": "item:EquipmentPendant34",
            "namespace": "item",
            "internalName": "EquipmentPendant34",
            "displayName": "Charred Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant35", <DisplayNameModel>{
            "key": "item:EquipmentPendant35",
            "namespace": "item",
            "internalName": "EquipmentPendant35",
            "displayName": "Bramble of the Emperor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentPendant36", <DisplayNameModel>{
            "key": "item:EquipmentPendant36",
            "namespace": "item",
            "internalName": "EquipmentPendant36",
            "displayName": "Butterfly Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings1", <DisplayNameModel>{
            "key": "item:EquipmentRings1",
            "namespace": "item",
            "internalName": "EquipmentRings1",
            "displayName": "Gold Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings2", <DisplayNameModel>{
            "key": "item:EquipmentRings2",
            "namespace": "item",
            "internalName": "EquipmentRings2",
            "displayName": "Copper Band",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings3", <DisplayNameModel>{
            "key": "item:EquipmentRings3",
            "namespace": "item",
            "internalName": "EquipmentRings3",
            "displayName": "Steel Band",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings4", <DisplayNameModel>{
            "key": "item:EquipmentRings4",
            "namespace": "item",
            "internalName": "EquipmentRings4",
            "displayName": "Molden Crust",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings5", <DisplayNameModel>{
            "key": "item:EquipmentRings5",
            "namespace": "item",
            "internalName": "EquipmentRings5",
            "displayName": "Toxic Bubbles Band",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings6", <DisplayNameModel>{
            "key": "item:EquipmentRings6",
            "namespace": "item",
            "internalName": "EquipmentRings6",
            "displayName": "Death Wish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings7", <DisplayNameModel>{
            "key": "item:EquipmentRings7",
            "namespace": "item",
            "internalName": "EquipmentRings7",
            "displayName": "Pugilist Demise",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings8", <DisplayNameModel>{
            "key": "item:EquipmentRings8",
            "namespace": "item",
            "internalName": "EquipmentRings8",
            "displayName": "The Used Bandaid",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings9", <DisplayNameModel>{
            "key": "item:EquipmentRings9",
            "namespace": "item",
            "internalName": "EquipmentRings9",
            "displayName": "Chat Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings10", <DisplayNameModel>{
            "key": "item:EquipmentRings10",
            "namespace": "item",
            "internalName": "EquipmentRings10",
            "displayName": "Spikeweed Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings11", <DisplayNameModel>{
            "key": "item:EquipmentRings11",
            "namespace": "item",
            "internalName": "EquipmentRings11",
            "displayName": "Defenders Dignity",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsFishing1", <DisplayNameModel>{
            "key": "item:EquipmentRingsFishing1",
            "namespace": "item",
            "internalName": "EquipmentRingsFishing1",
            "displayName": "Shallow Watering",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsFishing2", <DisplayNameModel>{
            "key": "item:EquipmentRingsFishing2",
            "namespace": "item",
            "internalName": "EquipmentRingsFishing2",
            "displayName": "Oceanic Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsFishing3", <DisplayNameModel>{
            "key": "item:EquipmentRingsFishing3",
            "namespace": "item",
            "internalName": "EquipmentRingsFishing3",
            "displayName": "Deepwater Trench Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings12", <DisplayNameModel>{
            "key": "item:EquipmentRings12",
            "namespace": "item",
            "internalName": "EquipmentRings12",
            "displayName": "Frisbee Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings13", <DisplayNameModel>{
            "key": "item:EquipmentRings13",
            "namespace": "item",
            "internalName": "EquipmentRings13",
            "displayName": "Silver Stopwatch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings14", <DisplayNameModel>{
            "key": "item:EquipmentRings14",
            "namespace": "item",
            "internalName": "EquipmentRings14",
            "displayName": "Dooble Goopi",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings15", <DisplayNameModel>{
            "key": "item:EquipmentRings15",
            "namespace": "item",
            "internalName": "EquipmentRings15",
            "displayName": "Sanic Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings16", <DisplayNameModel>{
            "key": "item:EquipmentRings16",
            "namespace": "item",
            "internalName": "EquipmentRings16",
            "displayName": "Efaunt Trunculus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings21", <DisplayNameModel>{
            "key": "item:EquipmentRings21",
            "namespace": "item",
            "internalName": "EquipmentRings21",
            "displayName": "Elf Twist Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings20", <DisplayNameModel>{
            "key": "item:EquipmentRings20",
            "namespace": "item",
            "internalName": "EquipmentRings20",
            "displayName": "Rex Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings19", <DisplayNameModel>{
            "key": "item:EquipmentRings19",
            "namespace": "item",
            "internalName": "EquipmentRings19",
            "displayName": "Bejeweled Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings22", <DisplayNameModel>{
            "key": "item:EquipmentRings22",
            "namespace": "item",
            "internalName": "EquipmentRings22",
            "displayName": "Tenacity Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings18", <DisplayNameModel>{
            "key": "item:EquipmentRings18",
            "namespace": "item",
            "internalName": "EquipmentRings18",
            "displayName": "The Emperor's Opal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings23", <DisplayNameModel>{
            "key": "item:EquipmentRings23",
            "namespace": "item",
            "internalName": "EquipmentRings23",
            "displayName": "Neutron Ice Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings24", <DisplayNameModel>{
            "key": "item:EquipmentRings24",
            "namespace": "item",
            "internalName": "EquipmentRings24",
            "displayName": "Lab Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings25", <DisplayNameModel>{
            "key": "item:EquipmentRings25",
            "namespace": "item",
            "internalName": "EquipmentRings25",
            "displayName": "Chef Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings26", <DisplayNameModel>{
            "key": "item:EquipmentRings26",
            "namespace": "item",
            "internalName": "EquipmentRings26",
            "displayName": "Serrated Rex Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings27", <DisplayNameModel>{
            "key": "item:EquipmentRings27",
            "namespace": "item",
            "internalName": "EquipmentRings27",
            "displayName": "Protectors Pride",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings28", <DisplayNameModel>{
            "key": "item:EquipmentRings28",
            "namespace": "item",
            "internalName": "EquipmentRings28",
            "displayName": "Midnight Stopwatch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings29", <DisplayNameModel>{
            "key": "item:EquipmentRings29",
            "namespace": "item",
            "internalName": "EquipmentRings29",
            "displayName": "Dawn Stopwatch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings30", <DisplayNameModel>{
            "key": "item:EquipmentRings30",
            "namespace": "item",
            "internalName": "EquipmentRings30",
            "displayName": "Souped Lab Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings31", <DisplayNameModel>{
            "key": "item:EquipmentRings31",
            "namespace": "item",
            "internalName": "EquipmentRings31",
            "displayName": "Tundra Killer Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings32", <DisplayNameModel>{
            "key": "item:EquipmentRings32",
            "namespace": "item",
            "internalName": "EquipmentRings32",
            "displayName": "Nebula Killer Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings33", <DisplayNameModel>{
            "key": "item:EquipmentRings33",
            "namespace": "item",
            "internalName": "EquipmentRings33",
            "displayName": "Dune Killer Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings34", <DisplayNameModel>{
            "key": "item:EquipmentRings34",
            "namespace": "item",
            "internalName": "EquipmentRings34",
            "displayName": "Magma Killer Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings35", <DisplayNameModel>{
            "key": "item:EquipmentRings35",
            "namespace": "item",
            "internalName": "EquipmentRings35",
            "displayName": "Zero Point Stopwatch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings36", <DisplayNameModel>{
            "key": "item:EquipmentRings36",
            "namespace": "item",
            "internalName": "EquipmentRings36",
            "displayName": "Demented Emperor Opal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings37", <DisplayNameModel>{
            "key": "item:EquipmentRings37",
            "namespace": "item",
            "internalName": "EquipmentRings37",
            "displayName": "Spirit Killer Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRings38", <DisplayNameModel>{
            "key": "item:EquipmentRings38",
            "namespace": "item",
            "internalName": "EquipmentRings38",
            "displayName": "Starstrut Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat1", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat1",
            "namespace": "item",
            "internalName": "EquipmentRingsChat1",
            "displayName": "Love Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat2", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat2",
            "namespace": "item",
            "internalName": "EquipmentRingsChat2",
            "displayName": "Leafy Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat3", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat3",
            "namespace": "item",
            "internalName": "EquipmentRingsChat3",
            "displayName": "Wealth Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat4", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat4",
            "namespace": "item",
            "internalName": "EquipmentRingsChat4",
            "displayName": "Bob Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat5", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat5",
            "namespace": "item",
            "internalName": "EquipmentRingsChat5",
            "displayName": "Bubble Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat6", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat6",
            "namespace": "item",
            "internalName": "EquipmentRingsChat6",
            "displayName": "Cthulu's Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat8", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat8",
            "namespace": "item",
            "internalName": "EquipmentRingsChat8",
            "displayName": "Lava Sez Buy More Gems",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat9", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat9",
            "namespace": "item",
            "internalName": "EquipmentRingsChat9",
            "displayName": "HONK Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat10", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat10",
            "namespace": "item",
            "internalName": "EquipmentRingsChat10",
            "displayName": "Meteorite Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat11", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat11",
            "namespace": "item",
            "internalName": "EquipmentRingsChat11",
            "displayName": "Equinox Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat12", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat12",
            "namespace": "item",
            "internalName": "EquipmentRingsChat12",
            "displayName": "Tournament Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat13", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat13",
            "namespace": "item",
            "internalName": "EquipmentRingsChat13",
            "displayName": "Bronze Div Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat14", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat14",
            "namespace": "item",
            "internalName": "EquipmentRingsChat14",
            "displayName": "Silver Div Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsChat15", <DisplayNameModel>{
            "key": "item:EquipmentRingsChat15",
            "namespace": "item",
            "internalName": "EquipmentRingsChat15",
            "displayName": "Gold Div Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape0", <DisplayNameModel>{
            "key": "item:EquipmentCape0",
            "namespace": "item",
            "internalName": "EquipmentCape0",
            "displayName": "Angel Wings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape1", <DisplayNameModel>{
            "key": "item:EquipmentCape1",
            "namespace": "item",
            "internalName": "EquipmentCape1",
            "displayName": "Lava Wings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape2", <DisplayNameModel>{
            "key": "item:EquipmentCape2",
            "namespace": "item",
            "internalName": "EquipmentCape2",
            "displayName": "Easter Egg Backpack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape3", <DisplayNameModel>{
            "key": "item:EquipmentCape3",
            "namespace": "item",
            "internalName": "EquipmentCape3",
            "displayName": "Radiant Amarok Backstabber",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape4", <DisplayNameModel>{
            "key": "item:EquipmentCape4",
            "namespace": "item",
            "internalName": "EquipmentCape4",
            "displayName": "Gilded Efaunt Dislodged Tusks",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape5", <DisplayNameModel>{
            "key": "item:EquipmentCape5",
            "namespace": "item",
            "internalName": "EquipmentCape5",
            "displayName": "Blighted Chizoar Shard Cape",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape6", <DisplayNameModel>{
            "key": "item:EquipmentCape6",
            "namespace": "item",
            "internalName": "EquipmentCape6",
            "displayName": "Cascading Scaled Cape of Krieg",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape7", <DisplayNameModel>{
            "key": "item:EquipmentCape7",
            "namespace": "item",
            "internalName": "EquipmentCape7",
            "displayName": "Molten Cloak",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape8", <DisplayNameModel>{
            "key": "item:EquipmentCape8",
            "namespace": "item",
            "internalName": "EquipmentCape8",
            "displayName": "Giant Rose",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape9", <DisplayNameModel>{
            "key": "item:EquipmentCape9",
            "namespace": "item",
            "internalName": "EquipmentCape9",
            "displayName": "Giant Violet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape10", <DisplayNameModel>{
            "key": "item:EquipmentCape10",
            "namespace": "item",
            "internalName": "EquipmentCape10",
            "displayName": "Giant Starflower",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape11", <DisplayNameModel>{
            "key": "item:EquipmentCape11",
            "namespace": "item",
            "internalName": "EquipmentCape11",
            "displayName": "Riftwalker Wings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape12", <DisplayNameModel>{
            "key": "item:EquipmentCape12",
            "namespace": "item",
            "internalName": "EquipmentCape12",
            "displayName": "Blooming Vine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape13", <DisplayNameModel>{
            "key": "item:EquipmentCape13",
            "namespace": "item",
            "internalName": "EquipmentCape13",
            "displayName": "Eternal Flames of The Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape14", <DisplayNameModel>{
            "key": "item:EquipmentCape14",
            "namespace": "item",
            "internalName": "EquipmentCape14",
            "displayName": "Phoenix Wings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape15", <DisplayNameModel>{
            "key": "item:EquipmentCape15",
            "namespace": "item",
            "internalName": "EquipmentCape15",
            "displayName": "Giant Nightshade",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape16", <DisplayNameModel>{
            "key": "item:EquipmentCape16",
            "namespace": "item",
            "internalName": "EquipmentCape16",
            "displayName": "Timeless Watch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape17", <DisplayNameModel>{
            "key": "item:EquipmentCape17",
            "namespace": "item",
            "internalName": "EquipmentCape17",
            "displayName": "Gilded Emperor Wings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape18", <DisplayNameModel>{
            "key": "item:EquipmentCape18",
            "namespace": "item",
            "internalName": "EquipmentCape18",
            "displayName": "Chains of the Gilded Vaultguard",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape19", <DisplayNameModel>{
            "key": "item:EquipmentCape19",
            "namespace": "item",
            "internalName": "EquipmentCape19",
            "displayName": "Dragonroll Mantlepiece",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape20", <DisplayNameModel>{
            "key": "item:EquipmentCape20",
            "namespace": "item",
            "internalName": "EquipmentCape20",
            "displayName": "Beeg Egg",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape21", <DisplayNameModel>{
            "key": "item:EquipmentCape21",
            "namespace": "item",
            "internalName": "EquipmentCape21",
            "displayName": "Crystal Crescent",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape22", <DisplayNameModel>{
            "key": "item:EquipmentCape22",
            "namespace": "item",
            "internalName": "EquipmentCape22",
            "displayName": "Bladed Rucksack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape23", <DisplayNameModel>{
            "key": "item:EquipmentCape23",
            "namespace": "item",
            "internalName": "EquipmentCape23",
            "displayName": "Lovely Balloon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentCape24", <DisplayNameModel>{
            "key": "item:EquipmentCape24",
            "namespace": "item",
            "internalName": "EquipmentCape24",
            "displayName": "Haven Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA1", <DisplayNameModel>{
            "key": "item:StampA1",
            "namespace": "item",
            "internalName": "StampA1",
            "displayName": "Sword Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA2", <DisplayNameModel>{
            "key": "item:StampA2",
            "namespace": "item",
            "internalName": "StampA2",
            "displayName": "Heart Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA3", <DisplayNameModel>{
            "key": "item:StampA3",
            "namespace": "item",
            "internalName": "StampA3",
            "displayName": "Mana Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA4", <DisplayNameModel>{
            "key": "item:StampA4",
            "namespace": "item",
            "internalName": "StampA4",
            "displayName": "Tomahawk Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA5", <DisplayNameModel>{
            "key": "item:StampA5",
            "namespace": "item",
            "internalName": "StampA5",
            "displayName": "Target Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA6", <DisplayNameModel>{
            "key": "item:StampA6",
            "namespace": "item",
            "internalName": "StampA6",
            "displayName": "Shield Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA7", <DisplayNameModel>{
            "key": "item:StampA7",
            "namespace": "item",
            "internalName": "StampA7",
            "displayName": "Longsword Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA8", <DisplayNameModel>{
            "key": "item:StampA8",
            "namespace": "item",
            "internalName": "StampA8",
            "displayName": "Kapow Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA9", <DisplayNameModel>{
            "key": "item:StampA9",
            "namespace": "item",
            "internalName": "StampA9",
            "displayName": "Fist Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA10", <DisplayNameModel>{
            "key": "item:StampA10",
            "namespace": "item",
            "internalName": "StampA10",
            "displayName": "Battleaxe Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA11", <DisplayNameModel>{
            "key": "item:StampA11",
            "namespace": "item",
            "internalName": "StampA11",
            "displayName": "Agile Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA12", <DisplayNameModel>{
            "key": "item:StampA12",
            "namespace": "item",
            "internalName": "StampA12",
            "displayName": "Vitality Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA13", <DisplayNameModel>{
            "key": "item:StampA13",
            "namespace": "item",
            "internalName": "StampA13",
            "displayName": "Book Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA14", <DisplayNameModel>{
            "key": "item:StampA14",
            "namespace": "item",
            "internalName": "StampA14",
            "displayName": "Manamoar Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA15", <DisplayNameModel>{
            "key": "item:StampA15",
            "namespace": "item",
            "internalName": "StampA15",
            "displayName": "Clover Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA16", <DisplayNameModel>{
            "key": "item:StampA16",
            "namespace": "item",
            "internalName": "StampA16",
            "displayName": "Scimitar Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA17", <DisplayNameModel>{
            "key": "item:StampA17",
            "namespace": "item",
            "internalName": "StampA17",
            "displayName": "Bullseye Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA18", <DisplayNameModel>{
            "key": "item:StampA18",
            "namespace": "item",
            "internalName": "StampA18",
            "displayName": "Feather Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA19", <DisplayNameModel>{
            "key": "item:StampA19",
            "namespace": "item",
            "internalName": "StampA19",
            "displayName": "Polearm Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA20", <DisplayNameModel>{
            "key": "item:StampA20",
            "namespace": "item",
            "internalName": "StampA20",
            "displayName": "Violence Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA21", <DisplayNameModel>{
            "key": "item:StampA21",
            "namespace": "item",
            "internalName": "StampA21",
            "displayName": "Buckler Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA22", <DisplayNameModel>{
            "key": "item:StampA22",
            "namespace": "item",
            "internalName": "StampA22",
            "displayName": "Hermes Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA23", <DisplayNameModel>{
            "key": "item:StampA23",
            "namespace": "item",
            "internalName": "StampA23",
            "displayName": "Sukka Foo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA24", <DisplayNameModel>{
            "key": "item:StampA24",
            "namespace": "item",
            "internalName": "StampA24",
            "displayName": "Arcane Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA25", <DisplayNameModel>{
            "key": "item:StampA25",
            "namespace": "item",
            "internalName": "StampA25",
            "displayName": "Avast Yar Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA26", <DisplayNameModel>{
            "key": "item:StampA26",
            "namespace": "item",
            "internalName": "StampA26",
            "displayName": "Steve Sword",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA27", <DisplayNameModel>{
            "key": "item:StampA27",
            "namespace": "item",
            "internalName": "StampA27",
            "displayName": "Blover Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA28", <DisplayNameModel>{
            "key": "item:StampA28",
            "namespace": "item",
            "internalName": "StampA28",
            "displayName": "Stat Graph Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA29", <DisplayNameModel>{
            "key": "item:StampA29",
            "namespace": "item",
            "internalName": "StampA29",
            "displayName": "Gilded Axe Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA30", <DisplayNameModel>{
            "key": "item:StampA30",
            "namespace": "item",
            "internalName": "StampA30",
            "displayName": "Diamond Axe Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA31", <DisplayNameModel>{
            "key": "item:StampA31",
            "namespace": "item",
            "internalName": "StampA31",
            "displayName": "Tripleshot Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA32", <DisplayNameModel>{
            "key": "item:StampA32",
            "namespace": "item",
            "internalName": "StampA32",
            "displayName": "Blackheart Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA33", <DisplayNameModel>{
            "key": "item:StampA33",
            "namespace": "item",
            "internalName": "StampA33",
            "displayName": "Maxo Slappo Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA34", <DisplayNameModel>{
            "key": "item:StampA34",
            "namespace": "item",
            "internalName": "StampA34",
            "displayName": "Sashe Sidestamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA35", <DisplayNameModel>{
            "key": "item:StampA35",
            "namespace": "item",
            "internalName": "StampA35",
            "displayName": "Intellectostampo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA36", <DisplayNameModel>{
            "key": "item:StampA36",
            "namespace": "item",
            "internalName": "StampA36",
            "displayName": "Conjocharmo Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA37", <DisplayNameModel>{
            "key": "item:StampA37",
            "namespace": "item",
            "internalName": "StampA37",
            "displayName": "Dementia Sword Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA38", <DisplayNameModel>{
            "key": "item:StampA38",
            "namespace": "item",
            "internalName": "StampA38",
            "displayName": "Golden Sixes Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA39", <DisplayNameModel>{
            "key": "item:StampA39",
            "namespace": "item",
            "internalName": "StampA39",
            "displayName": "Stat Wallstreet Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA40", <DisplayNameModel>{
            "key": "item:StampA40",
            "namespace": "item",
            "internalName": "StampA40",
            "displayName": "Void Sword Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA41", <DisplayNameModel>{
            "key": "item:StampA41",
            "namespace": "item",
            "internalName": "StampA41",
            "displayName": "Void Axe Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA42", <DisplayNameModel>{
            "key": "item:StampA42",
            "namespace": "item",
            "internalName": "StampA42",
            "displayName": "Captalist Stats Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA43", <DisplayNameModel>{
            "key": "item:StampA43",
            "namespace": "item",
            "internalName": "StampA43",
            "displayName": "Splosion Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampA44", <DisplayNameModel>{
            "key": "item:StampA44",
            "namespace": "item",
            "internalName": "StampA44",
            "displayName": "Gud EXP Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB1", <DisplayNameModel>{
            "key": "item:StampB1",
            "namespace": "item",
            "internalName": "StampB1",
            "displayName": "Pickaxe Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB2", <DisplayNameModel>{
            "key": "item:StampB2",
            "namespace": "item",
            "internalName": "StampB2",
            "displayName": "Hatchet Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB3", <DisplayNameModel>{
            "key": "item:StampB3",
            "namespace": "item",
            "internalName": "StampB3",
            "displayName": "Anvil Zoomer Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB4", <DisplayNameModel>{
            "key": "item:StampB4",
            "namespace": "item",
            "internalName": "StampB4",
            "displayName": "Lil' Mining Baggy Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB5", <DisplayNameModel>{
            "key": "item:StampB5",
            "namespace": "item",
            "internalName": "StampB5",
            "displayName": "Twin Ores Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB6", <DisplayNameModel>{
            "key": "item:StampB6",
            "namespace": "item",
            "internalName": "StampB6",
            "displayName": "Choppin' Bag Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB7", <DisplayNameModel>{
            "key": "item:StampB7",
            "namespace": "item",
            "internalName": "StampB7",
            "displayName": "Duplogs Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB8", <DisplayNameModel>{
            "key": "item:StampB8",
            "namespace": "item",
            "internalName": "StampB8",
            "displayName": "Matty Bag Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB9", <DisplayNameModel>{
            "key": "item:StampB9",
            "namespace": "item",
            "internalName": "StampB9",
            "displayName": "Smart Dirt Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB10", <DisplayNameModel>{
            "key": "item:StampB10",
            "namespace": "item",
            "internalName": "StampB10",
            "displayName": "Cool Diggy Tool Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB11", <DisplayNameModel>{
            "key": "item:StampB11",
            "namespace": "item",
            "internalName": "StampB11",
            "displayName": "High IQ Lumber Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB12", <DisplayNameModel>{
            "key": "item:StampB12",
            "namespace": "item",
            "internalName": "StampB12",
            "displayName": "Swag Swingy Tool Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB13", <DisplayNameModel>{
            "key": "item:StampB13",
            "namespace": "item",
            "internalName": "StampB13",
            "displayName": "Alch Go Brrr Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB14", <DisplayNameModel>{
            "key": "item:StampB14",
            "namespace": "item",
            "internalName": "StampB14",
            "displayName": "Brainstew Stamps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB15", <DisplayNameModel>{
            "key": "item:StampB15",
            "namespace": "item",
            "internalName": "StampB15",
            "displayName": "Drippy Drop Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB16", <DisplayNameModel>{
            "key": "item:StampB16",
            "namespace": "item",
            "internalName": "StampB16",
            "displayName": "Droplots Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB17", <DisplayNameModel>{
            "key": "item:StampB17",
            "namespace": "item",
            "internalName": "StampB17",
            "displayName": "Fishing Rod Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB18", <DisplayNameModel>{
            "key": "item:StampB18",
            "namespace": "item",
            "internalName": "StampB18",
            "displayName": "Fishhead Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB19", <DisplayNameModel>{
            "key": "item:StampB19",
            "namespace": "item",
            "internalName": "StampB19",
            "displayName": "Catch Net Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB20", <DisplayNameModel>{
            "key": "item:StampB20",
            "namespace": "item",
            "internalName": "StampB20",
            "displayName": "Fly Intel Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB21", <DisplayNameModel>{
            "key": "item:StampB21",
            "namespace": "item",
            "internalName": "StampB21",
            "displayName": "Bag o Heads Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB22", <DisplayNameModel>{
            "key": "item:StampB22",
            "namespace": "item",
            "internalName": "StampB22",
            "displayName": "Holy Mackerel Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB23", <DisplayNameModel>{
            "key": "item:StampB23",
            "namespace": "item",
            "internalName": "StampB23",
            "displayName": "Bugsack Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB24", <DisplayNameModel>{
            "key": "item:StampB24",
            "namespace": "item",
            "internalName": "StampB24",
            "displayName": "Buzz Buzz Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB25", <DisplayNameModel>{
            "key": "item:StampB25",
            "namespace": "item",
            "internalName": "StampB25",
            "displayName": "Hidey Box Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB26", <DisplayNameModel>{
            "key": "item:StampB26",
            "namespace": "item",
            "internalName": "StampB26",
            "displayName": "Purp Froge Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB27", <DisplayNameModel>{
            "key": "item:StampB27",
            "namespace": "item",
            "internalName": "StampB27",
            "displayName": "Spikemouth Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB28", <DisplayNameModel>{
            "key": "item:StampB28",
            "namespace": "item",
            "internalName": "StampB28",
            "displayName": "Shiny Crab Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB29", <DisplayNameModel>{
            "key": "item:StampB29",
            "namespace": "item",
            "internalName": "StampB29",
            "displayName": "Gear Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB30", <DisplayNameModel>{
            "key": "item:StampB30",
            "namespace": "item",
            "internalName": "StampB30",
            "displayName": "Stample Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB31", <DisplayNameModel>{
            "key": "item:StampB31",
            "namespace": "item",
            "internalName": "StampB31",
            "displayName": "Saw Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB32", <DisplayNameModel>{
            "key": "item:StampB32",
            "namespace": "item",
            "internalName": "StampB32",
            "displayName": "Amplestample Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB33", <DisplayNameModel>{
            "key": "item:StampB33",
            "namespace": "item",
            "internalName": "StampB33",
            "displayName": "SpoOoky Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB34", <DisplayNameModel>{
            "key": "item:StampB34",
            "namespace": "item",
            "internalName": "StampB34",
            "displayName": "Flowin Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB35", <DisplayNameModel>{
            "key": "item:StampB35",
            "namespace": "item",
            "internalName": "StampB35",
            "displayName": "Prayday Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB36", <DisplayNameModel>{
            "key": "item:StampB36",
            "namespace": "item",
            "internalName": "StampB36",
            "displayName": "Banked Pts Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB37", <DisplayNameModel>{
            "key": "item:StampB37",
            "namespace": "item",
            "internalName": "StampB37",
            "displayName": "Cooked Meal Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB38", <DisplayNameModel>{
            "key": "item:StampB38",
            "namespace": "item",
            "internalName": "StampB38",
            "displayName": "Spice Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB39", <DisplayNameModel>{
            "key": "item:StampB39",
            "namespace": "item",
            "internalName": "StampB39",
            "displayName": "Ladle Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB40", <DisplayNameModel>{
            "key": "item:StampB40",
            "namespace": "item",
            "internalName": "StampB40",
            "displayName": "Nest Eggs Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB41", <DisplayNameModel>{
            "key": "item:StampB41",
            "namespace": "item",
            "internalName": "StampB41",
            "displayName": "Egg Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB42", <DisplayNameModel>{
            "key": "item:StampB42",
            "namespace": "item",
            "internalName": "StampB42",
            "displayName": "Lab Tube Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB43", <DisplayNameModel>{
            "key": "item:StampB43",
            "namespace": "item",
            "internalName": "StampB43",
            "displayName": "Sailboat Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB44", <DisplayNameModel>{
            "key": "item:StampB44",
            "namespace": "item",
            "internalName": "StampB44",
            "displayName": "Gamejoy Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB45", <DisplayNameModel>{
            "key": "item:StampB45",
            "namespace": "item",
            "internalName": "StampB45",
            "displayName": "Divine Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB46", <DisplayNameModel>{
            "key": "item:StampB46",
            "namespace": "item",
            "internalName": "StampB46",
            "displayName": "Multitool Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB47", <DisplayNameModel>{
            "key": "item:StampB47",
            "namespace": "item",
            "internalName": "StampB47",
            "displayName": "Skelefish Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB48", <DisplayNameModel>{
            "key": "item:StampB48",
            "namespace": "item",
            "internalName": "StampB48",
            "displayName": "Crop Evo Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB49", <DisplayNameModel>{
            "key": "item:StampB49",
            "namespace": "item",
            "internalName": "StampB49",
            "displayName": "Sneaky Peeky Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB50", <DisplayNameModel>{
            "key": "item:StampB50",
            "namespace": "item",
            "internalName": "StampB50",
            "displayName": "Jade Mint Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB51", <DisplayNameModel>{
            "key": "item:StampB51",
            "namespace": "item",
            "internalName": "StampB51",
            "displayName": "Summoner Stone Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB52", <DisplayNameModel>{
            "key": "item:StampB52",
            "namespace": "item",
            "internalName": "StampB52",
            "displayName": "White Essence Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB53", <DisplayNameModel>{
            "key": "item:StampB53",
            "namespace": "item",
            "internalName": "StampB53",
            "displayName": "Triad Essence Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB54", <DisplayNameModel>{
            "key": "item:StampB54",
            "namespace": "item",
            "internalName": "StampB54",
            "displayName": "Dark Triad Essence Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB55", <DisplayNameModel>{
            "key": "item:StampB55",
            "namespace": "item",
            "internalName": "StampB55",
            "displayName": "Amber Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB56", <DisplayNameModel>{
            "key": "item:StampB56",
            "namespace": "item",
            "internalName": "StampB56",
            "displayName": "Little Rock Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampB57", <DisplayNameModel>{
            "key": "item:StampB57",
            "namespace": "item",
            "internalName": "StampB57",
            "displayName": "Hardhat Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC1", <DisplayNameModel>{
            "key": "item:StampC1",
            "namespace": "item",
            "internalName": "StampC1",
            "displayName": "Questin Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC2", <DisplayNameModel>{
            "key": "item:StampC2",
            "namespace": "item",
            "internalName": "StampC2",
            "displayName": "Mason Jar Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC3", <DisplayNameModel>{
            "key": "item:StampC3",
            "namespace": "item",
            "internalName": "StampC3",
            "displayName": "Crystallin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC4", <DisplayNameModel>{
            "key": "item:StampC4",
            "namespace": "item",
            "internalName": "StampC4",
            "displayName": "Arcade Ball Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC5", <DisplayNameModel>{
            "key": "item:StampC5",
            "namespace": "item",
            "internalName": "StampC5",
            "displayName": "Gold Ball Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC6", <DisplayNameModel>{
            "key": "item:StampC6",
            "namespace": "item",
            "internalName": "StampC6",
            "displayName": "Potion Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC7", <DisplayNameModel>{
            "key": "item:StampC7",
            "namespace": "item",
            "internalName": "StampC7",
            "displayName": "Golden Apple Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC8", <DisplayNameModel>{
            "key": "item:StampC8",
            "namespace": "item",
            "internalName": "StampC8",
            "displayName": "Ball Timer Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC9", <DisplayNameModel>{
            "key": "item:StampC9",
            "namespace": "item",
            "internalName": "StampC9",
            "displayName": "Card Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC10", <DisplayNameModel>{
            "key": "item:StampC10",
            "namespace": "item",
            "internalName": "StampC10",
            "displayName": "Forge Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC11", <DisplayNameModel>{
            "key": "item:StampC11",
            "namespace": "item",
            "internalName": "StampC11",
            "displayName": "Vendor Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC12", <DisplayNameModel>{
            "key": "item:StampC12",
            "namespace": "item",
            "internalName": "StampC12",
            "displayName": "Sigil Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC13", <DisplayNameModel>{
            "key": "item:StampC13",
            "namespace": "item",
            "internalName": "StampC13",
            "displayName": "Talent I Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC14", <DisplayNameModel>{
            "key": "item:StampC14",
            "namespace": "item",
            "internalName": "StampC14",
            "displayName": "Talent II Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC15", <DisplayNameModel>{
            "key": "item:StampC15",
            "namespace": "item",
            "internalName": "StampC15",
            "displayName": "Talent III Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC16", <DisplayNameModel>{
            "key": "item:StampC16",
            "namespace": "item",
            "internalName": "StampC16",
            "displayName": "Talent IV Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC17", <DisplayNameModel>{
            "key": "item:StampC17",
            "namespace": "item",
            "internalName": "StampC17",
            "displayName": "Talent V Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC18", <DisplayNameModel>{
            "key": "item:StampC18",
            "namespace": "item",
            "internalName": "StampC18",
            "displayName": "Talent S Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC19", <DisplayNameModel>{
            "key": "item:StampC19",
            "namespace": "item",
            "internalName": "StampC19",
            "displayName": "Multikill Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC20", <DisplayNameModel>{
            "key": "item:StampC20",
            "namespace": "item",
            "internalName": "StampC20",
            "displayName": "Biblio Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC21", <DisplayNameModel>{
            "key": "item:StampC21",
            "namespace": "item",
            "internalName": "StampC21",
            "displayName": "DNA Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC22", <DisplayNameModel>{
            "key": "item:StampC22",
            "namespace": "item",
            "internalName": "StampC22",
            "displayName": "Refinery Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC23", <DisplayNameModel>{
            "key": "item:StampC23",
            "namespace": "item",
            "internalName": "StampC23",
            "displayName": "Atomic Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC24", <DisplayNameModel>{
            "key": "item:StampC24",
            "namespace": "item",
            "internalName": "StampC24",
            "displayName": "Cavern Resource Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC25", <DisplayNameModel>{
            "key": "item:StampC25",
            "namespace": "item",
            "internalName": "StampC25",
            "displayName": "Study Hall Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC26", <DisplayNameModel>{
            "key": "item:StampC26",
            "namespace": "item",
            "internalName": "StampC26",
            "displayName": "Kruker Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StampC27", <DisplayNameModel>{
            "key": "item:StampC27",
            "namespace": "item",
            "internalName": "StampC27",
            "displayName": "Corale Stamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneWe", <DisplayNameModel>{
            "key": "item:StoneWe",
            "namespace": "item",
            "internalName": "StoneWe",
            "displayName": "Easter Weapon Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneWeb", <DisplayNameModel>{
            "key": "item:StoneWeb",
            "namespace": "item",
            "internalName": "StoneWeb",
            "displayName": "Summer Weapon Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW1", <DisplayNameModel>{
            "key": "item:StoneW1",
            "namespace": "item",
            "internalName": "StoneW1",
            "displayName": "Weapon Upgrade Stone I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW2", <DisplayNameModel>{
            "key": "item:StoneW2",
            "namespace": "item",
            "internalName": "StoneW2",
            "displayName": "Weapon Upgrade Stone II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW3", <DisplayNameModel>{
            "key": "item:StoneW3",
            "namespace": "item",
            "internalName": "StoneW3",
            "displayName": "Weapon Upgrade Stone III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW3b", <DisplayNameModel>{
            "key": "item:StoneW3b",
            "namespace": "item",
            "internalName": "StoneW3b",
            "displayName": "Weapon Upgrade Stone C",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW6", <DisplayNameModel>{
            "key": "item:StoneW6",
            "namespace": "item",
            "internalName": "StoneW6",
            "displayName": "Warped Weapon Upgrade Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW4", <DisplayNameModel>{
            "key": "item:StoneW4",
            "namespace": "item",
            "internalName": "StoneW4",
            "displayName": "Weapon Upgrade Stone IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW5", <DisplayNameModel>{
            "key": "item:StoneW5",
            "namespace": "item",
            "internalName": "StoneW5",
            "displayName": "Weapon Upgrade Stone V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW7", <DisplayNameModel>{
            "key": "item:StoneW7",
            "namespace": "item",
            "internalName": "StoneW7",
            "displayName": "Weapon Upgrade Stone SK",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW8", <DisplayNameModel>{
            "key": "item:StoneW8",
            "namespace": "item",
            "internalName": "StoneW8",
            "displayName": "Weapon Upgrade Stone VI",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneW9", <DisplayNameModel>{
            "key": "item:StoneW9",
            "namespace": "item",
            "internalName": "StoneW9",
            "displayName": "Weapon Upgrade Stone VII",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneAe", <DisplayNameModel>{
            "key": "item:StoneAe",
            "namespace": "item",
            "internalName": "StoneAe",
            "displayName": "Easter Armor Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneAeB", <DisplayNameModel>{
            "key": "item:StoneAeB",
            "namespace": "item",
            "internalName": "StoneAeB",
            "displayName": "Summer Armor Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA1", <DisplayNameModel>{
            "key": "item:StoneA1",
            "namespace": "item",
            "internalName": "StoneA1",
            "displayName": "Armor Upgrade Stone I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA1b", <DisplayNameModel>{
            "key": "item:StoneA1b",
            "namespace": "item",
            "internalName": "StoneA1b",
            "displayName": "Armor Upgrade Stone G",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA2", <DisplayNameModel>{
            "key": "item:StoneA2",
            "namespace": "item",
            "internalName": "StoneA2",
            "displayName": "Armor Upgrade Stone II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA2b", <DisplayNameModel>{
            "key": "item:StoneA2b",
            "namespace": "item",
            "internalName": "StoneA2b",
            "displayName": "Armor Upgrade Stone B",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA3", <DisplayNameModel>{
            "key": "item:StoneA3",
            "namespace": "item",
            "internalName": "StoneA3",
            "displayName": "Armor Upgrade Stone III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA3b", <DisplayNameModel>{
            "key": "item:StoneA3b",
            "namespace": "item",
            "internalName": "StoneA3b",
            "displayName": "Armor Upgrade Stone C",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA4", <DisplayNameModel>{
            "key": "item:StoneA4",
            "namespace": "item",
            "internalName": "StoneA4",
            "displayName": "Armor Upgrade Stone IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA5", <DisplayNameModel>{
            "key": "item:StoneA5",
            "namespace": "item",
            "internalName": "StoneA5",
            "displayName": "Armor Upgrade Stone V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA6", <DisplayNameModel>{
            "key": "item:StoneA6",
            "namespace": "item",
            "internalName": "StoneA6",
            "displayName": "Armor Upgrade Stone SK",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA7", <DisplayNameModel>{
            "key": "item:StoneA7",
            "namespace": "item",
            "internalName": "StoneA7",
            "displayName": "Armor Upgrade Stone VI",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneA8", <DisplayNameModel>{
            "key": "item:StoneA8",
            "namespace": "item",
            "internalName": "StoneA8",
            "displayName": "Armor Upgrade Stone VII",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneTe", <DisplayNameModel>{
            "key": "item:StoneTe",
            "namespace": "item",
            "internalName": "StoneTe",
            "displayName": "Easter Tool Upgrade Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT1", <DisplayNameModel>{
            "key": "item:StoneT1",
            "namespace": "item",
            "internalName": "StoneT1",
            "displayName": "Tool Upgrade Stone I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT1e", <DisplayNameModel>{
            "key": "item:StoneT1e",
            "namespace": "item",
            "internalName": "StoneT1e",
            "displayName": "Giftmas Tool Upgrade Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT1eb", <DisplayNameModel>{
            "key": "item:StoneT1eb",
            "namespace": "item",
            "internalName": "StoneT1eb",
            "displayName": "Summer Tool Upgrade Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT2", <DisplayNameModel>{
            "key": "item:StoneT2",
            "namespace": "item",
            "internalName": "StoneT2",
            "displayName": "Tool Upgrade Stone II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT3", <DisplayNameModel>{
            "key": "item:StoneT3",
            "namespace": "item",
            "internalName": "StoneT3",
            "displayName": "Tool Upgrade Stone III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT4", <DisplayNameModel>{
            "key": "item:StoneT4",
            "namespace": "item",
            "internalName": "StoneT4",
            "displayName": "Tool Upgrade Stone IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT5", <DisplayNameModel>{
            "key": "item:StoneT5",
            "namespace": "item",
            "internalName": "StoneT5",
            "displayName": "Tool Upgrade Stone V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT6", <DisplayNameModel>{
            "key": "item:StoneT6",
            "namespace": "item",
            "internalName": "StoneT6",
            "displayName": "Tool Upgrade Stone SK",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT7", <DisplayNameModel>{
            "key": "item:StoneT7",
            "namespace": "item",
            "internalName": "StoneT7",
            "displayName": "Tool Upgrade Stone VI",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneT8", <DisplayNameModel>{
            "key": "item:StoneT8",
            "namespace": "item",
            "internalName": "StoneT8",
            "displayName": "Tool Upgrade Stone VII",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneHelm1", <DisplayNameModel>{
            "key": "item:StoneHelm1",
            "namespace": "item",
            "internalName": "StoneHelm1",
            "displayName": "Helmet Upgrade Stone I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneHelm6", <DisplayNameModel>{
            "key": "item:StoneHelm6",
            "namespace": "item",
            "internalName": "StoneHelm6",
            "displayName": "Warped Helmet Upgrade Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneHelm1b", <DisplayNameModel>{
            "key": "item:StoneHelm1b",
            "namespace": "item",
            "internalName": "StoneHelm1b",
            "displayName": "Giftmas Helmet Upgrade Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneHelm7", <DisplayNameModel>{
            "key": "item:StoneHelm7",
            "namespace": "item",
            "internalName": "StoneHelm7",
            "displayName": "Helmet Upgrade Stone SK",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneZ1", <DisplayNameModel>{
            "key": "item:StoneZ1",
            "namespace": "item",
            "internalName": "StoneZ1",
            "displayName": "Mystery Upgrade Stone I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneZ2", <DisplayNameModel>{
            "key": "item:StoneZ2",
            "namespace": "item",
            "internalName": "StoneZ2",
            "displayName": "Mystery Upgrade Stone II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneZ3", <DisplayNameModel>{
            "key": "item:StoneZ3",
            "namespace": "item",
            "internalName": "StoneZ3",
            "displayName": "Mystery Upgrade Stone III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneZ4", <DisplayNameModel>{
            "key": "item:StoneZ4",
            "namespace": "item",
            "internalName": "StoneZ4",
            "displayName": "Mystery Upgrade Stone IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StonePremSTR", <DisplayNameModel>{
            "key": "item:StonePremSTR",
            "namespace": "item",
            "internalName": "StonePremSTR",
            "displayName": "Premium STR Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StonePremAGI", <DisplayNameModel>{
            "key": "item:StonePremAGI",
            "namespace": "item",
            "internalName": "StonePremAGI",
            "displayName": "Premium AGI Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StonePremWIS", <DisplayNameModel>{
            "key": "item:StonePremWIS",
            "namespace": "item",
            "internalName": "StonePremWIS",
            "displayName": "Premium WIS Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StonePremLUK", <DisplayNameModel>{
            "key": "item:StonePremLUK",
            "namespace": "item",
            "internalName": "StonePremLUK",
            "displayName": "Premium LUK Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:IceMountains2", <DisplayNameModel>{
            "key": "item:IceMountains2",
            "namespace": "item",
            "internalName": "IceMountains2",
            "displayName": "Ice A La Crem",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Hgg", <DisplayNameModel>{
            "key": "item:Hgg",
            "namespace": "item",
            "internalName": "Hgg",
            "displayName": "Minuteglass",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Starlight", <DisplayNameModel>{
            "key": "item:Starlight",
            "namespace": "item",
            "internalName": "Starlight",
            "displayName": "Starlight Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:AlienTreetutorial", <DisplayNameModel>{
            "key": "item:AlienTreetutorial",
            "namespace": "item",
            "internalName": "AlienTreetutorial",
            "displayName": "Alien Logs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWeapons2", <DisplayNameModel>{
            "key": "item:EquipmentWeapons2",
            "namespace": "item",
            "internalName": "EquipmentWeapons2",
            "displayName": "Flesh Reaper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Secretstone", <DisplayNameModel>{
            "key": "item:Secretstone",
            "namespace": "item",
            "internalName": "Secretstone",
            "displayName": "Secretstone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy1", <DisplayNameModel>{
            "key": "item:Timecandy1",
            "namespace": "item",
            "internalName": "Timecandy1",
            "displayName": "1 HR Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy2", <DisplayNameModel>{
            "key": "item:Timecandy2",
            "namespace": "item",
            "internalName": "Timecandy2",
            "displayName": "2 HR Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy3", <DisplayNameModel>{
            "key": "item:Timecandy3",
            "namespace": "item",
            "internalName": "Timecandy3",
            "displayName": "4 HR Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy4", <DisplayNameModel>{
            "key": "item:Timecandy4",
            "namespace": "item",
            "internalName": "Timecandy4",
            "displayName": "12 HR Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy5", <DisplayNameModel>{
            "key": "item:Timecandy5",
            "namespace": "item",
            "internalName": "Timecandy5",
            "displayName": "24 HR Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy6", <DisplayNameModel>{
            "key": "item:Timecandy6",
            "namespace": "item",
            "internalName": "Timecandy6",
            "displayName": "72 HR Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy7", <DisplayNameModel>{
            "key": "item:Timecandy7",
            "namespace": "item",
            "internalName": "Timecandy7",
            "displayName": "Steamy Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy8", <DisplayNameModel>{
            "key": "item:Timecandy8",
            "namespace": "item",
            "internalName": "Timecandy8",
            "displayName": "Spooky Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy9", <DisplayNameModel>{
            "key": "item:Timecandy9",
            "namespace": "item",
            "internalName": "Timecandy9",
            "displayName": "Cosmic Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Timecandy10", <DisplayNameModel>{
            "key": "item:Timecandy10",
            "namespace": "item",
            "internalName": "Timecandy10",
            "displayName": "Spirit Time Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag1", <DisplayNameModel>{
            "key": "item:InvBag1",
            "namespace": "item",
            "internalName": "InvBag1",
            "displayName": "Inventory Bag A",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag2", <DisplayNameModel>{
            "key": "item:InvBag2",
            "namespace": "item",
            "internalName": "InvBag2",
            "displayName": "Inventory Bag B",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag3", <DisplayNameModel>{
            "key": "item:InvBag3",
            "namespace": "item",
            "internalName": "InvBag3",
            "displayName": "Inventory Bag C",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag4", <DisplayNameModel>{
            "key": "item:InvBag4",
            "namespace": "item",
            "internalName": "InvBag4",
            "displayName": "Inventory Bag D",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag5", <DisplayNameModel>{
            "key": "item:InvBag5",
            "namespace": "item",
            "internalName": "InvBag5",
            "displayName": "Inventory Bag E",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag6", <DisplayNameModel>{
            "key": "item:InvBag6",
            "namespace": "item",
            "internalName": "InvBag6",
            "displayName": "Inventory Bag F",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag7", <DisplayNameModel>{
            "key": "item:InvBag7",
            "namespace": "item",
            "internalName": "InvBag7",
            "displayName": "Inventory Bag G",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag8", <DisplayNameModel>{
            "key": "item:InvBag8",
            "namespace": "item",
            "internalName": "InvBag8",
            "displayName": "Inventory Bag H",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag9", <DisplayNameModel>{
            "key": "item:InvBag9",
            "namespace": "item",
            "internalName": "InvBag9",
            "displayName": "Inventory Bag I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag21", <DisplayNameModel>{
            "key": "item:InvBag21",
            "namespace": "item",
            "internalName": "InvBag21",
            "displayName": "Inventory Bag U",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag22", <DisplayNameModel>{
            "key": "item:InvBag22",
            "namespace": "item",
            "internalName": "InvBag22",
            "displayName": "Inventory Bag V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag23", <DisplayNameModel>{
            "key": "item:InvBag23",
            "namespace": "item",
            "internalName": "InvBag23",
            "displayName": "Inventory Bag W",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag24", <DisplayNameModel>{
            "key": "item:InvBag24",
            "namespace": "item",
            "internalName": "InvBag24",
            "displayName": "Inventory Bag X",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag25", <DisplayNameModel>{
            "key": "item:InvBag25",
            "namespace": "item",
            "internalName": "InvBag25",
            "displayName": "Inventory Bag Y",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag26", <DisplayNameModel>{
            "key": "item:InvBag26",
            "namespace": "item",
            "internalName": "InvBag26",
            "displayName": "Inventory Bag Z",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag100", <DisplayNameModel>{
            "key": "item:InvBag100",
            "namespace": "item",
            "internalName": "InvBag100",
            "displayName": "Snakeskinventory Bag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag101", <DisplayNameModel>{
            "key": "item:InvBag101",
            "namespace": "item",
            "internalName": "InvBag101",
            "displayName": "Totally Normal and not fake Bag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag102", <DisplayNameModel>{
            "key": "item:InvBag102",
            "namespace": "item",
            "internalName": "InvBag102",
            "displayName": "Blunderbag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag103", <DisplayNameModel>{
            "key": "item:InvBag103",
            "namespace": "item",
            "internalName": "InvBag103",
            "displayName": "Sandy Satchel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag104", <DisplayNameModel>{
            "key": "item:InvBag104",
            "namespace": "item",
            "internalName": "InvBag104",
            "displayName": "Bummo Bag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag105", <DisplayNameModel>{
            "key": "item:InvBag105",
            "namespace": "item",
            "internalName": "InvBag105",
            "displayName": "Capitalist Case",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag106", <DisplayNameModel>{
            "key": "item:InvBag106",
            "namespace": "item",
            "internalName": "InvBag106",
            "displayName": "Wealthy Wallet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag107", <DisplayNameModel>{
            "key": "item:InvBag107",
            "namespace": "item",
            "internalName": "InvBag107",
            "displayName": "Prosperous Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag108", <DisplayNameModel>{
            "key": "item:InvBag108",
            "namespace": "item",
            "internalName": "InvBag108",
            "displayName": "Sack of Success",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag109", <DisplayNameModel>{
            "key": "item:InvBag109",
            "namespace": "item",
            "internalName": "InvBag109",
            "displayName": "Shivering Sack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag110", <DisplayNameModel>{
            "key": "item:InvBag110",
            "namespace": "item",
            "internalName": "InvBag110",
            "displayName": "Mamooth Hide Bag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag111", <DisplayNameModel>{
            "key": "item:InvBag111",
            "namespace": "item",
            "internalName": "InvBag111",
            "displayName": "Peeper Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag112", <DisplayNameModel>{
            "key": "item:InvBag112",
            "namespace": "item",
            "internalName": "InvBag112",
            "displayName": "4th Anniversary Bag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag113", <DisplayNameModel>{
            "key": "item:InvBag113",
            "namespace": "item",
            "internalName": "InvBag113",
            "displayName": "Treasure Totebag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag114", <DisplayNameModel>{
            "key": "item:InvBag114",
            "namespace": "item",
            "internalName": "InvBag114",
            "displayName": "Rucksack of Riches",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvBag115", <DisplayNameModel>{
            "key": "item:InvBag115",
            "namespace": "item",
            "internalName": "InvBag115",
            "displayName": "Loot Luggage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage1", <DisplayNameModel>{
            "key": "item:InvStorage1",
            "namespace": "item",
            "internalName": "InvStorage1",
            "displayName": "Storage Chest 1",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage2", <DisplayNameModel>{
            "key": "item:InvStorage2",
            "namespace": "item",
            "internalName": "InvStorage2",
            "displayName": "Storage Chest 2",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage3", <DisplayNameModel>{
            "key": "item:InvStorage3",
            "namespace": "item",
            "internalName": "InvStorage3",
            "displayName": "Storage Chest 3",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage4", <DisplayNameModel>{
            "key": "item:InvStorage4",
            "namespace": "item",
            "internalName": "InvStorage4",
            "displayName": "Storage Chest 4",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage5", <DisplayNameModel>{
            "key": "item:InvStorage5",
            "namespace": "item",
            "internalName": "InvStorage5",
            "displayName": "Storage Chest 5",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage6", <DisplayNameModel>{
            "key": "item:InvStorage6",
            "namespace": "item",
            "internalName": "InvStorage6",
            "displayName": "Storage Chest 6",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage7", <DisplayNameModel>{
            "key": "item:InvStorage7",
            "namespace": "item",
            "internalName": "InvStorage7",
            "displayName": "Storage Chest 7",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage8", <DisplayNameModel>{
            "key": "item:InvStorage8",
            "namespace": "item",
            "internalName": "InvStorage8",
            "displayName": "Storage Chest 8",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage9", <DisplayNameModel>{
            "key": "item:InvStorage9",
            "namespace": "item",
            "internalName": "InvStorage9",
            "displayName": "Storage Chest 9",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage10", <DisplayNameModel>{
            "key": "item:InvStorage10",
            "namespace": "item",
            "internalName": "InvStorage10",
            "displayName": "Storage Chest 10",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage11", <DisplayNameModel>{
            "key": "item:InvStorage11",
            "namespace": "item",
            "internalName": "InvStorage11",
            "displayName": "Storage Chest 11",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage12", <DisplayNameModel>{
            "key": "item:InvStorage12",
            "namespace": "item",
            "internalName": "InvStorage12",
            "displayName": "Storage Chest 12",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage13", <DisplayNameModel>{
            "key": "item:InvStorage13",
            "namespace": "item",
            "internalName": "InvStorage13",
            "displayName": "Storage Chest 13",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage14", <DisplayNameModel>{
            "key": "item:InvStorage14",
            "namespace": "item",
            "internalName": "InvStorage14",
            "displayName": "Storage Chest 14",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage15", <DisplayNameModel>{
            "key": "item:InvStorage15",
            "namespace": "item",
            "internalName": "InvStorage15",
            "displayName": "Storage Chest 15",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage16", <DisplayNameModel>{
            "key": "item:InvStorage16",
            "namespace": "item",
            "internalName": "InvStorage16",
            "displayName": "Storage Chest 16",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage17", <DisplayNameModel>{
            "key": "item:InvStorage17",
            "namespace": "item",
            "internalName": "InvStorage17",
            "displayName": "Storage Chest 17",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage18", <DisplayNameModel>{
            "key": "item:InvStorage18",
            "namespace": "item",
            "internalName": "InvStorage18",
            "displayName": "Storage Chest 18",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage19", <DisplayNameModel>{
            "key": "item:InvStorage19",
            "namespace": "item",
            "internalName": "InvStorage19",
            "displayName": "Storage Chest 19",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage20", <DisplayNameModel>{
            "key": "item:InvStorage20",
            "namespace": "item",
            "internalName": "InvStorage20",
            "displayName": "Storage Chest 20",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage21", <DisplayNameModel>{
            "key": "item:InvStorage21",
            "namespace": "item",
            "internalName": "InvStorage21",
            "displayName": "Storage Chest 21",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage22", <DisplayNameModel>{
            "key": "item:InvStorage22",
            "namespace": "item",
            "internalName": "InvStorage22",
            "displayName": "Storage Chest 22",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage23", <DisplayNameModel>{
            "key": "item:InvStorage23",
            "namespace": "item",
            "internalName": "InvStorage23",
            "displayName": "Storage Chest 23",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage24", <DisplayNameModel>{
            "key": "item:InvStorage24",
            "namespace": "item",
            "internalName": "InvStorage24",
            "displayName": "Storage Chest 24",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage25", <DisplayNameModel>{
            "key": "item:InvStorage25",
            "namespace": "item",
            "internalName": "InvStorage25",
            "displayName": "Storage Chest 25",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage26", <DisplayNameModel>{
            "key": "item:InvStorage26",
            "namespace": "item",
            "internalName": "InvStorage26",
            "displayName": "Storage Chest 26",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage27", <DisplayNameModel>{
            "key": "item:InvStorage27",
            "namespace": "item",
            "internalName": "InvStorage27",
            "displayName": "Storage Chest 27",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage28", <DisplayNameModel>{
            "key": "item:InvStorage28",
            "namespace": "item",
            "internalName": "InvStorage28",
            "displayName": "Storage Chest 28",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage29", <DisplayNameModel>{
            "key": "item:InvStorage29",
            "namespace": "item",
            "internalName": "InvStorage29",
            "displayName": "Storage Chest 29",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage30", <DisplayNameModel>{
            "key": "item:InvStorage30",
            "namespace": "item",
            "internalName": "InvStorage30",
            "displayName": "Storage Chest 30",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage31", <DisplayNameModel>{
            "key": "item:InvStorage31",
            "namespace": "item",
            "internalName": "InvStorage31",
            "displayName": "Storage Chest 31",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage32", <DisplayNameModel>{
            "key": "item:InvStorage32",
            "namespace": "item",
            "internalName": "InvStorage32",
            "displayName": "Storage Chest 32",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage33", <DisplayNameModel>{
            "key": "item:InvStorage33",
            "namespace": "item",
            "internalName": "InvStorage33",
            "displayName": "Storage Chest 33",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage34", <DisplayNameModel>{
            "key": "item:InvStorage34",
            "namespace": "item",
            "internalName": "InvStorage34",
            "displayName": "Storage Chest 34",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage35", <DisplayNameModel>{
            "key": "item:InvStorage35",
            "namespace": "item",
            "internalName": "InvStorage35",
            "displayName": "Storage Chest 35",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage36", <DisplayNameModel>{
            "key": "item:InvStorage36",
            "namespace": "item",
            "internalName": "InvStorage36",
            "displayName": "Storage Chest 36",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage37", <DisplayNameModel>{
            "key": "item:InvStorage37",
            "namespace": "item",
            "internalName": "InvStorage37",
            "displayName": "Storage Chest 37",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage38", <DisplayNameModel>{
            "key": "item:InvStorage38",
            "namespace": "item",
            "internalName": "InvStorage38",
            "displayName": "Storage Chest 38",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage39", <DisplayNameModel>{
            "key": "item:InvStorage39",
            "namespace": "item",
            "internalName": "InvStorage39",
            "displayName": "Storage Chest 39",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage40", <DisplayNameModel>{
            "key": "item:InvStorage40",
            "namespace": "item",
            "internalName": "InvStorage40",
            "displayName": "Storage Chest 40",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage41", <DisplayNameModel>{
            "key": "item:InvStorage41",
            "namespace": "item",
            "internalName": "InvStorage41",
            "displayName": "Storage Chest 41",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage42", <DisplayNameModel>{
            "key": "item:InvStorage42",
            "namespace": "item",
            "internalName": "InvStorage42",
            "displayName": "Storage Chest 42",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorageF", <DisplayNameModel>{
            "key": "item:InvStorageF",
            "namespace": "item",
            "internalName": "InvStorageF",
            "displayName": "Dank Paypay Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorageS", <DisplayNameModel>{
            "key": "item:InvStorageS",
            "namespace": "item",
            "internalName": "InvStorageS",
            "displayName": "Gelatinous Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorageC", <DisplayNameModel>{
            "key": "item:InvStorageC",
            "namespace": "item",
            "internalName": "InvStorageC",
            "displayName": "Cheesy Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorageD", <DisplayNameModel>{
            "key": "item:InvStorageD",
            "namespace": "item",
            "internalName": "InvStorageD",
            "displayName": "Woodlin Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorageN", <DisplayNameModel>{
            "key": "item:InvStorageN",
            "namespace": "item",
            "internalName": "InvStorageN",
            "displayName": "Ninja Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorageH", <DisplayNameModel>{
            "key": "item:InvStorageH",
            "namespace": "item",
            "internalName": "InvStorageH",
            "displayName": "Holiday Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorageL", <DisplayNameModel>{
            "key": "item:InvStorageL",
            "namespace": "item",
            "internalName": "InvStorageL",
            "displayName": "Valenslime Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorageZ", <DisplayNameModel>{
            "key": "item:InvStorageZ",
            "namespace": "item",
            "internalName": "InvStorageZ",
            "displayName": "Buried Treasure Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line1", <DisplayNameModel>{
            "key": "item:Line1",
            "namespace": "item",
            "internalName": "Line1",
            "displayName": "Copper Twine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line2", <DisplayNameModel>{
            "key": "item:Line2",
            "namespace": "item",
            "internalName": "Line2",
            "displayName": "Silver Twine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line3", <DisplayNameModel>{
            "key": "item:Line3",
            "namespace": "item",
            "internalName": "Line3",
            "displayName": "Gold Twine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line4", <DisplayNameModel>{
            "key": "item:Line4",
            "namespace": "item",
            "internalName": "Line4",
            "displayName": "Platinum Twine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line5", <DisplayNameModel>{
            "key": "item:Line5",
            "namespace": "item",
            "internalName": "Line5",
            "displayName": "Leafy Vines",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line6", <DisplayNameModel>{
            "key": "item:Line6",
            "namespace": "item",
            "internalName": "Line6",
            "displayName": "Fun Flags",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line7", <DisplayNameModel>{
            "key": "item:Line7",
            "namespace": "item",
            "internalName": "Line7",
            "displayName": "Electrical Wiring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line8", <DisplayNameModel>{
            "key": "item:Line8",
            "namespace": "item",
            "internalName": "Line8",
            "displayName": "Wiener Links",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line9", <DisplayNameModel>{
            "key": "item:Line9",
            "namespace": "item",
            "internalName": "Line9",
            "displayName": "Zeus Gon Fishin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line10", <DisplayNameModel>{
            "key": "item:Line10",
            "namespace": "item",
            "internalName": "Line10",
            "displayName": "Needledrop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line11", <DisplayNameModel>{
            "key": "item:Line11",
            "namespace": "item",
            "internalName": "Line11",
            "displayName": "Scripticus Spoons",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line12", <DisplayNameModel>{
            "key": "item:Line12",
            "namespace": "item",
            "internalName": "Line12",
            "displayName": "Its a Boy Celebration",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line13", <DisplayNameModel>{
            "key": "item:Line13",
            "namespace": "item",
            "internalName": "Line13",
            "displayName": "Its a Girl Celebration",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Line14", <DisplayNameModel>{
            "key": "item:Line14",
            "namespace": "item",
            "internalName": "Line14",
            "displayName": "Its Alright Celebration",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight1", <DisplayNameModel>{
            "key": "item:Weight1",
            "namespace": "item",
            "internalName": "Weight1",
            "displayName": "Wormie Weight",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight2", <DisplayNameModel>{
            "key": "item:Weight2",
            "namespace": "item",
            "internalName": "Weight2",
            "displayName": "Iron Hook",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight3", <DisplayNameModel>{
            "key": "item:Weight3",
            "namespace": "item",
            "internalName": "Weight3",
            "displayName": "Basic Bobber",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight4", <DisplayNameModel>{
            "key": "item:Weight4",
            "namespace": "item",
            "internalName": "Weight4",
            "displayName": "Dualhook Prongs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight5", <DisplayNameModel>{
            "key": "item:Weight5",
            "namespace": "item",
            "internalName": "Weight5",
            "displayName": "One Pound of Steel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight6", <DisplayNameModel>{
            "key": "item:Weight6",
            "namespace": "item",
            "internalName": "Weight6",
            "displayName": "One Pound of Feathers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight7", <DisplayNameModel>{
            "key": "item:Weight7",
            "namespace": "item",
            "internalName": "Weight7",
            "displayName": "Massless Unit for Physics Questions",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight8", <DisplayNameModel>{
            "key": "item:Weight8",
            "namespace": "item",
            "internalName": "Weight8",
            "displayName": "Literal Elephant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight9", <DisplayNameModel>{
            "key": "item:Weight9",
            "namespace": "item",
            "internalName": "Weight9",
            "displayName": "Valve Patented Circle Thingies",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight10", <DisplayNameModel>{
            "key": "item:Weight10",
            "namespace": "item",
            "internalName": "Weight10",
            "displayName": "Dynamite",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight11", <DisplayNameModel>{
            "key": "item:Weight11",
            "namespace": "item",
            "internalName": "Weight11",
            "displayName": "Not Dynamite",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight12", <DisplayNameModel>{
            "key": "item:Weight12",
            "namespace": "item",
            "internalName": "Weight12",
            "displayName": "Triple Threat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight13", <DisplayNameModel>{
            "key": "item:Weight13",
            "namespace": "item",
            "internalName": "Weight13",
            "displayName": "Crash Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Weight14", <DisplayNameModel>{
            "key": "item:Weight14",
            "namespace": "item",
            "internalName": "Weight14",
            "displayName": "Fat Albert",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:InvStorage99", <DisplayNameModel>{
            "key": "item:InvStorage99",
            "namespace": "item",
            "internalName": "InvStorage99",
            "displayName": "Cosmic Storage Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spice0", <DisplayNameModel>{
            "key": "item:Spice0",
            "namespace": "item",
            "internalName": "Spice0",
            "displayName": "Spice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spice6", <DisplayNameModel>{
            "key": "item:Spice6",
            "namespace": "item",
            "internalName": "Spice6",
            "displayName": "Spice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Spice9", <DisplayNameModel>{
            "key": "item:Spice9",
            "namespace": "item",
            "internalName": "Spice9",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SailTr1", <DisplayNameModel>{
            "key": "item:SailTr1",
            "namespace": "item",
            "internalName": "SailTr1",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SailTr9", <DisplayNameModel>{
            "key": "item:SailTr9",
            "namespace": "item",
            "internalName": "SailTr9",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SailTr11", <DisplayNameModel>{
            "key": "item:SailTr11",
            "namespace": "item",
            "internalName": "SailTr11",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SailTr13", <DisplayNameModel>{
            "key": "item:SailTr13",
            "namespace": "item",
            "internalName": "SailTr13",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SailTr20", <DisplayNameModel>{
            "key": "item:SailTr20",
            "namespace": "item",
            "internalName": "SailTr20",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SailTr24", <DisplayNameModel>{
            "key": "item:SailTr24",
            "namespace": "item",
            "internalName": "SailTr24",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SailTr28", <DisplayNameModel>{
            "key": "item:SailTr28",
            "namespace": "item",
            "internalName": "SailTr28",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bits", <DisplayNameModel>{
            "key": "item:Bits",
            "namespace": "item",
            "internalName": "Bits",
            "displayName": "Bits",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item0", <DisplayNameModel>{
            "key": "item:W6item0",
            "namespace": "item",
            "internalName": "W6item0",
            "displayName": "Error Item",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item1", <DisplayNameModel>{
            "key": "item:W6item1",
            "namespace": "item",
            "internalName": "W6item1",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item2", <DisplayNameModel>{
            "key": "item:W6item2",
            "namespace": "item",
            "internalName": "W6item2",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item3", <DisplayNameModel>{
            "key": "item:W6item3",
            "namespace": "item",
            "internalName": "W6item3",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item4", <DisplayNameModel>{
            "key": "item:W6item4",
            "namespace": "item",
            "internalName": "W6item4",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item5", <DisplayNameModel>{
            "key": "item:W6item5",
            "namespace": "item",
            "internalName": "W6item5",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item6", <DisplayNameModel>{
            "key": "item:W6item6",
            "namespace": "item",
            "internalName": "W6item6",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item7", <DisplayNameModel>{
            "key": "item:W6item7",
            "namespace": "item",
            "internalName": "W6item7",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item8", <DisplayNameModel>{
            "key": "item:W6item8",
            "namespace": "item",
            "internalName": "W6item8",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item9", <DisplayNameModel>{
            "key": "item:W6item9",
            "namespace": "item",
            "internalName": "W6item9",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W6item10", <DisplayNameModel>{
            "key": "item:W6item10",
            "namespace": "item",
            "internalName": "W6item10",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:W7item0", <DisplayNameModel>{
            "key": "item:W7item0",
            "namespace": "item",
            "internalName": "W7item0",
            "displayName": "Rockenstone",
            "decidedBy": DecidedByEnum.HAUL
        }),
        new DisplayNameBase("item:W7item1", <DisplayNameModel>{
            "key": "item:W7item1",
            "namespace": "item",
            "internalName": "W7item1",
            "displayName": "Sheetmetal",
            "decidedBy": DecidedByEnum.HAUL
        }),
        new DisplayNameBase("item:W7item2", <DisplayNameModel>{
            "key": "item:W7item2",
            "namespace": "item",
            "internalName": "W7item2",
            "displayName": "Popcorn",
            "decidedBy": DecidedByEnum.HAUL
        }),
        new DisplayNameBase("item:W7item3", <DisplayNameModel>{
            "key": "item:W7item3",
            "namespace": "item",
            "internalName": "W7item3",
            "displayName": "Pillario",
            "decidedBy": DecidedByEnum.HAUL
        }),
        new DisplayNameBase("item:Ladle", <DisplayNameModel>{
            "key": "item:Ladle",
            "namespace": "item",
            "internalName": "Ladle",
            "displayName": "Cooking Ladle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PetEgg", <DisplayNameModel>{
            "key": "item:PetEgg",
            "namespace": "item",
            "internalName": "PetEgg",
            "displayName": "Mob Egg",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Genetic0", <DisplayNameModel>{
            "key": "item:Genetic0",
            "namespace": "item",
            "internalName": "Genetic0",
            "displayName": "Grassy Gene Spiral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Genetic1", <DisplayNameModel>{
            "key": "item:Genetic1",
            "namespace": "item",
            "internalName": "Genetic1",
            "displayName": "YumYumy Gene Spiral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Genetic2", <DisplayNameModel>{
            "key": "item:Genetic2",
            "namespace": "item",
            "internalName": "Genetic2",
            "displayName": "Tundric Gene Spiral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Genetic3", <DisplayNameModel>{
            "key": "item:Genetic3",
            "namespace": "item",
            "internalName": "Genetic3",
            "displayName": "Nebulous Gene Spiral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery1", <DisplayNameModel>{
            "key": "item:Refinery1",
            "namespace": "item",
            "internalName": "Refinery1",
            "displayName": "Redox Salts",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery2", <DisplayNameModel>{
            "key": "item:Refinery2",
            "namespace": "item",
            "internalName": "Refinery2",
            "displayName": "Explosive Salts",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery3", <DisplayNameModel>{
            "key": "item:Refinery3",
            "namespace": "item",
            "internalName": "Refinery3",
            "displayName": "Spontaneity Salts",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery4", <DisplayNameModel>{
            "key": "item:Refinery4",
            "namespace": "item",
            "internalName": "Refinery4",
            "displayName": "Dioxide Synthesis",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery5", <DisplayNameModel>{
            "key": "item:Refinery5",
            "namespace": "item",
            "internalName": "Refinery5",
            "displayName": "Purple Salt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery6", <DisplayNameModel>{
            "key": "item:Refinery6",
            "namespace": "item",
            "internalName": "Refinery6",
            "displayName": "Nullo Salt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery7", <DisplayNameModel>{
            "key": "item:Refinery7",
            "namespace": "item",
            "internalName": "Refinery7",
            "displayName": "Crosslink Salt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery8", <DisplayNameModel>{
            "key": "item:Refinery8",
            "namespace": "item",
            "internalName": "Refinery8",
            "displayName": "Propagated Salt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Refinery9", <DisplayNameModel>{
            "key": "item:Refinery9",
            "namespace": "item",
            "internalName": "Refinery9",
            "displayName": "Anionic Salt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat1", <DisplayNameModel>{
            "key": "item:CraftMat1",
            "namespace": "item",
            "internalName": "CraftMat1",
            "displayName": "Thread",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat2", <DisplayNameModel>{
            "key": "item:CraftMat2",
            "namespace": "item",
            "internalName": "CraftMat2",
            "displayName": "Crimson String",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat3", <DisplayNameModel>{
            "key": "item:CraftMat3",
            "namespace": "item",
            "internalName": "CraftMat3",
            "displayName": "Cue Tape",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat5", <DisplayNameModel>{
            "key": "item:CraftMat5",
            "namespace": "item",
            "internalName": "CraftMat5",
            "displayName": "Trusty Nails",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat6", <DisplayNameModel>{
            "key": "item:CraftMat6",
            "namespace": "item",
            "internalName": "CraftMat6",
            "displayName": "Boring Brick",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat7", <DisplayNameModel>{
            "key": "item:CraftMat7",
            "namespace": "item",
            "internalName": "CraftMat7",
            "displayName": "Chain Link",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat9", <DisplayNameModel>{
            "key": "item:CraftMat9",
            "namespace": "item",
            "internalName": "CraftMat9",
            "displayName": "Leather Hide",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat8", <DisplayNameModel>{
            "key": "item:CraftMat8",
            "namespace": "item",
            "internalName": "CraftMat8",
            "displayName": "Pinion Spur",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat10", <DisplayNameModel>{
            "key": "item:CraftMat10",
            "namespace": "item",
            "internalName": "CraftMat10",
            "displayName": "Lugi Bracket",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat11", <DisplayNameModel>{
            "key": "item:CraftMat11",
            "namespace": "item",
            "internalName": "CraftMat11",
            "displayName": "Purple Screw",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat12", <DisplayNameModel>{
            "key": "item:CraftMat12",
            "namespace": "item",
            "internalName": "CraftMat12",
            "displayName": "Thingymabob",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat13", <DisplayNameModel>{
            "key": "item:CraftMat13",
            "namespace": "item",
            "internalName": "CraftMat13",
            "displayName": "Tangled Cords",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat14", <DisplayNameModel>{
            "key": "item:CraftMat14",
            "namespace": "item",
            "internalName": "CraftMat14",
            "displayName": "PVC Pipe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat15", <DisplayNameModel>{
            "key": "item:CraftMat15",
            "namespace": "item",
            "internalName": "CraftMat15",
            "displayName": "Filler",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat16", <DisplayNameModel>{
            "key": "item:CraftMat16",
            "namespace": "item",
            "internalName": "CraftMat16",
            "displayName": "Filler",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CraftMat17", <DisplayNameModel>{
            "key": "item:CraftMat17",
            "namespace": "item",
            "internalName": "CraftMat17",
            "displayName": "Filler",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken8", <DisplayNameModel>{
            "key": "item:NPCtoken8",
            "namespace": "item",
            "internalName": "NPCtoken8",
            "displayName": "FILLER",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeG1", <DisplayNameModel>{
            "key": "item:BadgeG1",
            "namespace": "item",
            "internalName": "BadgeG1",
            "displayName": "Blunderhills NPC Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeG2", <DisplayNameModel>{
            "key": "item:BadgeG2",
            "namespace": "item",
            "internalName": "BadgeG2",
            "displayName": "Blunder Skills Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeG3", <DisplayNameModel>{
            "key": "item:BadgeG3",
            "namespace": "item",
            "internalName": "BadgeG3",
            "displayName": "Blunderhills Misc Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeD1", <DisplayNameModel>{
            "key": "item:BadgeD1",
            "namespace": "item",
            "internalName": "BadgeD1",
            "displayName": "Yumyum Desert NPC Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeD2", <DisplayNameModel>{
            "key": "item:BadgeD2",
            "namespace": "item",
            "internalName": "BadgeD2",
            "displayName": "Yumyum Skills Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeD3", <DisplayNameModel>{
            "key": "item:BadgeD3",
            "namespace": "item",
            "internalName": "BadgeD3",
            "displayName": "Yumyum Misc Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken1", <DisplayNameModel>{
            "key": "item:NPCtoken1",
            "namespace": "item",
            "internalName": "NPCtoken1",
            "displayName": "Easy Blunderhills NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken2", <DisplayNameModel>{
            "key": "item:NPCtoken2",
            "namespace": "item",
            "internalName": "NPCtoken2",
            "displayName": "Med Blunderhills NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken3", <DisplayNameModel>{
            "key": "item:NPCtoken3",
            "namespace": "item",
            "internalName": "NPCtoken3",
            "displayName": "Hard Blunderhills NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken5", <DisplayNameModel>{
            "key": "item:NPCtoken5",
            "namespace": "item",
            "internalName": "NPCtoken5",
            "displayName": "Woodsman Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken6", <DisplayNameModel>{
            "key": "item:NPCtoken6",
            "namespace": "item",
            "internalName": "NPCtoken6",
            "displayName": "Glumlee Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken4", <DisplayNameModel>{
            "key": "item:NPCtoken4",
            "namespace": "item",
            "internalName": "NPCtoken4",
            "displayName": "Stiltzcho Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken9", <DisplayNameModel>{
            "key": "item:NPCtoken9",
            "namespace": "item",
            "internalName": "NPCtoken9",
            "displayName": "Funguy Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken10", <DisplayNameModel>{
            "key": "item:NPCtoken10",
            "namespace": "item",
            "internalName": "NPCtoken10",
            "displayName": "Krunk Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken11", <DisplayNameModel>{
            "key": "item:NPCtoken11",
            "namespace": "item",
            "internalName": "NPCtoken11",
            "displayName": "Tiki Chief Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken13", <DisplayNameModel>{
            "key": "item:NPCtoken13",
            "namespace": "item",
            "internalName": "NPCtoken13",
            "displayName": "Dog Bone Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken7", <DisplayNameModel>{
            "key": "item:NPCtoken7",
            "namespace": "item",
            "internalName": "NPCtoken7",
            "displayName": "Papua Piggea Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest9", <DisplayNameModel>{
            "key": "item:Quest9",
            "namespace": "item",
            "internalName": "Quest9",
            "displayName": "Picnic Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken15", <DisplayNameModel>{
            "key": "item:NPCtoken15",
            "namespace": "item",
            "internalName": "NPCtoken15",
            "displayName": "TP Pete Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken12", <DisplayNameModel>{
            "key": "item:NPCtoken12",
            "namespace": "item",
            "internalName": "NPCtoken12",
            "displayName": "Sproutinald Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken14", <DisplayNameModel>{
            "key": "item:NPCtoken14",
            "namespace": "item",
            "internalName": "NPCtoken14",
            "displayName": "Dazey Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken16", <DisplayNameModel>{
            "key": "item:NPCtoken16",
            "namespace": "item",
            "internalName": "NPCtoken16",
            "displayName": "Bandit Bob Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken17", <DisplayNameModel>{
            "key": "item:NPCtoken17",
            "namespace": "item",
            "internalName": "NPCtoken17",
            "displayName": "Snake Jar Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken18", <DisplayNameModel>{
            "key": "item:NPCtoken18",
            "namespace": "item",
            "internalName": "NPCtoken18",
            "displayName": "Whattso Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken19", <DisplayNameModel>{
            "key": "item:NPCtoken19",
            "namespace": "item",
            "internalName": "NPCtoken19",
            "displayName": "Cowbo Jones Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken20", <DisplayNameModel>{
            "key": "item:NPCtoken20",
            "namespace": "item",
            "internalName": "NPCtoken20",
            "displayName": "Carpetiem Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken21", <DisplayNameModel>{
            "key": "item:NPCtoken21",
            "namespace": "item",
            "internalName": "NPCtoken21",
            "displayName": "Goldric Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken27", <DisplayNameModel>{
            "key": "item:NPCtoken27",
            "namespace": "item",
            "internalName": "NPCtoken27",
            "displayName": "Cattleprod Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken22", <DisplayNameModel>{
            "key": "item:NPCtoken22",
            "namespace": "item",
            "internalName": "NPCtoken22",
            "displayName": "Fishpaste Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken24", <DisplayNameModel>{
            "key": "item:NPCtoken24",
            "namespace": "item",
            "internalName": "NPCtoken24",
            "displayName": "Loominadi Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken25", <DisplayNameModel>{
            "key": "item:NPCtoken25",
            "namespace": "item",
            "internalName": "NPCtoken25",
            "displayName": "Djonnut Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken26", <DisplayNameModel>{
            "key": "item:NPCtoken26",
            "namespace": "item",
            "internalName": "NPCtoken26",
            "displayName": "Scubidew Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken23", <DisplayNameModel>{
            "key": "item:NPCtoken23",
            "namespace": "item",
            "internalName": "NPCtoken23",
            "displayName": "Wellington Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken28", <DisplayNameModel>{
            "key": "item:NPCtoken28",
            "namespace": "item",
            "internalName": "NPCtoken28",
            "displayName": "Easy Yumyum Dez NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken29", <DisplayNameModel>{
            "key": "item:NPCtoken29",
            "namespace": "item",
            "internalName": "NPCtoken29",
            "displayName": "Med Yumyum Dez NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken30", <DisplayNameModel>{
            "key": "item:NPCtoken30",
            "namespace": "item",
            "internalName": "NPCtoken30",
            "displayName": "Hard Yumyum Dez NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken31", <DisplayNameModel>{
            "key": "item:NPCtoken31",
            "namespace": "item",
            "internalName": "NPCtoken31",
            "displayName": "Lonely Hunter Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken32", <DisplayNameModel>{
            "key": "item:NPCtoken32",
            "namespace": "item",
            "internalName": "NPCtoken32",
            "displayName": "Hoggi Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken33", <DisplayNameModel>{
            "key": "item:NPCtoken33",
            "namespace": "item",
            "internalName": "NPCtoken33",
            "displayName": "Bellows Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken34", <DisplayNameModel>{
            "key": "item:NPCtoken34",
            "namespace": "item",
            "internalName": "NPCtoken34",
            "displayName": "Snouts Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken35", <DisplayNameModel>{
            "key": "item:NPCtoken35",
            "namespace": "item",
            "internalName": "NPCtoken35",
            "displayName": "Shuvelle Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken36", <DisplayNameModel>{
            "key": "item:NPCtoken36",
            "namespace": "item",
            "internalName": "NPCtoken36",
            "displayName": "Yondergreen Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken37", <DisplayNameModel>{
            "key": "item:NPCtoken37",
            "namespace": "item",
            "internalName": "NPCtoken37",
            "displayName": "Bill Brr Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken38", <DisplayNameModel>{
            "key": "item:NPCtoken38",
            "namespace": "item",
            "internalName": "NPCtoken38",
            "displayName": "Crystalswine Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken39", <DisplayNameModel>{
            "key": "item:NPCtoken39",
            "namespace": "item",
            "internalName": "NPCtoken39",
            "displayName": "Easy FB Tundra NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken40", <DisplayNameModel>{
            "key": "item:NPCtoken40",
            "namespace": "item",
            "internalName": "NPCtoken40",
            "displayName": "Med FB Tundra NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:NPCtoken41", <DisplayNameModel>{
            "key": "item:NPCtoken41",
            "namespace": "item",
            "internalName": "NPCtoken41",
            "displayName": "Hard FB Tundra NPC Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeI1", <DisplayNameModel>{
            "key": "item:BadgeI1",
            "namespace": "item",
            "internalName": "BadgeI1",
            "displayName": "Tundra NPC Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeI2", <DisplayNameModel>{
            "key": "item:BadgeI2",
            "namespace": "item",
            "internalName": "BadgeI2",
            "displayName": "Tundra Skills Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BadgeI3", <DisplayNameModel>{
            "key": "item:BadgeI3",
            "namespace": "item",
            "internalName": "BadgeI3",
            "displayName": "Tundra Misc Completion Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CardPack1", <DisplayNameModel>{
            "key": "item:CardPack1",
            "namespace": "item",
            "internalName": "CardPack1",
            "displayName": "Newbie Card Pack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CardPack2", <DisplayNameModel>{
            "key": "item:CardPack2",
            "namespace": "item",
            "internalName": "CardPack2",
            "displayName": "Ancient Card Pack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CardPack3", <DisplayNameModel>{
            "key": "item:CardPack3",
            "namespace": "item",
            "internalName": "CardPack3",
            "displayName": "Eternal Card Pack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CardPack4", <DisplayNameModel>{
            "key": "item:CardPack4",
            "namespace": "item",
            "internalName": "CardPack4",
            "displayName": "Dungeon Card Pack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CardPack5", <DisplayNameModel>{
            "key": "item:CardPack5",
            "namespace": "item",
            "internalName": "CardPack5",
            "displayName": "Galaxy Card Pack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CardPack6", <DisplayNameModel>{
            "key": "item:CardPack6",
            "namespace": "item",
            "internalName": "CardPack6",
            "displayName": "Smolderin Card Pack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CardPack7", <DisplayNameModel>{
            "key": "item:CardPack7",
            "namespace": "item",
            "internalName": "CardPack7",
            "displayName": "Spirit Card Pack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungCredits2", <DisplayNameModel>{
            "key": "item:DungCredits2",
            "namespace": "item",
            "internalName": "DungCredits2",
            "displayName": "Dungeon Credits Flurbo Edition",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Cash", <DisplayNameModel>{
            "key": "item:Cash",
            "namespace": "item",
            "internalName": "Cash",
            "displayName": "Cash",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:XP", <DisplayNameModel>{
            "key": "item:XP",
            "namespace": "item",
            "internalName": "XP",
            "displayName": "Experience",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:XPskill", <DisplayNameModel>{
            "key": "item:XPskill",
            "namespace": "item",
            "internalName": "XPskill",
            "displayName": "Skill Experience",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEnhancer0", <DisplayNameModel>{
            "key": "item:DungEnhancer0",
            "namespace": "item",
            "internalName": "DungEnhancer0",
            "displayName": "Weapon Enhancer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEnhancer1", <DisplayNameModel>{
            "key": "item:DungEnhancer1",
            "namespace": "item",
            "internalName": "DungEnhancer1",
            "displayName": "Armor Enhancer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEnhancer2", <DisplayNameModel>{
            "key": "item:DungEnhancer2",
            "namespace": "item",
            "internalName": "DungEnhancer2",
            "displayName": "Jewelry Enhancer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungRNG0", <DisplayNameModel>{
            "key": "item:DungRNG0",
            "namespace": "item",
            "internalName": "DungRNG0",
            "displayName": "Common RNG Item",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungRNG1", <DisplayNameModel>{
            "key": "item:DungRNG1",
            "namespace": "item",
            "internalName": "DungRNG1",
            "displayName": "Uncommon RNG Item",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungRNG2", <DisplayNameModel>{
            "key": "item:DungRNG2",
            "namespace": "item",
            "internalName": "DungRNG2",
            "displayName": "Rare RNG Item",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungRNG3", <DisplayNameModel>{
            "key": "item:DungRNG3",
            "namespace": "item",
            "internalName": "DungRNG3",
            "displayName": "Epic RNG Item",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungRNG4", <DisplayNameModel>{
            "key": "item:DungRNG4",
            "namespace": "item",
            "internalName": "DungRNG4",
            "displayName": "Legendary RNG Item",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungeonA1", <DisplayNameModel>{
            "key": "item:DungeonA1",
            "namespace": "item",
            "internalName": "DungeonA1",
            "displayName": "Poisoned Leg",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungeonA2", <DisplayNameModel>{
            "key": "item:DungeonA2",
            "namespace": "item",
            "internalName": "DungeonA2",
            "displayName": "Minced Bluebeef",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungeonA3", <DisplayNameModel>{
            "key": "item:DungeonA3",
            "namespace": "item",
            "internalName": "DungeonA3",
            "displayName": "Bloated Cyst",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungeonA4", <DisplayNameModel>{
            "key": "item:DungeonA4",
            "namespace": "item",
            "internalName": "DungeonA4",
            "displayName": "Floppy Gizard",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungeonA5", <DisplayNameModel>{
            "key": "item:DungeonA5",
            "namespace": "item",
            "internalName": "DungeonA5",
            "displayName": "Molted Tail",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungeonA6", <DisplayNameModel>{
            "key": "item:DungeonA6",
            "namespace": "item",
            "internalName": "DungeonA6",
            "displayName": "Decomposing Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungeonA7", <DisplayNameModel>{
            "key": "item:DungeonA7",
            "namespace": "item",
            "internalName": "DungeonA7",
            "displayName": "Giant Frog Eye",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungeonA8", <DisplayNameModel>{
            "key": "item:DungeonA8",
            "namespace": "item",
            "internalName": "DungeonA8",
            "displayName": "Eldritch Ripcage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Grasslands1", <DisplayNameModel>{
            "key": "item:Grasslands1",
            "namespace": "item",
            "internalName": "Grasslands1",
            "displayName": "Spore Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Grasslands2", <DisplayNameModel>{
            "key": "item:Grasslands2",
            "namespace": "item",
            "internalName": "Grasslands2",
            "displayName": "Frog Leg",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Grasslands3", <DisplayNameModel>{
            "key": "item:Grasslands3",
            "namespace": "item",
            "internalName": "Grasslands3",
            "displayName": "Bean Slices",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Grasslands4", <DisplayNameModel>{
            "key": "item:Grasslands4",
            "namespace": "item",
            "internalName": "Grasslands4",
            "displayName": "Red Spore Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Jungle1", <DisplayNameModel>{
            "key": "item:Jungle1",
            "namespace": "item",
            "internalName": "Jungle1",
            "displayName": "Slime Sludge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Jungle2", <DisplayNameModel>{
            "key": "item:Jungle2",
            "namespace": "item",
            "internalName": "Jungle2",
            "displayName": "Snake Skin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Jungle3", <DisplayNameModel>{
            "key": "item:Jungle3",
            "namespace": "item",
            "internalName": "Jungle3",
            "displayName": "Carrot Cube",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Forest1", <DisplayNameModel>{
            "key": "item:Forest1",
            "namespace": "item",
            "internalName": "Forest1",
            "displayName": "Glublin Ear",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Forest2", <DisplayNameModel>{
            "key": "item:Forest2",
            "namespace": "item",
            "internalName": "Forest2",
            "displayName": "Plank",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Forest3", <DisplayNameModel>{
            "key": "item:Forest3",
            "namespace": "item",
            "internalName": "Forest3",
            "displayName": "Bullfrog Horn",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Sewers1", <DisplayNameModel>{
            "key": "item:Sewers1",
            "namespace": "item",
            "internalName": "Sewers1",
            "displayName": "Corn Kernels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Sewers1b", <DisplayNameModel>{
            "key": "item:Sewers1b",
            "namespace": "item",
            "internalName": "Sewers1b",
            "displayName": "Golden Plop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Sewers2", <DisplayNameModel>{
            "key": "item:Sewers2",
            "namespace": "item",
            "internalName": "Sewers2",
            "displayName": "Rats Tail",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Sewers3", <DisplayNameModel>{
            "key": "item:Sewers3",
            "namespace": "item",
            "internalName": "Sewers3",
            "displayName": "Bonemeal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TreeInterior1", <DisplayNameModel>{
            "key": "item:TreeInterior1",
            "namespace": "item",
            "internalName": "TreeInterior1",
            "displayName": "Stick",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TreeInterior1b", <DisplayNameModel>{
            "key": "item:TreeInterior1b",
            "namespace": "item",
            "internalName": "TreeInterior1b",
            "displayName": "Woodular Circle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TreeInterior2", <DisplayNameModel>{
            "key": "item:TreeInterior2",
            "namespace": "item",
            "internalName": "TreeInterior2",
            "displayName": "Acorn",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BabaYagaETC", <DisplayNameModel>{
            "key": "item:BabaYagaETC",
            "namespace": "item",
            "internalName": "BabaYagaETC",
            "displayName": "Baba Yaga Baby Eggs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertA1", <DisplayNameModel>{
            "key": "item:DesertA1",
            "namespace": "item",
            "internalName": "DesertA1",
            "displayName": "Pocket Sand",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertA1b", <DisplayNameModel>{
            "key": "item:DesertA1b",
            "namespace": "item",
            "internalName": "DesertA1b",
            "displayName": "Glass Shard",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertA2", <DisplayNameModel>{
            "key": "item:DesertA2",
            "namespace": "item",
            "internalName": "DesertA2",
            "displayName": "Megalodon Tooth",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertA3", <DisplayNameModel>{
            "key": "item:DesertA3",
            "namespace": "item",
            "internalName": "DesertA3",
            "displayName": "Crabby Cakey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertA3b", <DisplayNameModel>{
            "key": "item:DesertA3b",
            "namespace": "item",
            "internalName": "DesertA3b",
            "displayName": "Nuget Cake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertB1", <DisplayNameModel>{
            "key": "item:DesertB1",
            "namespace": "item",
            "internalName": "DesertB1",
            "displayName": "Coconotnotto",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertB2", <DisplayNameModel>{
            "key": "item:DesertB2",
            "namespace": "item",
            "internalName": "DesertB2",
            "displayName": "Furled Flag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertB3", <DisplayNameModel>{
            "key": "item:DesertB3",
            "namespace": "item",
            "internalName": "DesertB3",
            "displayName": "Pincer Arm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertB4", <DisplayNameModel>{
            "key": "item:DesertB4",
            "namespace": "item",
            "internalName": "DesertB4",
            "displayName": "Potato Remains",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertC1", <DisplayNameModel>{
            "key": "item:DesertC1",
            "namespace": "item",
            "internalName": "DesertC1",
            "displayName": "High Steaks",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertC2", <DisplayNameModel>{
            "key": "item:DesertC2",
            "namespace": "item",
            "internalName": "DesertC2",
            "displayName": "Wakka Cherry",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertC2b", <DisplayNameModel>{
            "key": "item:DesertC2b",
            "namespace": "item",
            "internalName": "DesertC2b",
            "displayName": "Ghost",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertC3", <DisplayNameModel>{
            "key": "item:DesertC3",
            "namespace": "item",
            "internalName": "DesertC3",
            "displayName": "Singlecle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DesertC4", <DisplayNameModel>{
            "key": "item:DesertC4",
            "namespace": "item",
            "internalName": "DesertC4",
            "displayName": "Shrapshell",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowA1", <DisplayNameModel>{
            "key": "item:SnowA1",
            "namespace": "item",
            "internalName": "SnowA1",
            "displayName": "Floof Ploof",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowA2", <DisplayNameModel>{
            "key": "item:SnowA2",
            "namespace": "item",
            "internalName": "SnowA2",
            "displayName": "Melty Cube",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowA2a", <DisplayNameModel>{
            "key": "item:SnowA2a",
            "namespace": "item",
            "internalName": "SnowA2a",
            "displayName": "Yellow Snowflake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowA3", <DisplayNameModel>{
            "key": "item:SnowA3",
            "namespace": "item",
            "internalName": "SnowA3",
            "displayName": "Moustache Comb",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowA4", <DisplayNameModel>{
            "key": "item:SnowA4",
            "namespace": "item",
            "internalName": "SnowA4",
            "displayName": "Ram Wool",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowB1", <DisplayNameModel>{
            "key": "item:SnowB1",
            "namespace": "item",
            "internalName": "SnowB1",
            "displayName": "Sticky Stick",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowB2", <DisplayNameModel>{
            "key": "item:SnowB2",
            "namespace": "item",
            "internalName": "SnowB2",
            "displayName": "Mamooth Tusk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowB2a", <DisplayNameModel>{
            "key": "item:SnowB2a",
            "namespace": "item",
            "internalName": "SnowB2a",
            "displayName": "Ice Age 3",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowB5", <DisplayNameModel>{
            "key": "item:SnowB5",
            "namespace": "item",
            "internalName": "SnowB5",
            "displayName": "Snow Ball",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowB3", <DisplayNameModel>{
            "key": "item:SnowB3",
            "namespace": "item",
            "internalName": "SnowB3",
            "displayName": "Pen",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowB4", <DisplayNameModel>{
            "key": "item:SnowB4",
            "namespace": "item",
            "internalName": "SnowB4",
            "displayName": "Cracked Glass",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowC1", <DisplayNameModel>{
            "key": "item:SnowC1",
            "namespace": "item",
            "internalName": "SnowC1",
            "displayName": "Sippy Straw",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowC2", <DisplayNameModel>{
            "key": "item:SnowC2",
            "namespace": "item",
            "internalName": "SnowC2",
            "displayName": "Cryosnake Skin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowC3", <DisplayNameModel>{
            "key": "item:SnowC3",
            "namespace": "item",
            "internalName": "SnowC3",
            "displayName": "Audio Cord",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowC4", <DisplayNameModel>{
            "key": "item:SnowC4",
            "namespace": "item",
            "internalName": "SnowC4",
            "displayName": "Contact Lense",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowC4a", <DisplayNameModel>{
            "key": "item:SnowC4a",
            "namespace": "item",
            "internalName": "SnowC4a",
            "displayName": "Black Lense",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SnowC5", <DisplayNameModel>{
            "key": "item:SnowC5",
            "namespace": "item",
            "internalName": "SnowC5",
            "displayName": "Blood Bone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyA1", <DisplayNameModel>{
            "key": "item:GalaxyA1",
            "namespace": "item",
            "internalName": "GalaxyA1",
            "displayName": "Purple Mush Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyA2", <DisplayNameModel>{
            "key": "item:GalaxyA2",
            "namespace": "item",
            "internalName": "GalaxyA2",
            "displayName": "TV Remote",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyA2b", <DisplayNameModel>{
            "key": "item:GalaxyA2b",
            "namespace": "item",
            "internalName": "GalaxyA2b",
            "displayName": "Lost Batteries",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyA3", <DisplayNameModel>{
            "key": "item:GalaxyA3",
            "namespace": "item",
            "internalName": "GalaxyA3",
            "displayName": "Half Eaten Donut",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyA4", <DisplayNameModel>{
            "key": "item:GalaxyA4",
            "namespace": "item",
            "internalName": "GalaxyA4",
            "displayName": "Genie Lamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyB1", <DisplayNameModel>{
            "key": "item:GalaxyB1",
            "namespace": "item",
            "internalName": "GalaxyB1",
            "displayName": "Bottle Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyB2", <DisplayNameModel>{
            "key": "item:GalaxyB2",
            "namespace": "item",
            "internalName": "GalaxyB2",
            "displayName": "Wurm Tail",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyB3", <DisplayNameModel>{
            "key": "item:GalaxyB3",
            "namespace": "item",
            "internalName": "GalaxyB3",
            "displayName": "Tongue Bone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyB4", <DisplayNameModel>{
            "key": "item:GalaxyB4",
            "namespace": "item",
            "internalName": "GalaxyB4",
            "displayName": "Crumpled Wrapper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyB5", <DisplayNameModel>{
            "key": "item:GalaxyB5",
            "namespace": "item",
            "internalName": "GalaxyB5",
            "displayName": "Smol Worm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyC1", <DisplayNameModel>{
            "key": "item:GalaxyC1",
            "namespace": "item",
            "internalName": "GalaxyC1",
            "displayName": "Empty Oyster Shell",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyC1b", <DisplayNameModel>{
            "key": "item:GalaxyC1b",
            "namespace": "item",
            "internalName": "GalaxyC1b",
            "displayName": "Pearler Shell",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyC2", <DisplayNameModel>{
            "key": "item:GalaxyC2",
            "namespace": "item",
            "internalName": "GalaxyC2",
            "displayName": "Wriggly Ball",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyC3", <DisplayNameModel>{
            "key": "item:GalaxyC3",
            "namespace": "item",
            "internalName": "GalaxyC3",
            "displayName": "Gel Chunk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GalaxyC4", <DisplayNameModel>{
            "key": "item:GalaxyC4",
            "namespace": "item",
            "internalName": "GalaxyC4",
            "displayName": "Condensed Zap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest17", <DisplayNameModel>{
            "key": "item:Quest17",
            "namespace": "item",
            "internalName": "Quest17",
            "displayName": "Amarok Slab",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest29", <DisplayNameModel>{
            "key": "item:Quest29",
            "namespace": "item",
            "internalName": "Quest29",
            "displayName": "Chaotic Amarok Slab",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EfauntDrop1", <DisplayNameModel>{
            "key": "item:EfauntDrop1",
            "namespace": "item",
            "internalName": "EfauntDrop1",
            "displayName": "Ripped Tunic",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EfauntDrop2", <DisplayNameModel>{
            "key": "item:EfauntDrop2",
            "namespace": "item",
            "internalName": "EfauntDrop2",
            "displayName": "Ribbed Tunic",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Chiz0", <DisplayNameModel>{
            "key": "item:Chiz0",
            "namespace": "item",
            "internalName": "Chiz0",
            "displayName": "Chizoar Spike",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Chiz1", <DisplayNameModel>{
            "key": "item:Chiz1",
            "namespace": "item",
            "internalName": "Chiz1",
            "displayName": "Chizoar Stalagmite",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrollPart", <DisplayNameModel>{
            "key": "item:TrollPart",
            "namespace": "item",
            "internalName": "TrollPart",
            "displayName": "Troll Scales",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:KrukPart", <DisplayNameModel>{
            "key": "item:KrukPart",
            "namespace": "item",
            "internalName": "KrukPart",
            "displayName": "Kruk Tooth",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:KrukPart2", <DisplayNameModel>{
            "key": "item:KrukPart2",
            "namespace": "item",
            "internalName": "KrukPart2",
            "displayName": "Kruk Cavity Tooth",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EmpPart", <DisplayNameModel>{
            "key": "item:EmpPart",
            "namespace": "item",
            "internalName": "EmpPart",
            "displayName": "Emperor Ribbon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaA1", <DisplayNameModel>{
            "key": "item:LavaA1",
            "namespace": "item",
            "internalName": "LavaA1",
            "displayName": "Suggma Ashes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaA1b", <DisplayNameModel>{
            "key": "item:LavaA1b",
            "namespace": "item",
            "internalName": "LavaA1b",
            "displayName": "Royal Suggma Urn",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaA2", <DisplayNameModel>{
            "key": "item:LavaA2",
            "namespace": "item",
            "internalName": "LavaA2",
            "displayName": "Plated Crumbs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaA3", <DisplayNameModel>{
            "key": "item:LavaA3",
            "namespace": "item",
            "internalName": "LavaA3",
            "displayName": "Sundried Glass",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaA4", <DisplayNameModel>{
            "key": "item:LavaA4",
            "namespace": "item",
            "internalName": "LavaA4",
            "displayName": "Cheesy Crumbs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaA5", <DisplayNameModel>{
            "key": "item:LavaA5",
            "namespace": "item",
            "internalName": "LavaA5",
            "displayName": "Stilt Pole",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaA5b", <DisplayNameModel>{
            "key": "item:LavaA5b",
            "namespace": "item",
            "internalName": "LavaA5b",
            "displayName": "Hampter",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaB1", <DisplayNameModel>{
            "key": "item:LavaB1",
            "namespace": "item",
            "internalName": "LavaB1",
            "displayName": "Meteorite",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaB2", <DisplayNameModel>{
            "key": "item:LavaB2",
            "namespace": "item",
            "internalName": "LavaB2",
            "displayName": "Shattered Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaB3", <DisplayNameModel>{
            "key": "item:LavaB3",
            "namespace": "item",
            "internalName": "LavaB3",
            "displayName": "Orange Slice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaB3b", <DisplayNameModel>{
            "key": "item:LavaB3b",
            "namespace": "item",
            "internalName": "LavaB3b",
            "displayName": "OJ Juice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaB4", <DisplayNameModel>{
            "key": "item:LavaB4",
            "namespace": "item",
            "internalName": "LavaB4",
            "displayName": "Molten Lamp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaB5", <DisplayNameModel>{
            "key": "item:LavaB5",
            "namespace": "item",
            "internalName": "LavaB5",
            "displayName": "Spitfire",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaB6", <DisplayNameModel>{
            "key": "item:LavaB6",
            "namespace": "item",
            "internalName": "LavaB6",
            "displayName": "Hard Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaC1", <DisplayNameModel>{
            "key": "item:LavaC1",
            "namespace": "item",
            "internalName": "LavaC1",
            "displayName": "Wormie Slices",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LavaC2", <DisplayNameModel>{
            "key": "item:LavaC2",
            "namespace": "item",
            "internalName": "LavaC2",
            "displayName": "Mongo Worm Slices",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiA1", <DisplayNameModel>{
            "key": "item:SpiA1",
            "namespace": "item",
            "internalName": "SpiA1",
            "displayName": "Leafy Droplet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiA2", <DisplayNameModel>{
            "key": "item:SpiA2",
            "namespace": "item",
            "internalName": "SpiA2",
            "displayName": "Rice Cake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiA2b", <DisplayNameModel>{
            "key": "item:SpiA2b",
            "namespace": "item",
            "internalName": "SpiA2b",
            "displayName": "Stacked Rice Cake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiA3", <DisplayNameModel>{
            "key": "item:SpiA3",
            "namespace": "item",
            "internalName": "SpiA3",
            "displayName": "Bamboo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiA4", <DisplayNameModel>{
            "key": "item:SpiA4",
            "namespace": "item",
            "internalName": "SpiA4",
            "displayName": "Leafy Horn",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiA5", <DisplayNameModel>{
            "key": "item:SpiA5",
            "namespace": "item",
            "internalName": "SpiA5",
            "displayName": "Wooden Aortic Mass",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiB1", <DisplayNameModel>{
            "key": "item:SpiB1",
            "namespace": "item",
            "internalName": "SpiB1",
            "displayName": "Leafy Branch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiB2", <DisplayNameModel>{
            "key": "item:SpiB2",
            "namespace": "item",
            "internalName": "SpiB2",
            "displayName": "Light Lantern",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiB2b", <DisplayNameModel>{
            "key": "item:SpiB2b",
            "namespace": "item",
            "internalName": "SpiB2b",
            "displayName": "Dark Lantern",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiB3", <DisplayNameModel>{
            "key": "item:SpiB3",
            "namespace": "item",
            "internalName": "SpiB3",
            "displayName": "Troll Flower",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiB4", <DisplayNameModel>{
            "key": "item:SpiB4",
            "namespace": "item",
            "internalName": "SpiB4",
            "displayName": "Chopped Leek",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiC1", <DisplayNameModel>{
            "key": "item:SpiC1",
            "namespace": "item",
            "internalName": "SpiC1",
            "displayName": "Shattered Ceramic",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiC2", <DisplayNameModel>{
            "key": "item:SpiC2",
            "namespace": "item",
            "internalName": "SpiC2",
            "displayName": "Eviscerated Chunk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiD1", <DisplayNameModel>{
            "key": "item:SpiD1",
            "namespace": "item",
            "internalName": "SpiD1",
            "displayName": "Royal Yolk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiD2", <DisplayNameModel>{
            "key": "item:SpiD2",
            "namespace": "item",
            "internalName": "SpiD2",
            "displayName": "Royal Fabric",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SpiD3", <DisplayNameModel>{
            "key": "item:SpiD3",
            "namespace": "item",
            "internalName": "SpiD3",
            "displayName": "Royal Headpiece",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A1", <DisplayNameModel>{
            "key": "item:w7A1",
            "namespace": "item",
            "internalName": "w7A1",
            "displayName": "Equinox Flesh",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A2", <DisplayNameModel>{
            "key": "item:w7A2",
            "namespace": "item",
            "internalName": "w7A2",
            "displayName": "Doodlefins",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A3", <DisplayNameModel>{
            "key": "item:w7A3",
            "namespace": "item",
            "internalName": "w7A3",
            "displayName": "Earl Tail",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A4", <DisplayNameModel>{
            "key": "item:w7A4",
            "namespace": "item",
            "internalName": "w7A4",
            "displayName": "Cracked Shell",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A5", <DisplayNameModel>{
            "key": "item:w7A5",
            "namespace": "item",
            "internalName": "w7A5",
            "displayName": "Scaled Fragment",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A6", <DisplayNameModel>{
            "key": "item:w7A6",
            "namespace": "item",
            "internalName": "w7A6",
            "displayName": "Clammy Chunk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A7", <DisplayNameModel>{
            "key": "item:w7A7",
            "namespace": "item",
            "internalName": "w7A7",
            "displayName": "Plastic Litter",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A8", <DisplayNameModel>{
            "key": "item:w7A8",
            "namespace": "item",
            "internalName": "w7A8",
            "displayName": "Pufferflesh",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A9", <DisplayNameModel>{
            "key": "item:w7A9",
            "namespace": "item",
            "internalName": "w7A9",
            "displayName": "Demonflesh",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A10", <DisplayNameModel>{
            "key": "item:w7A10",
            "namespace": "item",
            "internalName": "w7A10",
            "displayName": "Fishfork",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A11", <DisplayNameModel>{
            "key": "item:w7A11",
            "namespace": "item",
            "internalName": "w7A11",
            "displayName": "Crabclaw",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7A12", <DisplayNameModel>{
            "key": "item:w7A12",
            "namespace": "item",
            "internalName": "w7A12",
            "displayName": "Guardian Mace",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B1", <DisplayNameModel>{
            "key": "item:w7B1",
            "namespace": "item",
            "internalName": "w7B1",
            "displayName": "Eye of Koi",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B1b", <DisplayNameModel>{
            "key": "item:w7B1b",
            "namespace": "item",
            "internalName": "w7B1b",
            "displayName": "Immaculate Eye",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B2", <DisplayNameModel>{
            "key": "item:w7B2",
            "namespace": "item",
            "internalName": "w7B2",
            "displayName": "Bubble N Chains",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B3", <DisplayNameModel>{
            "key": "item:w7B3",
            "namespace": "item",
            "internalName": "w7B3",
            "displayName": "Pirate Emblem I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B4", <DisplayNameModel>{
            "key": "item:w7B4",
            "namespace": "item",
            "internalName": "w7B4",
            "displayName": "Caviar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B5", <DisplayNameModel>{
            "key": "item:w7B5",
            "namespace": "item",
            "internalName": "w7B5",
            "displayName": "Jelly Cube",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B6", <DisplayNameModel>{
            "key": "item:w7B6",
            "namespace": "item",
            "internalName": "w7B6",
            "displayName": "Tuft of Kelp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B7", <DisplayNameModel>{
            "key": "item:w7B7",
            "namespace": "item",
            "internalName": "w7B7",
            "displayName": "Mantacakes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B8", <DisplayNameModel>{
            "key": "item:w7B8",
            "namespace": "item",
            "internalName": "w7B8",
            "displayName": "Glowfish Tail",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B9", <DisplayNameModel>{
            "key": "item:w7B9",
            "namespace": "item",
            "internalName": "w7B9",
            "displayName": "Ancient Scales",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B10", <DisplayNameModel>{
            "key": "item:w7B10",
            "namespace": "item",
            "internalName": "w7B10",
            "displayName": "Magmaspike",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B11", <DisplayNameModel>{
            "key": "item:w7B11",
            "namespace": "item",
            "internalName": "w7B11",
            "displayName": "Pirate Mark II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B11b", <DisplayNameModel>{
            "key": "item:w7B11b",
            "namespace": "item",
            "internalName": "w7B11b",
            "displayName": "Pirate Anchor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B12", <DisplayNameModel>{
            "key": "item:w7B12",
            "namespace": "item",
            "internalName": "w7B12",
            "displayName": "Pirate Mark III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:w7B12b", <DisplayNameModel>{
            "key": "item:w7B12b",
            "namespace": "item",
            "internalName": "w7B12b",
            "displayName": "Pirate Ship Figurine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP35", <DisplayNameModel>{
            "key": "item:GemP35",
            "namespace": "item",
            "internalName": "GemP35",
            "displayName": "Hyper Obol Stack Square Edition",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolHyper0", <DisplayNameModel>{
            "key": "item:ObolHyper0",
            "namespace": "item",
            "internalName": "ObolHyper0",
            "displayName": "Hyper Obol of Lucky Rolls",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolHyper1", <DisplayNameModel>{
            "key": "item:ObolHyper1",
            "namespace": "item",
            "internalName": "ObolHyper1",
            "displayName": "Hyper Obol of Stragiwisluk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolHyper2", <DisplayNameModel>{
            "key": "item:ObolHyper2",
            "namespace": "item",
            "internalName": "ObolHyper2",
            "displayName": "Hyper Obol of Supa Damagio",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolHyper3", <DisplayNameModel>{
            "key": "item:ObolHyper3",
            "namespace": "item",
            "internalName": "ObolHyper3",
            "displayName": "Hyper Obol of Destruction",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolHyperB0", <DisplayNameModel>{
            "key": "item:ObolHyperB0",
            "namespace": "item",
            "internalName": "ObolHyperB0",
            "displayName": "Hyper Obol of Rare Drops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolHyperB1", <DisplayNameModel>{
            "key": "item:ObolHyperB1",
            "namespace": "item",
            "internalName": "ObolHyperB1",
            "displayName": "Hyper Obol of All Statisticals",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolHyperB2", <DisplayNameModel>{
            "key": "item:ObolHyperB2",
            "namespace": "item",
            "internalName": "ObolHyperB2",
            "displayName": "Hyper Obol of Mega Damagio",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolHyperB3", <DisplayNameModel>{
            "key": "item:ObolHyperB3",
            "namespace": "item",
            "internalName": "ObolHyperB3",
            "displayName": "Hyper Obol of Decimation",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronze0", <DisplayNameModel>{
            "key": "item:ObolBronze0",
            "namespace": "item",
            "internalName": "ObolBronze0",
            "displayName": "Bronze STR Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilver0", <DisplayNameModel>{
            "key": "item:ObolSilver0",
            "namespace": "item",
            "internalName": "ObolSilver0",
            "displayName": "Silver STR Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGold0", <DisplayNameModel>{
            "key": "item:ObolGold0",
            "namespace": "item",
            "internalName": "ObolGold0",
            "displayName": "Gold STR Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinum0", <DisplayNameModel>{
            "key": "item:ObolPlatinum0",
            "namespace": "item",
            "internalName": "ObolPlatinum0",
            "displayName": "Platinum STR Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPink0", <DisplayNameModel>{
            "key": "item:ObolPink0",
            "namespace": "item",
            "internalName": "ObolPink0",
            "displayName": "Dementia STR Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronze1", <DisplayNameModel>{
            "key": "item:ObolBronze1",
            "namespace": "item",
            "internalName": "ObolBronze1",
            "displayName": "Bronze AGI Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilver1", <DisplayNameModel>{
            "key": "item:ObolSilver1",
            "namespace": "item",
            "internalName": "ObolSilver1",
            "displayName": "Silver AGI Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGold1", <DisplayNameModel>{
            "key": "item:ObolGold1",
            "namespace": "item",
            "internalName": "ObolGold1",
            "displayName": "Gold AGI Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinum1", <DisplayNameModel>{
            "key": "item:ObolPlatinum1",
            "namespace": "item",
            "internalName": "ObolPlatinum1",
            "displayName": "Platinum AGI Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPink1", <DisplayNameModel>{
            "key": "item:ObolPink1",
            "namespace": "item",
            "internalName": "ObolPink1",
            "displayName": "Dementia AGI Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronze2", <DisplayNameModel>{
            "key": "item:ObolBronze2",
            "namespace": "item",
            "internalName": "ObolBronze2",
            "displayName": "Bronze WIS Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilver2", <DisplayNameModel>{
            "key": "item:ObolSilver2",
            "namespace": "item",
            "internalName": "ObolSilver2",
            "displayName": "Silver WIS Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGold2", <DisplayNameModel>{
            "key": "item:ObolGold2",
            "namespace": "item",
            "internalName": "ObolGold2",
            "displayName": "Gold WIS Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinum2", <DisplayNameModel>{
            "key": "item:ObolPlatinum2",
            "namespace": "item",
            "internalName": "ObolPlatinum2",
            "displayName": "Platinum WIS Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPink2", <DisplayNameModel>{
            "key": "item:ObolPink2",
            "namespace": "item",
            "internalName": "ObolPink2",
            "displayName": "Dementia WIS Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronze3", <DisplayNameModel>{
            "key": "item:ObolBronze3",
            "namespace": "item",
            "internalName": "ObolBronze3",
            "displayName": "Bronze LUK Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilver3", <DisplayNameModel>{
            "key": "item:ObolSilver3",
            "namespace": "item",
            "internalName": "ObolSilver3",
            "displayName": "Silver LUK Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGold3", <DisplayNameModel>{
            "key": "item:ObolGold3",
            "namespace": "item",
            "internalName": "ObolGold3",
            "displayName": "Gold LUK Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinum3", <DisplayNameModel>{
            "key": "item:ObolPlatinum3",
            "namespace": "item",
            "internalName": "ObolPlatinum3",
            "displayName": "Platinum LUK Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPink3", <DisplayNameModel>{
            "key": "item:ObolPink3",
            "namespace": "item",
            "internalName": "ObolPink3",
            "displayName": "Dementia LUK Obol",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeDamage", <DisplayNameModel>{
            "key": "item:ObolBronzeDamage",
            "namespace": "item",
            "internalName": "ObolBronzeDamage",
            "displayName": "Bronze Obol of Puny Damage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverDamage", <DisplayNameModel>{
            "key": "item:ObolSilverDamage",
            "namespace": "item",
            "internalName": "ObolSilverDamage",
            "displayName": "Silver Obol of Little Damage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldDamage", <DisplayNameModel>{
            "key": "item:ObolGoldDamage",
            "namespace": "item",
            "internalName": "ObolGoldDamage",
            "displayName": "Golden Obol of Big Boy Damage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumDamage", <DisplayNameModel>{
            "key": "item:ObolPlatinumDamage",
            "namespace": "item",
            "internalName": "ObolPlatinumDamage",
            "displayName": "Platinum Obol of Lethal Damage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkDamage", <DisplayNameModel>{
            "key": "item:ObolPinkDamage",
            "namespace": "item",
            "internalName": "ObolPinkDamage",
            "displayName": "Dementia Obol of Infinite Damage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumSpeed", <DisplayNameModel>{
            "key": "item:ObolPlatinumSpeed",
            "namespace": "item",
            "internalName": "ObolPlatinumSpeed",
            "displayName": "Platinum Obol of Blinding Speed",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverMoney", <DisplayNameModel>{
            "key": "item:ObolSilverMoney",
            "namespace": "item",
            "internalName": "ObolSilverMoney",
            "displayName": "Silver Obol of Pocket Change",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldMoney", <DisplayNameModel>{
            "key": "item:ObolGoldMoney",
            "namespace": "item",
            "internalName": "ObolGoldMoney",
            "displayName": "Golden Obol of Plentiful Riches",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeMining", <DisplayNameModel>{
            "key": "item:ObolBronzeMining",
            "namespace": "item",
            "internalName": "ObolBronzeMining",
            "displayName": "Bronze Obol of Small Swings",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverMining", <DisplayNameModel>{
            "key": "item:ObolSilverMining",
            "namespace": "item",
            "internalName": "ObolSilverMining",
            "displayName": "Silver Obol of Moderate Mining",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldMining", <DisplayNameModel>{
            "key": "item:ObolGoldMining",
            "namespace": "item",
            "internalName": "ObolGoldMining",
            "displayName": "Golden Obol of Diligent Digging",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumMining", <DisplayNameModel>{
            "key": "item:ObolPlatinumMining",
            "namespace": "item",
            "internalName": "ObolPlatinumMining",
            "displayName": "Platinum Obol of Dwarven Delving",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkMining", <DisplayNameModel>{
            "key": "item:ObolPinkMining",
            "namespace": "item",
            "internalName": "ObolPinkMining",
            "displayName": "Dementia Obol of Magisterial Metals",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeChoppin", <DisplayNameModel>{
            "key": "item:ObolBronzeChoppin",
            "namespace": "item",
            "internalName": "ObolBronzeChoppin",
            "displayName": "Bronze Obol of Chippin Chops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverChoppin", <DisplayNameModel>{
            "key": "item:ObolSilverChoppin",
            "namespace": "item",
            "internalName": "ObolSilverChoppin",
            "displayName": "Silver Obol of Big Bark",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldChoppin", <DisplayNameModel>{
            "key": "item:ObolGoldChoppin",
            "namespace": "item",
            "internalName": "ObolGoldChoppin",
            "displayName": "Golden Obol of Huge Hackin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumChoppin", <DisplayNameModel>{
            "key": "item:ObolPlatinumChoppin",
            "namespace": "item",
            "internalName": "ObolPlatinumChoppin",
            "displayName": "Platinum Obol of Lumby Loggo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkChoppin", <DisplayNameModel>{
            "key": "item:ObolPinkChoppin",
            "namespace": "item",
            "internalName": "ObolPinkChoppin",
            "displayName": "Dementia Obol of WOWOWOWWO",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeFishing", <DisplayNameModel>{
            "key": "item:ObolBronzeFishing",
            "namespace": "item",
            "internalName": "ObolBronzeFishing",
            "displayName": "Bronze Obol of Finite Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverFishing", <DisplayNameModel>{
            "key": "item:ObolSilverFishing",
            "namespace": "item",
            "internalName": "ObolSilverFishing",
            "displayName": "Silver Obol of Puny Pikes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldFishing", <DisplayNameModel>{
            "key": "item:ObolGoldFishing",
            "namespace": "item",
            "internalName": "ObolGoldFishing",
            "displayName": "Golden Obol of Crazy Carp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumFishing", <DisplayNameModel>{
            "key": "item:ObolPlatinumFishing",
            "namespace": "item",
            "internalName": "ObolPlatinumFishing",
            "displayName": "Platinum Obol of Tremendous Trout",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkFishing", <DisplayNameModel>{
            "key": "item:ObolPinkFishing",
            "namespace": "item",
            "internalName": "ObolPinkFishing",
            "displayName": "Dementia Obol of Monument Marlins",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeCatching", <DisplayNameModel>{
            "key": "item:ObolBronzeCatching",
            "namespace": "item",
            "internalName": "ObolBronzeCatching",
            "displayName": "Bronze Obol of Few Flies",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverCatching", <DisplayNameModel>{
            "key": "item:ObolSilverCatching",
            "namespace": "item",
            "internalName": "ObolSilverCatching",
            "displayName": "Silver Obol of Big Bugs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldCatching", <DisplayNameModel>{
            "key": "item:ObolGoldCatching",
            "namespace": "item",
            "internalName": "ObolGoldCatching",
            "displayName": "Golden Obol of Insane Insects",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumCatching", <DisplayNameModel>{
            "key": "item:ObolPlatinumCatching",
            "namespace": "item",
            "internalName": "ObolPlatinumCatching",
            "displayName": "Platinum Obol of Ample Anthropods",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkCatching", <DisplayNameModel>{
            "key": "item:ObolPinkCatching",
            "namespace": "item",
            "internalName": "ObolPinkCatching",
            "displayName": "Dementia Obol of Colossal Crawlies",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverLuck", <DisplayNameModel>{
            "key": "item:ObolSilverLuck",
            "namespace": "item",
            "internalName": "ObolSilverLuck",
            "displayName": "Silver Obol of Double Sixes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldLuck", <DisplayNameModel>{
            "key": "item:ObolGoldLuck",
            "namespace": "item",
            "internalName": "ObolGoldLuck",
            "displayName": "Golden Obol of Triple Sixes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumLuck", <DisplayNameModel>{
            "key": "item:ObolPlatinumLuck",
            "namespace": "item",
            "internalName": "ObolPlatinumLuck",
            "displayName": "Platinum Obol of Yahtzee Sixes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkLuck", <DisplayNameModel>{
            "key": "item:ObolPinkLuck",
            "namespace": "item",
            "internalName": "ObolPinkLuck",
            "displayName": "Dementia Obol of Infinisixes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzePop", <DisplayNameModel>{
            "key": "item:ObolBronzePop",
            "namespace": "item",
            "internalName": "ObolBronzePop",
            "displayName": "Bronze Obol of Pop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverPop", <DisplayNameModel>{
            "key": "item:ObolSilverPop",
            "namespace": "item",
            "internalName": "ObolSilverPop",
            "displayName": "Silver Obol of Pop Pop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldPop", <DisplayNameModel>{
            "key": "item:ObolGoldPop",
            "namespace": "item",
            "internalName": "ObolGoldPop",
            "displayName": "Golden Obol of Poppity Pop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumPop", <DisplayNameModel>{
            "key": "item:ObolPlatinumPop",
            "namespace": "item",
            "internalName": "ObolPlatinumPop",
            "displayName": "Platinum Obol of Poppity Poppy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkPop", <DisplayNameModel>{
            "key": "item:ObolPinkPop",
            "namespace": "item",
            "internalName": "ObolPinkPop",
            "displayName": "Dementia Obol of Pop Pop Pop Pop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeKill", <DisplayNameModel>{
            "key": "item:ObolBronzeKill",
            "namespace": "item",
            "internalName": "ObolBronzeKill",
            "displayName": "Bronze Obol of Multikill",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverKill", <DisplayNameModel>{
            "key": "item:ObolSilverKill",
            "namespace": "item",
            "internalName": "ObolSilverKill",
            "displayName": "Silver Obol of Megakill",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldKill", <DisplayNameModel>{
            "key": "item:ObolGoldKill",
            "namespace": "item",
            "internalName": "ObolGoldKill",
            "displayName": "Golden Obol of Ultrakill",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumKill", <DisplayNameModel>{
            "key": "item:ObolPlatinumKill",
            "namespace": "item",
            "internalName": "ObolPlatinumKill",
            "displayName": "Platinum Obol of Killimanjaro",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkKill", <DisplayNameModel>{
            "key": "item:ObolPinkKill",
            "namespace": "item",
            "internalName": "ObolPinkKill",
            "displayName": "Dementia Obol of Killionaire",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeEXP", <DisplayNameModel>{
            "key": "item:ObolBronzeEXP",
            "namespace": "item",
            "internalName": "ObolBronzeEXP",
            "displayName": "Bronze Obol of Experience",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverEXP", <DisplayNameModel>{
            "key": "item:ObolSilverEXP",
            "namespace": "item",
            "internalName": "ObolSilverEXP",
            "displayName": "Silver Obol of Experience",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldEXP", <DisplayNameModel>{
            "key": "item:ObolGoldEXP",
            "namespace": "item",
            "internalName": "ObolGoldEXP",
            "displayName": "Golden Obol of Experience",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumEXP", <DisplayNameModel>{
            "key": "item:ObolPlatinumEXP",
            "namespace": "item",
            "internalName": "ObolPlatinumEXP",
            "displayName": "Platinum Obol of Experience",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkEXP", <DisplayNameModel>{
            "key": "item:ObolPinkEXP",
            "namespace": "item",
            "internalName": "ObolPinkEXP",
            "displayName": "Dementia Obol of Experience",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeCard", <DisplayNameModel>{
            "key": "item:ObolBronzeCard",
            "namespace": "item",
            "internalName": "ObolBronzeCard",
            "displayName": "Bronze Obol of Cards",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverCard", <DisplayNameModel>{
            "key": "item:ObolSilverCard",
            "namespace": "item",
            "internalName": "ObolSilverCard",
            "displayName": "Silver Obol of Cards",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldCard", <DisplayNameModel>{
            "key": "item:ObolGoldCard",
            "namespace": "item",
            "internalName": "ObolGoldCard",
            "displayName": "Golden Obol of Cards",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumCard", <DisplayNameModel>{
            "key": "item:ObolPlatinumCard",
            "namespace": "item",
            "internalName": "ObolPlatinumCard",
            "displayName": "Platinum Obol of Cards",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkCard", <DisplayNameModel>{
            "key": "item:ObolPinkCard",
            "namespace": "item",
            "internalName": "ObolPinkCard",
            "displayName": "Dementia Obol of Cards",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeDef", <DisplayNameModel>{
            "key": "item:ObolBronzeDef",
            "namespace": "item",
            "internalName": "ObolBronzeDef",
            "displayName": "Bronze Obol of Defence",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverDef", <DisplayNameModel>{
            "key": "item:ObolSilverDef",
            "namespace": "item",
            "internalName": "ObolSilverDef",
            "displayName": "Silver Obol of Defence",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldDef", <DisplayNameModel>{
            "key": "item:ObolGoldDef",
            "namespace": "item",
            "internalName": "ObolGoldDef",
            "displayName": "Golden Obol of Defence",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumDef", <DisplayNameModel>{
            "key": "item:ObolPlatinumDef",
            "namespace": "item",
            "internalName": "ObolPlatinumDef",
            "displayName": "Platinum Obol of Defense with an S",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkDef", <DisplayNameModel>{
            "key": "item:ObolPinkDef",
            "namespace": "item",
            "internalName": "ObolPinkDef",
            "displayName": "Dementia Obol of Defence",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeTrapping", <DisplayNameModel>{
            "key": "item:ObolBronzeTrapping",
            "namespace": "item",
            "internalName": "ObolBronzeTrapping",
            "displayName": "Bronze Obol of Trapping",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverTrapping", <DisplayNameModel>{
            "key": "item:ObolSilverTrapping",
            "namespace": "item",
            "internalName": "ObolSilverTrapping",
            "displayName": "Silver Obol of Trapping",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldTrapping", <DisplayNameModel>{
            "key": "item:ObolGoldTrapping",
            "namespace": "item",
            "internalName": "ObolGoldTrapping",
            "displayName": "Golden Obol of Trapping",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumTrapping", <DisplayNameModel>{
            "key": "item:ObolPlatinumTrapping",
            "namespace": "item",
            "internalName": "ObolPlatinumTrapping",
            "displayName": "Platinum Obol of Trapping",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkTrapping", <DisplayNameModel>{
            "key": "item:ObolPinkTrapping",
            "namespace": "item",
            "internalName": "ObolPinkTrapping",
            "displayName": "Dementia Obol of Trapping",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeCons", <DisplayNameModel>{
            "key": "item:ObolBronzeCons",
            "namespace": "item",
            "internalName": "ObolBronzeCons",
            "displayName": "Bronze Obol of Construction",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverCons", <DisplayNameModel>{
            "key": "item:ObolSilverCons",
            "namespace": "item",
            "internalName": "ObolSilverCons",
            "displayName": "Silver Obol of Construction",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldCons", <DisplayNameModel>{
            "key": "item:ObolGoldCons",
            "namespace": "item",
            "internalName": "ObolGoldCons",
            "displayName": "Golden Obol of Construction",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumCons", <DisplayNameModel>{
            "key": "item:ObolPlatinumCons",
            "namespace": "item",
            "internalName": "ObolPlatinumCons",
            "displayName": "Platinum Obol of Construction",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkCons", <DisplayNameModel>{
            "key": "item:ObolPinkCons",
            "namespace": "item",
            "internalName": "ObolPinkCons",
            "displayName": "Dementia Obol of Construction",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolBronzeWorship", <DisplayNameModel>{
            "key": "item:ObolBronzeWorship",
            "namespace": "item",
            "internalName": "ObolBronzeWorship",
            "displayName": "Bronze Obol of Worship",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSilverWorship", <DisplayNameModel>{
            "key": "item:ObolSilverWorship",
            "namespace": "item",
            "internalName": "ObolSilverWorship",
            "displayName": "Silver Obol of Worship",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolGoldWorship", <DisplayNameModel>{
            "key": "item:ObolGoldWorship",
            "namespace": "item",
            "internalName": "ObolGoldWorship",
            "displayName": "Golden Obol of Worship",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPlatinumWorship", <DisplayNameModel>{
            "key": "item:ObolPlatinumWorship",
            "namespace": "item",
            "internalName": "ObolPlatinumWorship",
            "displayName": "Platinum Obol of Worship",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolPinkWorship", <DisplayNameModel>{
            "key": "item:ObolPinkWorship",
            "namespace": "item",
            "internalName": "ObolPinkWorship",
            "displayName": "Dementia Obol of Worship",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolAmarokA", <DisplayNameModel>{
            "key": "item:ObolAmarokA",
            "namespace": "item",
            "internalName": "ObolAmarokA",
            "displayName": "Granite Obol of Amarok's Stare",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolEfauntA", <DisplayNameModel>{
            "key": "item:ObolEfauntA",
            "namespace": "item",
            "internalName": "ObolEfauntA",
            "displayName": "Skeletal Obol of Efaunt's Gaze",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolChizoarA", <DisplayNameModel>{
            "key": "item:ObolChizoarA",
            "namespace": "item",
            "internalName": "ObolChizoarA",
            "displayName": "Frozen Obol of Chizoar's Rage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolSlush", <DisplayNameModel>{
            "key": "item:ObolSlush",
            "namespace": "item",
            "internalName": "ObolSlush",
            "displayName": "Slushy Obol of Much Dilapidation",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolLava", <DisplayNameModel>{
            "key": "item:ObolLava",
            "namespace": "item",
            "internalName": "ObolLava",
            "displayName": "Magma Obol of Big Time Domeo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolTroll", <DisplayNameModel>{
            "key": "item:ObolTroll",
            "namespace": "item",
            "internalName": "ObolTroll",
            "displayName": "Jagged Obol of Massive Trolling",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolFrog", <DisplayNameModel>{
            "key": "item:ObolFrog",
            "namespace": "item",
            "internalName": "ObolFrog",
            "displayName": "Grumpy Obol of the Grandfrogger",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolKnight", <DisplayNameModel>{
            "key": "item:ObolKnight",
            "namespace": "item",
            "internalName": "ObolKnight",
            "displayName": "Vigilant Obol of Ice Guard",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolKruk", <DisplayNameModel>{
            "key": "item:ObolKruk",
            "namespace": "item",
            "internalName": "ObolKruk",
            "displayName": "Molten Obol of Dead Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolEmp", <DisplayNameModel>{
            "key": "item:ObolEmp",
            "namespace": "item",
            "internalName": "ObolEmp",
            "displayName": "Gilded Obol of the Emperor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT2", <DisplayNameModel>{
            "key": "item:MaxCapBagT2",
            "namespace": "item",
            "internalName": "MaxCapBagT2",
            "displayName": "Miniature Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag1", <DisplayNameModel>{
            "key": "item:MaxCapBag1",
            "namespace": "item",
            "internalName": "MaxCapBag1",
            "displayName": "Cramped Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag2", <DisplayNameModel>{
            "key": "item:MaxCapBag2",
            "namespace": "item",
            "internalName": "MaxCapBag2",
            "displayName": "Small Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag3", <DisplayNameModel>{
            "key": "item:MaxCapBag3",
            "namespace": "item",
            "internalName": "MaxCapBag3",
            "displayName": "Average Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag4", <DisplayNameModel>{
            "key": "item:MaxCapBag4",
            "namespace": "item",
            "internalName": "MaxCapBag4",
            "displayName": "Sizable Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag5", <DisplayNameModel>{
            "key": "item:MaxCapBag5",
            "namespace": "item",
            "internalName": "MaxCapBag5",
            "displayName": "Big Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagMi6", <DisplayNameModel>{
            "key": "item:MaxCapBagMi6",
            "namespace": "item",
            "internalName": "MaxCapBagMi6",
            "displayName": "Large Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagMi7", <DisplayNameModel>{
            "key": "item:MaxCapBagMi7",
            "namespace": "item",
            "internalName": "MaxCapBagMi7",
            "displayName": "Massive Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagMi8", <DisplayNameModel>{
            "key": "item:MaxCapBagMi8",
            "namespace": "item",
            "internalName": "MaxCapBagMi8",
            "displayName": "Volumetric Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagMi9", <DisplayNameModel>{
            "key": "item:MaxCapBagMi9",
            "namespace": "item",
            "internalName": "MaxCapBagMi9",
            "displayName": "Colossal Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagMi10", <DisplayNameModel>{
            "key": "item:MaxCapBagMi10",
            "namespace": "item",
            "internalName": "MaxCapBagMi10",
            "displayName": "Gargantuan Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagMi11", <DisplayNameModel>{
            "key": "item:MaxCapBagMi11",
            "namespace": "item",
            "internalName": "MaxCapBagMi11",
            "displayName": "Herculean Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagMi12", <DisplayNameModel>{
            "key": "item:MaxCapBagMi12",
            "namespace": "item",
            "internalName": "MaxCapBagMi12",
            "displayName": "Enormous Mining Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT1", <DisplayNameModel>{
            "key": "item:MaxCapBagT1",
            "namespace": "item",
            "internalName": "MaxCapBagT1",
            "displayName": "Miniature Choppin Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag7", <DisplayNameModel>{
            "key": "item:MaxCapBag7",
            "namespace": "item",
            "internalName": "MaxCapBag7",
            "displayName": "Cramped Choppin Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag9", <DisplayNameModel>{
            "key": "item:MaxCapBag9",
            "namespace": "item",
            "internalName": "MaxCapBag9",
            "displayName": "Small Choppin Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT3", <DisplayNameModel>{
            "key": "item:MaxCapBagT3",
            "namespace": "item",
            "internalName": "MaxCapBagT3",
            "displayName": "Average Choppin Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT4", <DisplayNameModel>{
            "key": "item:MaxCapBagT4",
            "namespace": "item",
            "internalName": "MaxCapBagT4",
            "displayName": "Sizable Choppin Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT5", <DisplayNameModel>{
            "key": "item:MaxCapBagT5",
            "namespace": "item",
            "internalName": "MaxCapBagT5",
            "displayName": "Big Choppin Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT6", <DisplayNameModel>{
            "key": "item:MaxCapBagT6",
            "namespace": "item",
            "internalName": "MaxCapBagT6",
            "displayName": "Large Choppin Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT7", <DisplayNameModel>{
            "key": "item:MaxCapBagT7",
            "namespace": "item",
            "internalName": "MaxCapBagT7",
            "displayName": "Massive Choppin Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT8", <DisplayNameModel>{
            "key": "item:MaxCapBagT8",
            "namespace": "item",
            "internalName": "MaxCapBagT8",
            "displayName": "Volumetric Chopping Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT9", <DisplayNameModel>{
            "key": "item:MaxCapBagT9",
            "namespace": "item",
            "internalName": "MaxCapBagT9",
            "displayName": "Colossal Chopping Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT10", <DisplayNameModel>{
            "key": "item:MaxCapBagT10",
            "namespace": "item",
            "internalName": "MaxCapBagT10",
            "displayName": "Gargantuan Chopping Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT11", <DisplayNameModel>{
            "key": "item:MaxCapBagT11",
            "namespace": "item",
            "internalName": "MaxCapBagT11",
            "displayName": "Herculean Chopping Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagT12", <DisplayNameModel>{
            "key": "item:MaxCapBagT12",
            "namespace": "item",
            "internalName": "MaxCapBagT12",
            "displayName": "Enormous Chopping Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag6", <DisplayNameModel>{
            "key": "item:MaxCapBag6",
            "namespace": "item",
            "internalName": "MaxCapBag6",
            "displayName": "Miniscule Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag8", <DisplayNameModel>{
            "key": "item:MaxCapBag8",
            "namespace": "item",
            "internalName": "MaxCapBag8",
            "displayName": "Cramped Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBag10", <DisplayNameModel>{
            "key": "item:MaxCapBag10",
            "namespace": "item",
            "internalName": "MaxCapBag10",
            "displayName": "Small Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF3", <DisplayNameModel>{
            "key": "item:MaxCapBagF3",
            "namespace": "item",
            "internalName": "MaxCapBagF3",
            "displayName": "Average Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF4", <DisplayNameModel>{
            "key": "item:MaxCapBagF4",
            "namespace": "item",
            "internalName": "MaxCapBagF4",
            "displayName": "Sizable Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF5", <DisplayNameModel>{
            "key": "item:MaxCapBagF5",
            "namespace": "item",
            "internalName": "MaxCapBagF5",
            "displayName": "Big Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF6", <DisplayNameModel>{
            "key": "item:MaxCapBagF6",
            "namespace": "item",
            "internalName": "MaxCapBagF6",
            "displayName": "Large Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF7", <DisplayNameModel>{
            "key": "item:MaxCapBagF7",
            "namespace": "item",
            "internalName": "MaxCapBagF7",
            "displayName": "Massive Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF8", <DisplayNameModel>{
            "key": "item:MaxCapBagF8",
            "namespace": "item",
            "internalName": "MaxCapBagF8",
            "displayName": "Volumetric Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF9", <DisplayNameModel>{
            "key": "item:MaxCapBagF9",
            "namespace": "item",
            "internalName": "MaxCapBagF9",
            "displayName": "Colossal Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF10", <DisplayNameModel>{
            "key": "item:MaxCapBagF10",
            "namespace": "item",
            "internalName": "MaxCapBagF10",
            "displayName": "Gargantuan Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF11", <DisplayNameModel>{
            "key": "item:MaxCapBagF11",
            "namespace": "item",
            "internalName": "MaxCapBagF11",
            "displayName": "Herculean Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagF12", <DisplayNameModel>{
            "key": "item:MaxCapBagF12",
            "namespace": "item",
            "internalName": "MaxCapBagF12",
            "displayName": "Enormous Food Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM1", <DisplayNameModel>{
            "key": "item:MaxCapBagM1",
            "namespace": "item",
            "internalName": "MaxCapBagM1",
            "displayName": "Mini Materials Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM2", <DisplayNameModel>{
            "key": "item:MaxCapBagM2",
            "namespace": "item",
            "internalName": "MaxCapBagM2",
            "displayName": "Cramped Material Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM3", <DisplayNameModel>{
            "key": "item:MaxCapBagM3",
            "namespace": "item",
            "internalName": "MaxCapBagM3",
            "displayName": "Small Material Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM4", <DisplayNameModel>{
            "key": "item:MaxCapBagM4",
            "namespace": "item",
            "internalName": "MaxCapBagM4",
            "displayName": "Average Material Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM5", <DisplayNameModel>{
            "key": "item:MaxCapBagM5",
            "namespace": "item",
            "internalName": "MaxCapBagM5",
            "displayName": "Sizable Materials Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM6", <DisplayNameModel>{
            "key": "item:MaxCapBagM6",
            "namespace": "item",
            "internalName": "MaxCapBagM6",
            "displayName": "Big Materials Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM7", <DisplayNameModel>{
            "key": "item:MaxCapBagM7",
            "namespace": "item",
            "internalName": "MaxCapBagM7",
            "displayName": "Large Materials Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM8", <DisplayNameModel>{
            "key": "item:MaxCapBagM8",
            "namespace": "item",
            "internalName": "MaxCapBagM8",
            "displayName": "Massive Materials Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM9", <DisplayNameModel>{
            "key": "item:MaxCapBagM9",
            "namespace": "item",
            "internalName": "MaxCapBagM9",
            "displayName": "Volumetric Matty Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM10", <DisplayNameModel>{
            "key": "item:MaxCapBagM10",
            "namespace": "item",
            "internalName": "MaxCapBagM10",
            "displayName": "Colossal Matty Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM11", <DisplayNameModel>{
            "key": "item:MaxCapBagM11",
            "namespace": "item",
            "internalName": "MaxCapBagM11",
            "displayName": "Gargantuan Matty Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM12", <DisplayNameModel>{
            "key": "item:MaxCapBagM12",
            "namespace": "item",
            "internalName": "MaxCapBagM12",
            "displayName": "Herculean Matty Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagM13", <DisplayNameModel>{
            "key": "item:MaxCapBagM13",
            "namespace": "item",
            "internalName": "MaxCapBagM13",
            "displayName": "Enormous Matty Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi0", <DisplayNameModel>{
            "key": "item:MaxCapBagFi0",
            "namespace": "item",
            "internalName": "MaxCapBagFi0",
            "displayName": "Miniature Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi1", <DisplayNameModel>{
            "key": "item:MaxCapBagFi1",
            "namespace": "item",
            "internalName": "MaxCapBagFi1",
            "displayName": "Cramped Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi2", <DisplayNameModel>{
            "key": "item:MaxCapBagFi2",
            "namespace": "item",
            "internalName": "MaxCapBagFi2",
            "displayName": "Small Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi3", <DisplayNameModel>{
            "key": "item:MaxCapBagFi3",
            "namespace": "item",
            "internalName": "MaxCapBagFi3",
            "displayName": "Average Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi4", <DisplayNameModel>{
            "key": "item:MaxCapBagFi4",
            "namespace": "item",
            "internalName": "MaxCapBagFi4",
            "displayName": "Sizable Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi5", <DisplayNameModel>{
            "key": "item:MaxCapBagFi5",
            "namespace": "item",
            "internalName": "MaxCapBagFi5",
            "displayName": "Big Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi6", <DisplayNameModel>{
            "key": "item:MaxCapBagFi6",
            "namespace": "item",
            "internalName": "MaxCapBagFi6",
            "displayName": "Large Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi7", <DisplayNameModel>{
            "key": "item:MaxCapBagFi7",
            "namespace": "item",
            "internalName": "MaxCapBagFi7",
            "displayName": "Massive Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi8", <DisplayNameModel>{
            "key": "item:MaxCapBagFi8",
            "namespace": "item",
            "internalName": "MaxCapBagFi8",
            "displayName": "Volumetric Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi9", <DisplayNameModel>{
            "key": "item:MaxCapBagFi9",
            "namespace": "item",
            "internalName": "MaxCapBagFi9",
            "displayName": "Colossal Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi10", <DisplayNameModel>{
            "key": "item:MaxCapBagFi10",
            "namespace": "item",
            "internalName": "MaxCapBagFi10",
            "displayName": "Gargantuan Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi11", <DisplayNameModel>{
            "key": "item:MaxCapBagFi11",
            "namespace": "item",
            "internalName": "MaxCapBagFi11",
            "displayName": "Herculean Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagFi12", <DisplayNameModel>{
            "key": "item:MaxCapBagFi12",
            "namespace": "item",
            "internalName": "MaxCapBagFi12",
            "displayName": "Enormous Fish Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB0", <DisplayNameModel>{
            "key": "item:MaxCapBagB0",
            "namespace": "item",
            "internalName": "MaxCapBagB0",
            "displayName": "Miniature Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB1", <DisplayNameModel>{
            "key": "item:MaxCapBagB1",
            "namespace": "item",
            "internalName": "MaxCapBagB1",
            "displayName": "Cramped Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB2", <DisplayNameModel>{
            "key": "item:MaxCapBagB2",
            "namespace": "item",
            "internalName": "MaxCapBagB2",
            "displayName": "Small Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB3", <DisplayNameModel>{
            "key": "item:MaxCapBagB3",
            "namespace": "item",
            "internalName": "MaxCapBagB3",
            "displayName": "Average Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB4", <DisplayNameModel>{
            "key": "item:MaxCapBagB4",
            "namespace": "item",
            "internalName": "MaxCapBagB4",
            "displayName": "Sizable Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB5", <DisplayNameModel>{
            "key": "item:MaxCapBagB5",
            "namespace": "item",
            "internalName": "MaxCapBagB5",
            "displayName": "Big Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB6", <DisplayNameModel>{
            "key": "item:MaxCapBagB6",
            "namespace": "item",
            "internalName": "MaxCapBagB6",
            "displayName": "Large Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB7", <DisplayNameModel>{
            "key": "item:MaxCapBagB7",
            "namespace": "item",
            "internalName": "MaxCapBagB7",
            "displayName": "Massive Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB8", <DisplayNameModel>{
            "key": "item:MaxCapBagB8",
            "namespace": "item",
            "internalName": "MaxCapBagB8",
            "displayName": "Volumetric Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB9", <DisplayNameModel>{
            "key": "item:MaxCapBagB9",
            "namespace": "item",
            "internalName": "MaxCapBagB9",
            "displayName": "Colossal Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB10", <DisplayNameModel>{
            "key": "item:MaxCapBagB10",
            "namespace": "item",
            "internalName": "MaxCapBagB10",
            "displayName": "Gargantuan Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB11", <DisplayNameModel>{
            "key": "item:MaxCapBagB11",
            "namespace": "item",
            "internalName": "MaxCapBagB11",
            "displayName": "Herculean Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagB12", <DisplayNameModel>{
            "key": "item:MaxCapBagB12",
            "namespace": "item",
            "internalName": "MaxCapBagB12",
            "displayName": "Enormous Bug Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr0", <DisplayNameModel>{
            "key": "item:MaxCapBagTr0",
            "namespace": "item",
            "internalName": "MaxCapBagTr0",
            "displayName": "Cramped Critter Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr1", <DisplayNameModel>{
            "key": "item:MaxCapBagTr1",
            "namespace": "item",
            "internalName": "MaxCapBagTr1",
            "displayName": "Small Critter Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr2", <DisplayNameModel>{
            "key": "item:MaxCapBagTr2",
            "namespace": "item",
            "internalName": "MaxCapBagTr2",
            "displayName": "Average Critter Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr3", <DisplayNameModel>{
            "key": "item:MaxCapBagTr3",
            "namespace": "item",
            "internalName": "MaxCapBagTr3",
            "displayName": "Sizable Critter Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr4", <DisplayNameModel>{
            "key": "item:MaxCapBagTr4",
            "namespace": "item",
            "internalName": "MaxCapBagTr4",
            "displayName": "Big Critter Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr5", <DisplayNameModel>{
            "key": "item:MaxCapBagTr5",
            "namespace": "item",
            "internalName": "MaxCapBagTr5",
            "displayName": "Large Critter Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr6", <DisplayNameModel>{
            "key": "item:MaxCapBagTr6",
            "namespace": "item",
            "internalName": "MaxCapBagTr6",
            "displayName": "Massive Critter Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr7", <DisplayNameModel>{
            "key": "item:MaxCapBagTr7",
            "namespace": "item",
            "internalName": "MaxCapBagTr7",
            "displayName": "Volumetric Critta Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr8", <DisplayNameModel>{
            "key": "item:MaxCapBagTr8",
            "namespace": "item",
            "internalName": "MaxCapBagTr8",
            "displayName": "Colossal Critta Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr9", <DisplayNameModel>{
            "key": "item:MaxCapBagTr9",
            "namespace": "item",
            "internalName": "MaxCapBagTr9",
            "displayName": "Gargantuan Critta Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr10", <DisplayNameModel>{
            "key": "item:MaxCapBagTr10",
            "namespace": "item",
            "internalName": "MaxCapBagTr10",
            "displayName": "Herculean Critta Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagTr11", <DisplayNameModel>{
            "key": "item:MaxCapBagTr11",
            "namespace": "item",
            "internalName": "MaxCapBagTr11",
            "displayName": "Enormous Critta Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS0", <DisplayNameModel>{
            "key": "item:MaxCapBagS0",
            "namespace": "item",
            "internalName": "MaxCapBagS0",
            "displayName": "Cramped Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS1", <DisplayNameModel>{
            "key": "item:MaxCapBagS1",
            "namespace": "item",
            "internalName": "MaxCapBagS1",
            "displayName": "Small Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS2", <DisplayNameModel>{
            "key": "item:MaxCapBagS2",
            "namespace": "item",
            "internalName": "MaxCapBagS2",
            "displayName": "Average Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS3", <DisplayNameModel>{
            "key": "item:MaxCapBagS3",
            "namespace": "item",
            "internalName": "MaxCapBagS3",
            "displayName": "Sizable Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS4", <DisplayNameModel>{
            "key": "item:MaxCapBagS4",
            "namespace": "item",
            "internalName": "MaxCapBagS4",
            "displayName": "Big Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS5", <DisplayNameModel>{
            "key": "item:MaxCapBagS5",
            "namespace": "item",
            "internalName": "MaxCapBagS5",
            "displayName": "Large Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS6", <DisplayNameModel>{
            "key": "item:MaxCapBagS6",
            "namespace": "item",
            "internalName": "MaxCapBagS6",
            "displayName": "Massive Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS7", <DisplayNameModel>{
            "key": "item:MaxCapBagS7",
            "namespace": "item",
            "internalName": "MaxCapBagS7",
            "displayName": "Volumetric Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS8", <DisplayNameModel>{
            "key": "item:MaxCapBagS8",
            "namespace": "item",
            "internalName": "MaxCapBagS8",
            "displayName": "Colossal Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS9", <DisplayNameModel>{
            "key": "item:MaxCapBagS9",
            "namespace": "item",
            "internalName": "MaxCapBagS9",
            "displayName": "Gargantuan Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS10", <DisplayNameModel>{
            "key": "item:MaxCapBagS10",
            "namespace": "item",
            "internalName": "MaxCapBagS10",
            "displayName": "Herculean Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MaxCapBagS11", <DisplayNameModel>{
            "key": "item:MaxCapBagS11",
            "namespace": "item",
            "internalName": "MaxCapBagS11",
            "displayName": "Enormous Soul Pouch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Key1", <DisplayNameModel>{
            "key": "item:Key1",
            "namespace": "item",
            "internalName": "Key1",
            "displayName": "Forest Villa Key",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Key2", <DisplayNameModel>{
            "key": "item:Key2",
            "namespace": "item",
            "internalName": "Key2",
            "displayName": "Efaunt's Tomb Key",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Key3", <DisplayNameModel>{
            "key": "item:Key3",
            "namespace": "item",
            "internalName": "Key3",
            "displayName": "Chizoar's Cavern Key",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Key4", <DisplayNameModel>{
            "key": "item:Key4",
            "namespace": "item",
            "internalName": "Key4",
            "displayName": "Troll's Enclave Key",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Key5", <DisplayNameModel>{
            "key": "item:Key5",
            "namespace": "item",
            "internalName": "Key5",
            "displayName": "Kruk's Volcano Key",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ObolFrag", <DisplayNameModel>{
            "key": "item:ObolFrag",
            "namespace": "item",
            "internalName": "ObolFrag",
            "displayName": "Obol Fragment",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DoubleAFKtix", <DisplayNameModel>{
            "key": "item:DoubleAFKtix",
            "namespace": "item",
            "internalName": "DoubleAFKtix",
            "displayName": "Double AFK Gain Ticket",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TixCol", <DisplayNameModel>{
            "key": "item:TixCol",
            "namespace": "item",
            "internalName": "TixCol",
            "displayName": "Colosseum Ticket",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DeliveryBox", <DisplayNameModel>{
            "key": "item:DeliveryBox",
            "namespace": "item",
            "internalName": "DeliveryBox",
            "displayName": "Delivery Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SilverPen", <DisplayNameModel>{
            "key": "item:SilverPen",
            "namespace": "item",
            "internalName": "SilverPen",
            "displayName": "Silver Pen",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PremiumGem", <DisplayNameModel>{
            "key": "item:PremiumGem",
            "namespace": "item",
            "internalName": "PremiumGem",
            "displayName": "Gem",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentPoint1", <DisplayNameModel>{
            "key": "item:TalentPoint1",
            "namespace": "item",
            "internalName": "TalentPoint1",
            "displayName": "Talent Point Tab 1",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentPoint2", <DisplayNameModel>{
            "key": "item:TalentPoint2",
            "namespace": "item",
            "internalName": "TalentPoint2",
            "displayName": "Talent Point Tab 2",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentPoint3", <DisplayNameModel>{
            "key": "item:TalentPoint3",
            "namespace": "item",
            "internalName": "TalentPoint3",
            "displayName": "Talent Point Tab 3",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentPoint4", <DisplayNameModel>{
            "key": "item:TalentPoint4",
            "namespace": "item",
            "internalName": "TalentPoint4",
            "displayName": "Talent Point Tab 4",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentPoint5", <DisplayNameModel>{
            "key": "item:TalentPoint5",
            "namespace": "item",
            "internalName": "TalentPoint5",
            "displayName": "Talent Point Tab 5",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentPoint6", <DisplayNameModel>{
            "key": "item:TalentPoint6",
            "namespace": "item",
            "internalName": "TalentPoint6",
            "displayName": "Talent Point Special Tab",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Gfoodcoupon", <DisplayNameModel>{
            "key": "item:Gfoodcoupon",
            "namespace": "item",
            "internalName": "Gfoodcoupon",
            "displayName": "Gold Food Coupon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GfoodcouponS", <DisplayNameModel>{
            "key": "item:GfoodcouponS",
            "namespace": "item",
            "internalName": "GfoodcouponS",
            "displayName": "Statue Coupon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ItemsCoupon1", <DisplayNameModel>{
            "key": "item:ItemsCoupon1",
            "namespace": "item",
            "internalName": "ItemsCoupon1",
            "displayName": "Resource Coupon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ItemsCoupon2", <DisplayNameModel>{
            "key": "item:ItemsCoupon2",
            "namespace": "item",
            "internalName": "ItemsCoupon2",
            "displayName": "Really Really Resource Coupon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest14", <DisplayNameModel>{
            "key": "item:Quest14",
            "namespace": "item",
            "internalName": "Quest14",
            "displayName": "Employment Statistics",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest15", <DisplayNameModel>{
            "key": "item:Quest15",
            "namespace": "item",
            "internalName": "Quest15",
            "displayName": "Red Frisbee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest16", <DisplayNameModel>{
            "key": "item:Quest16",
            "namespace": "item",
            "internalName": "Quest16",
            "displayName": "Broken Mic",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest18", <DisplayNameModel>{
            "key": "item:Quest18",
            "namespace": "item",
            "internalName": "Quest18",
            "displayName": "Loomi's Room Key",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest19", <DisplayNameModel>{
            "key": "item:Quest19",
            "namespace": "item",
            "internalName": "Quest19",
            "displayName": "Golden Dubloon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest20", <DisplayNameModel>{
            "key": "item:Quest20",
            "namespace": "item",
            "internalName": "Quest20",
            "displayName": "Signed Arrest Warrant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest21", <DisplayNameModel>{
            "key": "item:Quest21",
            "namespace": "item",
            "internalName": "Quest21",
            "displayName": "Time Thingy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest22", <DisplayNameModel>{
            "key": "item:Quest22",
            "namespace": "item",
            "internalName": "Quest22",
            "displayName": "Corporatube Sub",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest23", <DisplayNameModel>{
            "key": "item:Quest23",
            "namespace": "item",
            "internalName": "Quest23",
            "displayName": "Instablab Follower",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest24", <DisplayNameModel>{
            "key": "item:Quest24",
            "namespace": "item",
            "internalName": "Quest24",
            "displayName": "Cloudsound Follower",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest25", <DisplayNameModel>{
            "key": "item:Quest25",
            "namespace": "item",
            "internalName": "Quest25",
            "displayName": "Birthday Card",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest26", <DisplayNameModel>{
            "key": "item:Quest26",
            "namespace": "item",
            "internalName": "Quest26",
            "displayName": "Pre Crime Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest27", <DisplayNameModel>{
            "key": "item:Quest27",
            "namespace": "item",
            "internalName": "Quest27",
            "displayName": "Bag o Nuts",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest28", <DisplayNameModel>{
            "key": "item:Quest28",
            "namespace": "item",
            "internalName": "Quest28",
            "displayName": "IOU one W7 Crystal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GoldricP1", <DisplayNameModel>{
            "key": "item:GoldricP1",
            "namespace": "item",
            "internalName": "GoldricP1",
            "displayName": "Casual Confidante",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:KeyFrag", <DisplayNameModel>{
            "key": "item:KeyFrag",
            "namespace": "item",
            "internalName": "KeyFrag",
            "displayName": "Keychain Fragment",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungCredits1", <DisplayNameModel>{
            "key": "item:DungCredits1",
            "namespace": "item",
            "internalName": "DungCredits1",
            "displayName": "Dungeon Credits",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:LootDice", <DisplayNameModel>{
            "key": "item:LootDice",
            "namespace": "item",
            "internalName": "LootDice",
            "displayName": "Loot Dice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tree7D", <DisplayNameModel>{
            "key": "item:Tree7D",
            "namespace": "item",
            "internalName": "Tree7D",
            "displayName": "Wispy Tree Log",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PlatD", <DisplayNameModel>{
            "key": "item:PlatD",
            "namespace": "item",
            "internalName": "PlatD",
            "displayName": "Platinum Ore",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish1D", <DisplayNameModel>{
            "key": "item:Fish1D",
            "namespace": "item",
            "internalName": "Fish1D",
            "displayName": "Goldfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Fish3D", <DisplayNameModel>{
            "key": "item:Fish3D",
            "namespace": "item",
            "internalName": "Fish3D",
            "displayName": "Jellyfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Cashb", <DisplayNameModel>{
            "key": "item:Cashb",
            "namespace": "item",
            "internalName": "Cashb",
            "displayName": "Ice Dollar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Dung3Ice", <DisplayNameModel>{
            "key": "item:Dung3Ice",
            "namespace": "item",
            "internalName": "Dung3Ice",
            "displayName": "Basement Cube",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown0", <DisplayNameModel>{
            "key": "item:EquipmentGown0",
            "namespace": "item",
            "internalName": "EquipmentGown0",
            "displayName": "Pyromancer Robes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown1", <DisplayNameModel>{
            "key": "item:EquipmentGown1",
            "namespace": "item",
            "internalName": "EquipmentGown1",
            "displayName": "Cobalt Robe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown2", <DisplayNameModel>{
            "key": "item:EquipmentGown2",
            "namespace": "item",
            "internalName": "EquipmentGown2",
            "displayName": "Abyssal Robe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown3", <DisplayNameModel>{
            "key": "item:EquipmentGown3",
            "namespace": "item",
            "internalName": "EquipmentGown3",
            "displayName": "Evergreen Robe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown4", <DisplayNameModel>{
            "key": "item:EquipmentGown4",
            "namespace": "item",
            "internalName": "EquipmentGown4",
            "displayName": "Silkshard Robe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown5", <DisplayNameModel>{
            "key": "item:EquipmentGown5",
            "namespace": "item",
            "internalName": "EquipmentGown5",
            "displayName": "Corsair Uniform",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown6", <DisplayNameModel>{
            "key": "item:EquipmentGown6",
            "namespace": "item",
            "internalName": "EquipmentGown6",
            "displayName": "Bulwark Armor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown7", <DisplayNameModel>{
            "key": "item:EquipmentGown7",
            "namespace": "item",
            "internalName": "EquipmentGown7",
            "displayName": "Time Traveler Outfit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown8", <DisplayNameModel>{
            "key": "item:EquipmentGown8",
            "namespace": "item",
            "internalName": "EquipmentGown8",
            "displayName": "Arctic Furcoat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentGown9", <DisplayNameModel>{
            "key": "item:EquipmentGown9",
            "namespace": "item",
            "internalName": "EquipmentGown9",
            "displayName": "Celebration Gown",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain0", <DisplayNameModel>{
            "key": "item:EquipmentKeychain0",
            "namespace": "item",
            "internalName": "EquipmentKeychain0",
            "displayName": "Simple Key Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain1", <DisplayNameModel>{
            "key": "item:EquipmentKeychain1",
            "namespace": "item",
            "internalName": "EquipmentKeychain1",
            "displayName": "Leafy Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain2", <DisplayNameModel>{
            "key": "item:EquipmentKeychain2",
            "namespace": "item",
            "internalName": "EquipmentKeychain2",
            "displayName": "Red Sneaker Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain3", <DisplayNameModel>{
            "key": "item:EquipmentKeychain3",
            "namespace": "item",
            "internalName": "EquipmentKeychain3",
            "displayName": "Wartooth Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain4", <DisplayNameModel>{
            "key": "item:EquipmentKeychain4",
            "namespace": "item",
            "internalName": "EquipmentKeychain4",
            "displayName": "8 Ball Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain5", <DisplayNameModel>{
            "key": "item:EquipmentKeychain5",
            "namespace": "item",
            "internalName": "EquipmentKeychain5",
            "displayName": "Piggy Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain6", <DisplayNameModel>{
            "key": "item:EquipmentKeychain6",
            "namespace": "item",
            "internalName": "EquipmentKeychain6",
            "displayName": "Dumbphone Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain7", <DisplayNameModel>{
            "key": "item:EquipmentKeychain7",
            "namespace": "item",
            "internalName": "EquipmentKeychain7",
            "displayName": "Horn Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain8", <DisplayNameModel>{
            "key": "item:EquipmentKeychain8",
            "namespace": "item",
            "internalName": "EquipmentKeychain8",
            "displayName": "Rustic Key Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain9", <DisplayNameModel>{
            "key": "item:EquipmentKeychain9",
            "namespace": "item",
            "internalName": "EquipmentKeychain9",
            "displayName": "Taco Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain10", <DisplayNameModel>{
            "key": "item:EquipmentKeychain10",
            "namespace": "item",
            "internalName": "EquipmentKeychain10",
            "displayName": "Cactus Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain11", <DisplayNameModel>{
            "key": "item:EquipmentKeychain11",
            "namespace": "item",
            "internalName": "EquipmentKeychain11",
            "displayName": "Relic Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain12", <DisplayNameModel>{
            "key": "item:EquipmentKeychain12",
            "namespace": "item",
            "internalName": "EquipmentKeychain12",
            "displayName": "Balloon Dog Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain13", <DisplayNameModel>{
            "key": "item:EquipmentKeychain13",
            "namespace": "item",
            "internalName": "EquipmentKeychain13",
            "displayName": "Frozen Tart Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain14", <DisplayNameModel>{
            "key": "item:EquipmentKeychain14",
            "namespace": "item",
            "internalName": "EquipmentKeychain14",
            "displayName": "Whatamelon Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain15", <DisplayNameModel>{
            "key": "item:EquipmentKeychain15",
            "namespace": "item",
            "internalName": "EquipmentKeychain15",
            "displayName": "9 Ball Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain16", <DisplayNameModel>{
            "key": "item:EquipmentKeychain16",
            "namespace": "item",
            "internalName": "EquipmentKeychain16",
            "displayName": "Pincer Hand Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain17", <DisplayNameModel>{
            "key": "item:EquipmentKeychain17",
            "namespace": "item",
            "internalName": "EquipmentKeychain17",
            "displayName": "Gilded Key Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain18", <DisplayNameModel>{
            "key": "item:EquipmentKeychain18",
            "namespace": "item",
            "internalName": "EquipmentKeychain18",
            "displayName": "Sushi Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain19", <DisplayNameModel>{
            "key": "item:EquipmentKeychain19",
            "namespace": "item",
            "internalName": "EquipmentKeychain19",
            "displayName": "Time Candy Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain20", <DisplayNameModel>{
            "key": "item:EquipmentKeychain20",
            "namespace": "item",
            "internalName": "EquipmentKeychain20",
            "displayName": "Star Blobulyte Galaxy Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain21", <DisplayNameModel>{
            "key": "item:EquipmentKeychain21",
            "namespace": "item",
            "internalName": "EquipmentKeychain21",
            "displayName": "Mmm Donut Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain22", <DisplayNameModel>{
            "key": "item:EquipmentKeychain22",
            "namespace": "item",
            "internalName": "EquipmentKeychain22",
            "displayName": "Negative 7 Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain23", <DisplayNameModel>{
            "key": "item:EquipmentKeychain23",
            "namespace": "item",
            "internalName": "EquipmentKeychain23",
            "displayName": "Diamond Honker Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain24", <DisplayNameModel>{
            "key": "item:EquipmentKeychain24",
            "namespace": "item",
            "internalName": "EquipmentKeychain24",
            "displayName": "BobGoldPickle Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain25", <DisplayNameModel>{
            "key": "item:EquipmentKeychain25",
            "namespace": "item",
            "internalName": "EquipmentKeychain25",
            "displayName": "Eye Owe Ess Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain26", <DisplayNameModel>{
            "key": "item:EquipmentKeychain26",
            "namespace": "item",
            "internalName": "EquipmentKeychain26",
            "displayName": "Key to Desert Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain27", <DisplayNameModel>{
            "key": "item:EquipmentKeychain27",
            "namespace": "item",
            "internalName": "EquipmentKeychain27",
            "displayName": "Key to Mountains Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain28", <DisplayNameModel>{
            "key": "item:EquipmentKeychain28",
            "namespace": "item",
            "internalName": "EquipmentKeychain28",
            "displayName": "Key to Purgatory Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentKeychain29", <DisplayNameModel>{
            "key": "item:EquipmentKeychain29",
            "namespace": "item",
            "internalName": "EquipmentKeychain29",
            "displayName": "Spiritlord Horn Chain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools1", <DisplayNameModel>{
            "key": "item:EquipmentTools1",
            "namespace": "item",
            "internalName": "EquipmentTools1",
            "displayName": "Junk Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools2", <DisplayNameModel>{
            "key": "item:EquipmentTools2",
            "namespace": "item",
            "internalName": "EquipmentTools2",
            "displayName": "Copper Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools3", <DisplayNameModel>{
            "key": "item:EquipmentTools3",
            "namespace": "item",
            "internalName": "EquipmentTools3",
            "displayName": "Iron Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools5", <DisplayNameModel>{
            "key": "item:EquipmentTools5",
            "namespace": "item",
            "internalName": "EquipmentTools5",
            "displayName": "Gold Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools6", <DisplayNameModel>{
            "key": "item:EquipmentTools6",
            "namespace": "item",
            "internalName": "EquipmentTools6",
            "displayName": "Platinum Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools7", <DisplayNameModel>{
            "key": "item:EquipmentTools7",
            "namespace": "item",
            "internalName": "EquipmentTools7",
            "displayName": "Dementia Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools11", <DisplayNameModel>{
            "key": "item:EquipmentTools11",
            "namespace": "item",
            "internalName": "EquipmentTools11",
            "displayName": "Void Imperium Pik",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools8", <DisplayNameModel>{
            "key": "item:EquipmentTools8",
            "namespace": "item",
            "internalName": "EquipmentTools8",
            "displayName": "Lustre Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools12", <DisplayNameModel>{
            "key": "item:EquipmentTools12",
            "namespace": "item",
            "internalName": "EquipmentTools12",
            "displayName": "Starfire Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools9", <DisplayNameModel>{
            "key": "item:EquipmentTools9",
            "namespace": "item",
            "internalName": "EquipmentTools9",
            "displayName": "Dreadlo Pickolo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools14", <DisplayNameModel>{
            "key": "item:EquipmentTools14",
            "namespace": "item",
            "internalName": "EquipmentTools14",
            "displayName": "Marbiglass Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools15", <DisplayNameModel>{
            "key": "item:EquipmentTools15",
            "namespace": "item",
            "internalName": "EquipmentTools15",
            "displayName": "Destroyer of the Mollo Gomme",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools16", <DisplayNameModel>{
            "key": "item:EquipmentTools16",
            "namespace": "item",
            "internalName": "EquipmentTools16",
            "displayName": "Prehistoric Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools17", <DisplayNameModel>{
            "key": "item:EquipmentTools17",
            "namespace": "item",
            "internalName": "EquipmentTools17",
            "displayName": "Brimstone Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools10", <DisplayNameModel>{
            "key": "item:EquipmentTools10",
            "namespace": "item",
            "internalName": "EquipmentTools10",
            "displayName": "Poopy Pickaxe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentTools13", <DisplayNameModel>{
            "key": "item:EquipmentTools13",
            "namespace": "item",
            "internalName": "EquipmentTools13",
            "displayName": "Skewered Snek",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet0", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet0",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet0",
            "displayName": "Old Hatchet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet3", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet3",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet3",
            "displayName": "Copper Chopper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet1", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet1",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet1",
            "displayName": "Iron Hatchet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet2b", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet2b",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet2b",
            "displayName": "Stinky Axe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet2", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet2",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet2",
            "displayName": "Golden Axe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet4", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet4",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet4",
            "displayName": "Plat Hatchet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet5", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet5",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet5",
            "displayName": "Dementia Dicer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet7", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet7",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet7",
            "displayName": "Void Imperium Axe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet6", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet6",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet6",
            "displayName": "Lustre Logger",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet8", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet8",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet8",
            "displayName": "Starfire Hatchet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet9", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet9",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet9",
            "displayName": "Dreadlo Hatchet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet12", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet12",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet12",
            "displayName": "Marbiglass Hatchet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet10", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet10",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet10",
            "displayName": "Annihilator of the Yggdrasil",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet11", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet11",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet11",
            "displayName": "Grumbie the Hatchet Hammer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet13", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet13",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet13",
            "displayName": "Prehistoric Choppah",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentToolsHatchet14", <DisplayNameModel>{
            "key": "item:EquipmentToolsHatchet14",
            "namespace": "item",
            "internalName": "EquipmentToolsHatchet14",
            "displayName": "Brimstone Choppah",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod1", <DisplayNameModel>{
            "key": "item:FishingRod1",
            "namespace": "item",
            "internalName": "FishingRod1",
            "displayName": "Wood Fishing Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod2", <DisplayNameModel>{
            "key": "item:FishingRod2",
            "namespace": "item",
            "internalName": "FishingRod2",
            "displayName": "Copper Fish Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod3", <DisplayNameModel>{
            "key": "item:FishingRod3",
            "namespace": "item",
            "internalName": "FishingRod3",
            "displayName": "Iron Fishing Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod4", <DisplayNameModel>{
            "key": "item:FishingRod4",
            "namespace": "item",
            "internalName": "FishingRod4",
            "displayName": "Gold Fishing Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod5", <DisplayNameModel>{
            "key": "item:FishingRod5",
            "namespace": "item",
            "internalName": "FishingRod5",
            "displayName": "Plat Fishing Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod6", <DisplayNameModel>{
            "key": "item:FishingRod6",
            "namespace": "item",
            "internalName": "FishingRod6",
            "displayName": "Dementia Rod for Fishing",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod7", <DisplayNameModel>{
            "key": "item:FishingRod7",
            "namespace": "item",
            "internalName": "FishingRod7",
            "displayName": "Void Imperium Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod8", <DisplayNameModel>{
            "key": "item:FishingRod8",
            "namespace": "item",
            "internalName": "FishingRod8",
            "displayName": "Lustre Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod9", <DisplayNameModel>{
            "key": "item:FishingRod9",
            "namespace": "item",
            "internalName": "FishingRod9",
            "displayName": "Starfire Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod10", <DisplayNameModel>{
            "key": "item:FishingRod10",
            "namespace": "item",
            "internalName": "FishingRod10",
            "displayName": "Dreadlo Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod11", <DisplayNameModel>{
            "key": "item:FishingRod11",
            "namespace": "item",
            "internalName": "FishingRod11",
            "displayName": "Marbiglass Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod12", <DisplayNameModel>{
            "key": "item:FishingRod12",
            "namespace": "item",
            "internalName": "FishingRod12",
            "displayName": "Angler of the Iliunne",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod13", <DisplayNameModel>{
            "key": "item:FishingRod13",
            "namespace": "item",
            "internalName": "FishingRod13",
            "displayName": "Prehistoric Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FishingRod14", <DisplayNameModel>{
            "key": "item:FishingRod14",
            "namespace": "item",
            "internalName": "FishingRod14",
            "displayName": "Brimstone Rod",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet1", <DisplayNameModel>{
            "key": "item:CatchingNet1",
            "namespace": "item",
            "internalName": "CatchingNet1",
            "displayName": "Bug Net",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet2", <DisplayNameModel>{
            "key": "item:CatchingNet2",
            "namespace": "item",
            "internalName": "CatchingNet2",
            "displayName": "Copper Netted Net",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet3", <DisplayNameModel>{
            "key": "item:CatchingNet3",
            "namespace": "item",
            "internalName": "CatchingNet3",
            "displayName": "Reinforced Net",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet4", <DisplayNameModel>{
            "key": "item:CatchingNet4",
            "namespace": "item",
            "internalName": "CatchingNet4",
            "displayName": "Golden Net",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet5", <DisplayNameModel>{
            "key": "item:CatchingNet5",
            "namespace": "item",
            "internalName": "CatchingNet5",
            "displayName": "Platinet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet6", <DisplayNameModel>{
            "key": "item:CatchingNet6",
            "namespace": "item",
            "internalName": "CatchingNet6",
            "displayName": "Dementia Net",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet7", <DisplayNameModel>{
            "key": "item:CatchingNet7",
            "namespace": "item",
            "internalName": "CatchingNet7",
            "displayName": "Void Imperium Net",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet8", <DisplayNameModel>{
            "key": "item:CatchingNet8",
            "namespace": "item",
            "internalName": "CatchingNet8",
            "displayName": "Lustre Netting",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet9", <DisplayNameModel>{
            "key": "item:CatchingNet9",
            "namespace": "item",
            "internalName": "CatchingNet9",
            "displayName": "Starfire Trim Netting",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet10", <DisplayNameModel>{
            "key": "item:CatchingNet10",
            "namespace": "item",
            "internalName": "CatchingNet10",
            "displayName": "Dreadlo Matted Netting",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet11", <DisplayNameModel>{
            "key": "item:CatchingNet11",
            "namespace": "item",
            "internalName": "CatchingNet11",
            "displayName": "Marbiglass Netting",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet12", <DisplayNameModel>{
            "key": "item:CatchingNet12",
            "namespace": "item",
            "internalName": "CatchingNet12",
            "displayName": "Wrangler of the Qoxzul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet13", <DisplayNameModel>{
            "key": "item:CatchingNet13",
            "namespace": "item",
            "internalName": "CatchingNet13",
            "displayName": "Prehistoric Netting",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CatchingNet14", <DisplayNameModel>{
            "key": "item:CatchingNet14",
            "namespace": "item",
            "internalName": "CatchingNet14",
            "displayName": "Brimstone Netting",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet1", <DisplayNameModel>{
            "key": "item:TrapBoxSet1",
            "namespace": "item",
            "internalName": "TrapBoxSet1",
            "displayName": "Cardboard Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet2", <DisplayNameModel>{
            "key": "item:TrapBoxSet2",
            "namespace": "item",
            "internalName": "TrapBoxSet2",
            "displayName": "Silkskin Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet3", <DisplayNameModel>{
            "key": "item:TrapBoxSet3",
            "namespace": "item",
            "internalName": "TrapBoxSet3",
            "displayName": "Wooden Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet4", <DisplayNameModel>{
            "key": "item:TrapBoxSet4",
            "namespace": "item",
            "internalName": "TrapBoxSet4",
            "displayName": "Natural Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet5", <DisplayNameModel>{
            "key": "item:TrapBoxSet5",
            "namespace": "item",
            "internalName": "TrapBoxSet5",
            "displayName": "Steel Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet6", <DisplayNameModel>{
            "key": "item:TrapBoxSet6",
            "namespace": "item",
            "internalName": "TrapBoxSet6",
            "displayName": "Meaty Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet7", <DisplayNameModel>{
            "key": "item:TrapBoxSet7",
            "namespace": "item",
            "internalName": "TrapBoxSet7",
            "displayName": "Royal Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet8", <DisplayNameModel>{
            "key": "item:TrapBoxSet8",
            "namespace": "item",
            "internalName": "TrapBoxSet8",
            "displayName": "Egalitarian Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet9", <DisplayNameModel>{
            "key": "item:TrapBoxSet9",
            "namespace": "item",
            "internalName": "TrapBoxSet9",
            "displayName": "Forbidden Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet10", <DisplayNameModel>{
            "key": "item:TrapBoxSet10",
            "namespace": "item",
            "internalName": "TrapBoxSet10",
            "displayName": "Containment of the Zrgyios",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet11", <DisplayNameModel>{
            "key": "item:TrapBoxSet11",
            "namespace": "item",
            "internalName": "TrapBoxSet11",
            "displayName": "Prehistoric Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrapBoxSet12", <DisplayNameModel>{
            "key": "item:TrapBoxSet12",
            "namespace": "item",
            "internalName": "TrapBoxSet12",
            "displayName": "Brimstone Traps",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull1", <DisplayNameModel>{
            "key": "item:WorshipSkull1",
            "namespace": "item",
            "internalName": "WorshipSkull1",
            "displayName": "Wax Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull2", <DisplayNameModel>{
            "key": "item:WorshipSkull2",
            "namespace": "item",
            "internalName": "WorshipSkull2",
            "displayName": "Ceramic Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull3", <DisplayNameModel>{
            "key": "item:WorshipSkull3",
            "namespace": "item",
            "internalName": "WorshipSkull3",
            "displayName": "Horned Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull4", <DisplayNameModel>{
            "key": "item:WorshipSkull4",
            "namespace": "item",
            "internalName": "WorshipSkull4",
            "displayName": "Prickle Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull5", <DisplayNameModel>{
            "key": "item:WorshipSkull5",
            "namespace": "item",
            "internalName": "WorshipSkull5",
            "displayName": "Manifested Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull6", <DisplayNameModel>{
            "key": "item:WorshipSkull6",
            "namespace": "item",
            "internalName": "WorshipSkull6",
            "displayName": "Glauss Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull7", <DisplayNameModel>{
            "key": "item:WorshipSkull7",
            "namespace": "item",
            "internalName": "WorshipSkull7",
            "displayName": "Luciferian Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull8", <DisplayNameModel>{
            "key": "item:WorshipSkull8",
            "namespace": "item",
            "internalName": "WorshipSkull8",
            "displayName": "Slush Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull9", <DisplayNameModel>{
            "key": "item:WorshipSkull9",
            "namespace": "item",
            "internalName": "WorshipSkull9",
            "displayName": "Dreadnaught Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull10", <DisplayNameModel>{
            "key": "item:WorshipSkull10",
            "namespace": "item",
            "internalName": "WorshipSkull10",
            "displayName": "Cultist Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull11", <DisplayNameModel>{
            "key": "item:WorshipSkull11",
            "namespace": "item",
            "internalName": "WorshipSkull11",
            "displayName": "Crystal Skull of Esquire Vnoze",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull12", <DisplayNameModel>{
            "key": "item:WorshipSkull12",
            "namespace": "item",
            "internalName": "WorshipSkull12",
            "displayName": "Prehistoric Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WorshipSkull13", <DisplayNameModel>{
            "key": "item:WorshipSkull13",
            "namespace": "item",
            "internalName": "WorshipSkull13",
            "displayName": "Brimstone Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DNAgun0", <DisplayNameModel>{
            "key": "item:DNAgun0",
            "namespace": "item",
            "internalName": "DNAgun0",
            "displayName": "Sappy DNA Splicer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DNAgun1", <DisplayNameModel>{
            "key": "item:DNAgun1",
            "namespace": "item",
            "internalName": "DNAgun1",
            "displayName": "Bolstered DNA Splicer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DNAgun2", <DisplayNameModel>{
            "key": "item:DNAgun2",
            "namespace": "item",
            "internalName": "DNAgun2",
            "displayName": "Double Barreled DNA Splicer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DNAgun3", <DisplayNameModel>{
            "key": "item:DNAgun3",
            "namespace": "item",
            "internalName": "DNAgun3",
            "displayName": "Ergonomic DNA Splicer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth1", <DisplayNameModel>{
            "key": "item:FoodHealth1",
            "namespace": "item",
            "internalName": "FoodHealth1",
            "displayName": "Nomwich",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth3", <DisplayNameModel>{
            "key": "item:FoodHealth3",
            "namespace": "item",
            "internalName": "FoodHealth3",
            "displayName": "Hot Dog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth2", <DisplayNameModel>{
            "key": "item:FoodHealth2",
            "namespace": "item",
            "internalName": "FoodHealth2",
            "displayName": "Cheezy Pizza",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Peanut", <DisplayNameModel>{
            "key": "item:Peanut",
            "namespace": "item",
            "internalName": "Peanut",
            "displayName": "Peanut",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth4", <DisplayNameModel>{
            "key": "item:FoodHealth4",
            "namespace": "item",
            "internalName": "FoodHealth4",
            "displayName": "Saucy Weiner",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth6", <DisplayNameModel>{
            "key": "item:FoodHealth6",
            "namespace": "item",
            "internalName": "FoodHealth6",
            "displayName": "Kebab Sticks",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth7", <DisplayNameModel>{
            "key": "item:FoodHealth7",
            "namespace": "item",
            "internalName": "FoodHealth7",
            "displayName": "Meat Pie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth10", <DisplayNameModel>{
            "key": "item:FoodHealth10",
            "namespace": "item",
            "internalName": "FoodHealth10",
            "displayName": "Mountain Bread",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth9", <DisplayNameModel>{
            "key": "item:FoodHealth9",
            "namespace": "item",
            "internalName": "FoodHealth9",
            "displayName": "Yeti Ham",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth11", <DisplayNameModel>{
            "key": "item:FoodHealth11",
            "namespace": "item",
            "internalName": "FoodHealth11",
            "displayName": "Sheepie Dairy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth13", <DisplayNameModel>{
            "key": "item:FoodHealth13",
            "namespace": "item",
            "internalName": "FoodHealth13",
            "displayName": "Cupcake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth12", <DisplayNameModel>{
            "key": "item:FoodHealth12",
            "namespace": "item",
            "internalName": "FoodHealth12",
            "displayName": "Spicy Space Ribs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth14", <DisplayNameModel>{
            "key": "item:FoodHealth14",
            "namespace": "item",
            "internalName": "FoodHealth14",
            "displayName": "Lemon Slice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth15", <DisplayNameModel>{
            "key": "item:FoodHealth15",
            "namespace": "item",
            "internalName": "FoodHealth15",
            "displayName": "Grilled Cheese Nomwich",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth16", <DisplayNameModel>{
            "key": "item:FoodHealth16",
            "namespace": "item",
            "internalName": "FoodHealth16",
            "displayName": "Raw Nigiri",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth17", <DisplayNameModel>{
            "key": "item:FoodHealth17",
            "namespace": "item",
            "internalName": "FoodHealth17",
            "displayName": "Dumpling",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth18", <DisplayNameModel>{
            "key": "item:FoodHealth18",
            "namespace": "item",
            "internalName": "FoodHealth18",
            "displayName": "Saltwater Taffy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth19", <DisplayNameModel>{
            "key": "item:FoodHealth19",
            "namespace": "item",
            "internalName": "FoodHealth19",
            "displayName": "Sugar Cookie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth5", <DisplayNameModel>{
            "key": "item:FoodHealth5",
            "namespace": "item",
            "internalName": "FoodHealth5",
            "displayName": "Cranberry Jam",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth8", <DisplayNameModel>{
            "key": "item:FoodHealth8",
            "namespace": "item",
            "internalName": "FoodHealth8",
            "displayName": "Crabby Cake Supreme",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodEvent8", <DisplayNameModel>{
            "key": "item:FoodEvent8",
            "namespace": "item",
            "internalName": "FoodEvent8",
            "displayName": "Milk Choco",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Meatloaf", <DisplayNameModel>{
            "key": "item:Meatloaf",
            "namespace": "item",
            "internalName": "Meatloaf",
            "displayName": "Magic Meatloaf",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotOr1", <DisplayNameModel>{
            "key": "item:FoodPotOr1",
            "namespace": "item",
            "internalName": "FoodPotOr1",
            "displayName": "Small Strength Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotOr2", <DisplayNameModel>{
            "key": "item:FoodPotOr2",
            "namespace": "item",
            "internalName": "FoodPotOr2",
            "displayName": "Average Strength Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotOr3", <DisplayNameModel>{
            "key": "item:FoodPotOr3",
            "namespace": "item",
            "internalName": "FoodPotOr3",
            "displayName": "Decent Strength Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotOr4", <DisplayNameModel>{
            "key": "item:FoodPotOr4",
            "namespace": "item",
            "internalName": "FoodPotOr4",
            "displayName": "Potent Strength Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotRe1", <DisplayNameModel>{
            "key": "item:FoodPotRe1",
            "namespace": "item",
            "internalName": "FoodPotRe1",
            "displayName": "Small Life Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotRe2", <DisplayNameModel>{
            "key": "item:FoodPotRe2",
            "namespace": "item",
            "internalName": "FoodPotRe2",
            "displayName": "Average Life Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotRe3", <DisplayNameModel>{
            "key": "item:FoodPotRe3",
            "namespace": "item",
            "internalName": "FoodPotRe3",
            "displayName": "Decent Life Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotRe4", <DisplayNameModel>{
            "key": "item:FoodPotRe4",
            "namespace": "item",
            "internalName": "FoodPotRe4",
            "displayName": "Potent Life Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotGr1", <DisplayNameModel>{
            "key": "item:FoodPotGr1",
            "namespace": "item",
            "internalName": "FoodPotGr1",
            "displayName": "Small Speed Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotGr2", <DisplayNameModel>{
            "key": "item:FoodPotGr2",
            "namespace": "item",
            "internalName": "FoodPotGr2",
            "displayName": "Average Speed Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotGr3", <DisplayNameModel>{
            "key": "item:FoodPotGr3",
            "namespace": "item",
            "internalName": "FoodPotGr3",
            "displayName": "Decent Speed Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotGr4", <DisplayNameModel>{
            "key": "item:FoodPotGr4",
            "namespace": "item",
            "internalName": "FoodPotGr4",
            "displayName": "Potent Speed Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodEvent7", <DisplayNameModel>{
            "key": "item:FoodEvent7",
            "namespace": "item",
            "internalName": "FoodEvent7",
            "displayName": "Minto Choco",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotMana1", <DisplayNameModel>{
            "key": "item:FoodPotMana1",
            "namespace": "item",
            "internalName": "FoodPotMana1",
            "displayName": "Small Mana Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotMana2", <DisplayNameModel>{
            "key": "item:FoodPotMana2",
            "namespace": "item",
            "internalName": "FoodPotMana2",
            "displayName": "Average Mana Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotMana3", <DisplayNameModel>{
            "key": "item:FoodPotMana3",
            "namespace": "item",
            "internalName": "FoodPotMana3",
            "displayName": "Decent Mana Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotMana4", <DisplayNameModel>{
            "key": "item:FoodPotMana4",
            "namespace": "item",
            "internalName": "FoodPotMana4",
            "displayName": "Potent Mana Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotYe1", <DisplayNameModel>{
            "key": "item:FoodPotYe1",
            "namespace": "item",
            "internalName": "FoodPotYe1",
            "displayName": "Small EXP Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotYe2", <DisplayNameModel>{
            "key": "item:FoodPotYe2",
            "namespace": "item",
            "internalName": "FoodPotYe2",
            "displayName": "Average EXP Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotYe3", <DisplayNameModel>{
            "key": "item:FoodPotYe3",
            "namespace": "item",
            "internalName": "FoodPotYe3",
            "displayName": "Decent EXP Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotYe4", <DisplayNameModel>{
            "key": "item:FoodPotYe4",
            "namespace": "item",
            "internalName": "FoodPotYe4",
            "displayName": "Potent EXP Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodPotYe5", <DisplayNameModel>{
            "key": "item:FoodPotYe5",
            "namespace": "item",
            "internalName": "FoodPotYe5",
            "displayName": "Quotient EXP Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodEvent6", <DisplayNameModel>{
            "key": "item:FoodEvent6",
            "namespace": "item",
            "internalName": "FoodEvent6",
            "displayName": "Lemony Choco",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Pearl3", <DisplayNameModel>{
            "key": "item:Pearl3",
            "namespace": "item",
            "internalName": "Pearl3",
            "displayName": "Shiny Pearl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodMining1", <DisplayNameModel>{
            "key": "item:FoodMining1",
            "namespace": "item",
            "internalName": "FoodMining1",
            "displayName": "Icing Ironbite",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodEvent1", <DisplayNameModel>{
            "key": "item:FoodEvent1",
            "namespace": "item",
            "internalName": "FoodEvent1",
            "displayName": "Giftybread Man",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Pearl2", <DisplayNameModel>{
            "key": "item:Pearl2",
            "namespace": "item",
            "internalName": "Pearl2",
            "displayName": "Stained Pearl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodChoppin1", <DisplayNameModel>{
            "key": "item:FoodChoppin1",
            "namespace": "item",
            "internalName": "FoodChoppin1",
            "displayName": "Saucy Logfries",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodEvent2", <DisplayNameModel>{
            "key": "item:FoodEvent2",
            "namespace": "item",
            "internalName": "FoodEvent2",
            "displayName": "Chogg Nog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodFish1", <DisplayNameModel>{
            "key": "item:FoodFish1",
            "namespace": "item",
            "internalName": "FoodFish1",
            "displayName": "Slurpin Herm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodEvent3", <DisplayNameModel>{
            "key": "item:FoodEvent3",
            "namespace": "item",
            "internalName": "FoodEvent3",
            "displayName": "Candy Canes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Pearl1", <DisplayNameModel>{
            "key": "item:Pearl1",
            "namespace": "item",
            "internalName": "Pearl1",
            "displayName": "Aqua Pearl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodCatch1", <DisplayNameModel>{
            "key": "item:FoodCatch1",
            "namespace": "item",
            "internalName": "FoodCatch1",
            "displayName": "Buttered Toasted Butter",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodEvent4", <DisplayNameModel>{
            "key": "item:FoodEvent4",
            "namespace": "item",
            "internalName": "FoodEvent4",
            "displayName": "Mistleberries",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodTrapping1", <DisplayNameModel>{
            "key": "item:FoodTrapping1",
            "namespace": "item",
            "internalName": "FoodTrapping1",
            "displayName": "Critter Numnums",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodWorship1", <DisplayNameModel>{
            "key": "item:FoodWorship1",
            "namespace": "item",
            "internalName": "FoodWorship1",
            "displayName": "Soulble Gum",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bullet", <DisplayNameModel>{
            "key": "item:Bullet",
            "namespace": "item",
            "internalName": "Bullet",
            "displayName": "Bullet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BulletB", <DisplayNameModel>{
            "key": "item:BulletB",
            "namespace": "item",
            "internalName": "BulletB",
            "displayName": "FMJ Bullet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bullet3", <DisplayNameModel>{
            "key": "item:Bullet3",
            "namespace": "item",
            "internalName": "Bullet3",
            "displayName": "Coldseeker Bullet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:MidnightCookie", <DisplayNameModel>{
            "key": "item:MidnightCookie",
            "namespace": "item",
            "internalName": "MidnightCookie",
            "displayName": "Midnight Cookie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodEvent5", <DisplayNameModel>{
            "key": "item:FoodEvent5",
            "namespace": "item",
            "internalName": "FoodEvent5",
            "displayName": "Cherry Choco",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PeanutG", <DisplayNameModel>{
            "key": "item:PeanutG",
            "namespace": "item",
            "internalName": "PeanutG",
            "displayName": "Golden Peanut",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG1", <DisplayNameModel>{
            "key": "item:FoodG1",
            "namespace": "item",
            "internalName": "FoodG1",
            "displayName": "Golden Jam",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG2", <DisplayNameModel>{
            "key": "item:FoodG2",
            "namespace": "item",
            "internalName": "FoodG2",
            "displayName": "Golden Kebabs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG3", <DisplayNameModel>{
            "key": "item:FoodG3",
            "namespace": "item",
            "internalName": "FoodG3",
            "displayName": "Golden Meat Pie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG4", <DisplayNameModel>{
            "key": "item:FoodG4",
            "namespace": "item",
            "internalName": "FoodG4",
            "displayName": "Golden Nomwich",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG5", <DisplayNameModel>{
            "key": "item:FoodG5",
            "namespace": "item",
            "internalName": "FoodG5",
            "displayName": "Golden Ham",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG6", <DisplayNameModel>{
            "key": "item:FoodG6",
            "namespace": "item",
            "internalName": "FoodG6",
            "displayName": "Golden Bread",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG7", <DisplayNameModel>{
            "key": "item:FoodG7",
            "namespace": "item",
            "internalName": "FoodG7",
            "displayName": "Golden Ribs",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG8", <DisplayNameModel>{
            "key": "item:FoodG8",
            "namespace": "item",
            "internalName": "FoodG8",
            "displayName": "Golden Cheese",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG9", <DisplayNameModel>{
            "key": "item:FoodG9",
            "namespace": "item",
            "internalName": "FoodG9",
            "displayName": "Golden Grilled Cheese Nomwich",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG10", <DisplayNameModel>{
            "key": "item:FoodG10",
            "namespace": "item",
            "internalName": "FoodG10",
            "displayName": "Golden Hampter Gummy Candy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG11", <DisplayNameModel>{
            "key": "item:FoodG11",
            "namespace": "item",
            "internalName": "FoodG11",
            "displayName": "Golden Nigiri",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG12", <DisplayNameModel>{
            "key": "item:FoodG12",
            "namespace": "item",
            "internalName": "FoodG12",
            "displayName": "Golden Dumpling",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG13", <DisplayNameModel>{
            "key": "item:FoodG13",
            "namespace": "item",
            "internalName": "FoodG13",
            "displayName": "Golden Cake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG14", <DisplayNameModel>{
            "key": "item:FoodG14",
            "namespace": "item",
            "internalName": "FoodG14",
            "displayName": "Golden Saltwater Taffy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodG15", <DisplayNameModel>{
            "key": "item:FoodG15",
            "namespace": "item",
            "internalName": "FoodG15",
            "displayName": "Golden Sugar Cookie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ButterBar", <DisplayNameModel>{
            "key": "item:ButterBar",
            "namespace": "item",
            "internalName": "ButterBar",
            "displayName": "Butter Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:rtt0", <DisplayNameModel>{
            "key": "item:rtt0",
            "namespace": "item",
            "internalName": "rtt0",
            "displayName": "Bottled Town Teleport",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ResetFrag", <DisplayNameModel>{
            "key": "item:ResetFrag",
            "namespace": "item",
            "internalName": "ResetFrag",
            "displayName": "Talent Point Reset Fragment",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ResetCompleted", <DisplayNameModel>{
            "key": "item:ResetCompleted",
            "namespace": "item",
            "internalName": "ResetCompleted",
            "displayName": "Talent Point Reset Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ResetCompletedS", <DisplayNameModel>{
            "key": "item:ResetCompletedS",
            "namespace": "item",
            "internalName": "ResetCompletedS",
            "displayName": "Star Talent Reset Potion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ClassSwap", <DisplayNameModel>{
            "key": "item:ClassSwap",
            "namespace": "item",
            "internalName": "ClassSwap",
            "displayName": "Sub Class Swap Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ClassSwapB", <DisplayNameModel>{
            "key": "item:ClassSwapB",
            "namespace": "item",
            "internalName": "ClassSwapB",
            "displayName": "Elite Class Swap Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ClassSwapC", <DisplayNameModel>{
            "key": "item:ClassSwapC",
            "namespace": "item",
            "internalName": "ClassSwapC",
            "displayName": "Complete Class Redo Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ResetBox", <DisplayNameModel>{
            "key": "item:ResetBox",
            "namespace": "item",
            "internalName": "ResetBox",
            "displayName": "Post Office Box Reseto Magnifico",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Ht", <DisplayNameModel>{
            "key": "item:Ht",
            "namespace": "item",
            "internalName": "Ht",
            "displayName": "Hat Premiumifier",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StonePremRestore", <DisplayNameModel>{
            "key": "item:StonePremRestore",
            "namespace": "item",
            "internalName": "StonePremRestore",
            "displayName": "Premium Stone Refunder",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StonePremStatswap", <DisplayNameModel>{
            "key": "item:StonePremStatswap",
            "namespace": "item",
            "internalName": "StonePremStatswap",
            "displayName": "Premium Bonus Swapper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ExpBalloon1", <DisplayNameModel>{
            "key": "item:ExpBalloon1",
            "namespace": "item",
            "internalName": "ExpBalloon1",
            "displayName": "Small Experience Balloon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ExpBalloon2", <DisplayNameModel>{
            "key": "item:ExpBalloon2",
            "namespace": "item",
            "internalName": "ExpBalloon2",
            "displayName": "Medium Experience Balloon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ExpBalloon3", <DisplayNameModel>{
            "key": "item:ExpBalloon3",
            "namespace": "item",
            "internalName": "ExpBalloon3",
            "displayName": "Large Experience Balloon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:JobApplication", <DisplayNameModel>{
            "key": "item:JobApplication",
            "namespace": "item",
            "internalName": "JobApplication",
            "displayName": "Job Application",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingHammerChisel", <DisplayNameModel>{
            "key": "item:SmithingHammerChisel",
            "namespace": "item",
            "internalName": "SmithingHammerChisel",
            "displayName": "Sculpting Tools",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingHammerChisel2", <DisplayNameModel>{
            "key": "item:SmithingHammerChisel2",
            "namespace": "item",
            "internalName": "SmithingHammerChisel2",
            "displayName": "Guilding Tools",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingHammerChisel3", <DisplayNameModel>{
            "key": "item:SmithingHammerChisel3",
            "namespace": "item",
            "internalName": "SmithingHammerChisel3",
            "displayName": "Onyx Tools",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingHammerChisel4", <DisplayNameModel>{
            "key": "item:SmithingHammerChisel4",
            "namespace": "item",
            "internalName": "SmithingHammerChisel4",
            "displayName": "Zenith Tools",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BobJoePickle", <DisplayNameModel>{
            "key": "item:BobJoePickle",
            "namespace": "item",
            "internalName": "BobJoePickle",
            "displayName": "BobJoePickle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BallJoePickle", <DisplayNameModel>{
            "key": "item:BallJoePickle",
            "namespace": "item",
            "internalName": "BallJoePickle",
            "displayName": "BallJoePickle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:BoneJoePickle", <DisplayNameModel>{
            "key": "item:BoneJoePickle",
            "namespace": "item",
            "internalName": "BoneJoePickle",
            "displayName": "BoneJoePickle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest1", <DisplayNameModel>{
            "key": "item:Quest1",
            "namespace": "item",
            "internalName": "Quest1",
            "displayName": "Mining Certificate",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Crystal1", <DisplayNameModel>{
            "key": "item:Crystal1",
            "namespace": "item",
            "internalName": "Crystal1",
            "displayName": "Desert Topaz",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Crystal2", <DisplayNameModel>{
            "key": "item:Crystal2",
            "namespace": "item",
            "internalName": "Crystal2",
            "displayName": "Glacier Quartz",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Crystal3", <DisplayNameModel>{
            "key": "item:Crystal3",
            "namespace": "item",
            "internalName": "Crystal3",
            "displayName": "Galaxial Amethyst",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Crystal4", <DisplayNameModel>{
            "key": "item:Crystal4",
            "namespace": "item",
            "internalName": "Crystal4",
            "displayName": "Magma Geode",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Crystal5", <DisplayNameModel>{
            "key": "item:Crystal5",
            "namespace": "item",
            "internalName": "Crystal5",
            "displayName": "Spirit Diamond",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Crystal6", <DisplayNameModel>{
            "key": "item:Crystal6",
            "namespace": "item",
            "internalName": "Crystal6",
            "displayName": "Gem to W7",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PeanutS", <DisplayNameModel>{
            "key": "item:PeanutS",
            "namespace": "item",
            "internalName": "PeanutS",
            "displayName": "Stone Peanut",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest3", <DisplayNameModel>{
            "key": "item:Quest3",
            "namespace": "item",
            "internalName": "Quest3",
            "displayName": "Ketchup Bottle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest4", <DisplayNameModel>{
            "key": "item:Quest4",
            "namespace": "item",
            "internalName": "Quest4",
            "displayName": "Mustard Bottle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Mayo", <DisplayNameModel>{
            "key": "item:Mayo",
            "namespace": "item",
            "internalName": "Mayo",
            "displayName": "Mayonnaise Bottle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trash", <DisplayNameModel>{
            "key": "item:Trash",
            "namespace": "item",
            "internalName": "Trash",
            "displayName": "Broken Weapon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trash2", <DisplayNameModel>{
            "key": "item:Trash2",
            "namespace": "item",
            "internalName": "Trash2",
            "displayName": "Dried Paint Blob",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trash3", <DisplayNameModel>{
            "key": "item:Trash3",
            "namespace": "item",
            "internalName": "Trash3",
            "displayName": "Engraved Bullet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest5", <DisplayNameModel>{
            "key": "item:Quest5",
            "namespace": "item",
            "internalName": "Quest5",
            "displayName": "Class Certificate",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest6", <DisplayNameModel>{
            "key": "item:Quest6",
            "namespace": "item",
            "internalName": "Quest6",
            "displayName": "Scouting Report",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest7", <DisplayNameModel>{
            "key": "item:Quest7",
            "namespace": "item",
            "internalName": "Quest7",
            "displayName": "Strange Rock",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest8", <DisplayNameModel>{
            "key": "item:Quest8",
            "namespace": "item",
            "internalName": "Quest8",
            "displayName": "Filler bc I messed up",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest10", <DisplayNameModel>{
            "key": "item:Quest10",
            "namespace": "item",
            "internalName": "Quest10",
            "displayName": "Green Tea",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest11", <DisplayNameModel>{
            "key": "item:Quest11",
            "namespace": "item",
            "internalName": "Quest11",
            "displayName": "Forest Villas Flyer Thingy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest12", <DisplayNameModel>{
            "key": "item:Quest12",
            "namespace": "item",
            "internalName": "Quest12",
            "displayName": "Wood Board Bone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest13", <DisplayNameModel>{
            "key": "item:Quest13",
            "namespace": "item",
            "internalName": "Quest13",
            "displayName": "Empty Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GoldricP2", <DisplayNameModel>{
            "key": "item:GoldricP2",
            "namespace": "item",
            "internalName": "GoldricP2",
            "displayName": "Triumphant Treason",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GoldricP3", <DisplayNameModel>{
            "key": "item:GoldricP3",
            "namespace": "item",
            "internalName": "GoldricP3",
            "displayName": "Claiming Cashe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest30", <DisplayNameModel>{
            "key": "item:Quest30",
            "namespace": "item",
            "internalName": "Quest30",
            "displayName": "Giftmas Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest31", <DisplayNameModel>{
            "key": "item:Quest31",
            "namespace": "item",
            "internalName": "Quest31",
            "displayName": "Gem Note",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Cutter", <DisplayNameModel>{
            "key": "item:Cutter",
            "namespace": "item",
            "internalName": "Cutter",
            "displayName": "Bolt Cutters",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest32", <DisplayNameModel>{
            "key": "item:Quest32",
            "namespace": "item",
            "internalName": "Quest32",
            "displayName": "Monster Rating",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest33", <DisplayNameModel>{
            "key": "item:Quest33",
            "namespace": "item",
            "internalName": "Quest33",
            "displayName": "Player Rating With Letter P",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest34", <DisplayNameModel>{
            "key": "item:Quest34",
            "namespace": "item",
            "internalName": "Quest34",
            "displayName": "Player Rating With Letter S",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest35", <DisplayNameModel>{
            "key": "item:Quest35",
            "namespace": "item",
            "internalName": "Quest35",
            "displayName": "Googley Eyes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest36", <DisplayNameModel>{
            "key": "item:Quest36",
            "namespace": "item",
            "internalName": "Quest36",
            "displayName": "Dootjat Eye",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest37", <DisplayNameModel>{
            "key": "item:Quest37",
            "namespace": "item",
            "internalName": "Quest37",
            "displayName": "Silver Antique",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest38", <DisplayNameModel>{
            "key": "item:Quest38",
            "namespace": "item",
            "internalName": "Quest38",
            "displayName": "Guild Giftbox",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest39", <DisplayNameModel>{
            "key": "item:Quest39",
            "namespace": "item",
            "internalName": "Quest39",
            "displayName": "Lovey Dovey Letter",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest40", <DisplayNameModel>{
            "key": "item:Quest40",
            "namespace": "item",
            "internalName": "Quest40",
            "displayName": "Choco Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest41", <DisplayNameModel>{
            "key": "item:Quest41",
            "namespace": "item",
            "internalName": "Quest41",
            "displayName": "Flowies",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest42", <DisplayNameModel>{
            "key": "item:Quest42",
            "namespace": "item",
            "internalName": "Quest42",
            "displayName": "Egg Capsule",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest43", <DisplayNameModel>{
            "key": "item:Quest43",
            "namespace": "item",
            "internalName": "Quest43",
            "displayName": "Gummy Bunny",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest44", <DisplayNameModel>{
            "key": "item:Quest44",
            "namespace": "item",
            "internalName": "Quest44",
            "displayName": "Goldegg Capsule",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest45", <DisplayNameModel>{
            "key": "item:Quest45",
            "namespace": "item",
            "internalName": "Quest45",
            "displayName": "Sesame Seed",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest46", <DisplayNameModel>{
            "key": "item:Quest46",
            "namespace": "item",
            "internalName": "Quest46",
            "displayName": "The Bobber Challenge Scroll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest47", <DisplayNameModel>{
            "key": "item:Quest47",
            "namespace": "item",
            "internalName": "Quest47",
            "displayName": "Elderly Peanut",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest48", <DisplayNameModel>{
            "key": "item:Quest48",
            "namespace": "item",
            "internalName": "Quest48",
            "displayName": "Pete the Peanut",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest49", <DisplayNameModel>{
            "key": "item:Quest49",
            "namespace": "item",
            "internalName": "Quest49",
            "displayName": "Summer Cooler",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest50", <DisplayNameModel>{
            "key": "item:Quest50",
            "namespace": "item",
            "internalName": "Quest50",
            "displayName": "Beach Oyster",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest88", <DisplayNameModel>{
            "key": "item:Quest88",
            "namespace": "item",
            "internalName": "Quest88",
            "displayName": "Golden Oyster",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest51", <DisplayNameModel>{
            "key": "item:Quest51",
            "namespace": "item",
            "internalName": "Quest51",
            "displayName": "Skull Coin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest52", <DisplayNameModel>{
            "key": "item:Quest52",
            "namespace": "item",
            "internalName": "Quest52",
            "displayName": "Coin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PalmTreeD", <DisplayNameModel>{
            "key": "item:PalmTreeD",
            "namespace": "item",
            "internalName": "PalmTreeD",
            "displayName": "Palm Tree Log",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Pearl4", <DisplayNameModel>{
            "key": "item:Pearl4",
            "namespace": "item",
            "internalName": "Pearl4",
            "displayName": "Black Pearl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Pearl5", <DisplayNameModel>{
            "key": "item:Pearl5",
            "namespace": "item",
            "internalName": "Pearl5",
            "displayName": "Holy Pearl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Pearl6", <DisplayNameModel>{
            "key": "item:Pearl6",
            "namespace": "item",
            "internalName": "Pearl6",
            "displayName": "Divinity Pearl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest53", <DisplayNameModel>{
            "key": "item:Quest53",
            "namespace": "item",
            "internalName": "Quest53",
            "displayName": "Meat Cube",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest54", <DisplayNameModel>{
            "key": "item:Quest54",
            "namespace": "item",
            "internalName": "Quest54",
            "displayName": "Sand Pile",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest55", <DisplayNameModel>{
            "key": "item:Quest55",
            "namespace": "item",
            "internalName": "Quest55",
            "displayName": "Buried Treasure",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest56", <DisplayNameModel>{
            "key": "item:Quest56",
            "namespace": "item",
            "internalName": "Quest56",
            "displayName": "Dootophone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest57", <DisplayNameModel>{
            "key": "item:Quest57",
            "namespace": "item",
            "internalName": "Quest57",
            "displayName": "Damaged Cog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest58", <DisplayNameModel>{
            "key": "item:Quest58",
            "namespace": "item",
            "internalName": "Quest58",
            "displayName": "Refurbished Cog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest59", <DisplayNameModel>{
            "key": "item:Quest59",
            "namespace": "item",
            "internalName": "Quest59",
            "displayName": "Shuvelle's Vote",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest60", <DisplayNameModel>{
            "key": "item:Quest60",
            "namespace": "item",
            "internalName": "Quest60",
            "displayName": "Yondergreens Vote",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest61", <DisplayNameModel>{
            "key": "item:Quest61",
            "namespace": "item",
            "internalName": "Quest61",
            "displayName": "Bill Brr's Vote",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest62", <DisplayNameModel>{
            "key": "item:Quest62",
            "namespace": "item",
            "internalName": "Quest62",
            "displayName": "Signed Contract",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest63", <DisplayNameModel>{
            "key": "item:Quest63",
            "namespace": "item",
            "internalName": "Quest63",
            "displayName": "Shovel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest64", <DisplayNameModel>{
            "key": "item:Quest64",
            "namespace": "item",
            "internalName": "Quest64",
            "displayName": "2021 Giftmas Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest65", <DisplayNameModel>{
            "key": "item:Quest65",
            "namespace": "item",
            "internalName": "Quest65",
            "displayName": "Pile of Processor Chips",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest66", <DisplayNameModel>{
            "key": "item:Quest66",
            "namespace": "item",
            "internalName": "Quest66",
            "displayName": "Strung Jewels",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest67", <DisplayNameModel>{
            "key": "item:Quest67",
            "namespace": "item",
            "internalName": "Quest67",
            "displayName": "Bottled World Town Teleport",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Whetstone", <DisplayNameModel>{
            "key": "item:Whetstone",
            "namespace": "item",
            "internalName": "Whetstone",
            "displayName": "Anvil Reset Whetstone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest68", <DisplayNameModel>{
            "key": "item:Quest68",
            "namespace": "item",
            "internalName": "Quest68",
            "displayName": "Bucket of Slush",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest69", <DisplayNameModel>{
            "key": "item:Quest69",
            "namespace": "item",
            "internalName": "Quest69",
            "displayName": "Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest70", <DisplayNameModel>{
            "key": "item:Quest70",
            "namespace": "item",
            "internalName": "Quest70",
            "displayName": "Phone Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest71", <DisplayNameModel>{
            "key": "item:Quest71",
            "namespace": "item",
            "internalName": "Quest71",
            "displayName": "Gem Envelope",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest72", <DisplayNameModel>{
            "key": "item:Quest72",
            "namespace": "item",
            "internalName": "Quest72",
            "displayName": "Bottled Wind",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest73", <DisplayNameModel>{
            "key": "item:Quest73",
            "namespace": "item",
            "internalName": "Quest73",
            "displayName": "Gaming Fertilizer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest74", <DisplayNameModel>{
            "key": "item:Quest74",
            "namespace": "item",
            "internalName": "Quest74",
            "displayName": "Rift Tear",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest75", <DisplayNameModel>{
            "key": "item:Quest75",
            "namespace": "item",
            "internalName": "Quest75",
            "displayName": "Spring Baggie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest76", <DisplayNameModel>{
            "key": "item:Quest76",
            "namespace": "item",
            "internalName": "Quest76",
            "displayName": "Silver Pocketwatch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest77", <DisplayNameModel>{
            "key": "item:Quest77",
            "namespace": "item",
            "internalName": "Quest77",
            "displayName": "Gold Pocketwatch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest78", <DisplayNameModel>{
            "key": "item:Quest78",
            "namespace": "item",
            "internalName": "Quest78",
            "displayName": "Equinox Mirror",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest79", <DisplayNameModel>{
            "key": "item:Quest79",
            "namespace": "item",
            "internalName": "Quest79",
            "displayName": "Halloween Treat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest80", <DisplayNameModel>{
            "key": "item:Quest80",
            "namespace": "item",
            "internalName": "Quest80",
            "displayName": "Crop Transfer Ticket",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest81", <DisplayNameModel>{
            "key": "item:Quest81",
            "namespace": "item",
            "internalName": "Quest81",
            "displayName": "Compost Bag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest82", <DisplayNameModel>{
            "key": "item:Quest82",
            "namespace": "item",
            "internalName": "Quest82",
            "displayName": "Summoner Stone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest83", <DisplayNameModel>{
            "key": "item:Quest83",
            "namespace": "item",
            "internalName": "Quest83",
            "displayName": "Blue Tome Pages",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest84", <DisplayNameModel>{
            "key": "item:Quest84",
            "namespace": "item",
            "internalName": "Quest84",
            "displayName": "Red Tome Pages",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest85", <DisplayNameModel>{
            "key": "item:Quest85",
            "namespace": "item",
            "internalName": "Quest85",
            "displayName": "Anniversary Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest86", <DisplayNameModel>{
            "key": "item:Quest86",
            "namespace": "item",
            "internalName": "Quest86",
            "displayName": "Basketball",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest87", <DisplayNameModel>{
            "key": "item:Quest87",
            "namespace": "item",
            "internalName": "Quest87",
            "displayName": "Secret Map",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest89", <DisplayNameModel>{
            "key": "item:Quest89",
            "namespace": "item",
            "internalName": "Quest89",
            "displayName": "Event Point",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest90", <DisplayNameModel>{
            "key": "item:Quest90",
            "namespace": "item",
            "internalName": "Quest90",
            "displayName": "Blinding Lantern",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest91", <DisplayNameModel>{
            "key": "item:Quest91",
            "namespace": "item",
            "internalName": "Quest91",
            "displayName": "Golden Gift",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest92", <DisplayNameModel>{
            "key": "item:Quest92",
            "namespace": "item",
            "internalName": "Quest92",
            "displayName": "Giftmas Present",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest93", <DisplayNameModel>{
            "key": "item:Quest93",
            "namespace": "item",
            "internalName": "Quest93",
            "displayName": "Worship Floppy Disc",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest94", <DisplayNameModel>{
            "key": "item:Quest94",
            "namespace": "item",
            "internalName": "Quest94",
            "displayName": "Temple Torch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest95", <DisplayNameModel>{
            "key": "item:Quest95",
            "namespace": "item",
            "internalName": "Quest95",
            "displayName": "Winter Candle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest111", <DisplayNameModel>{
            "key": "item:Quest111",
            "namespace": "item",
            "internalName": "Quest111",
            "displayName": "Lucky Candle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest96", <DisplayNameModel>{
            "key": "item:Quest96",
            "namespace": "item",
            "internalName": "Quest96",
            "displayName": "Aethermoon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest97", <DisplayNameModel>{
            "key": "item:Quest97",
            "namespace": "item",
            "internalName": "Quest97",
            "displayName": "Charred Bone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest98", <DisplayNameModel>{
            "key": "item:Quest98",
            "namespace": "item",
            "internalName": "Quest98",
            "displayName": "Charred Fragment",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest99", <DisplayNameModel>{
            "key": "item:Quest99",
            "namespace": "item",
            "internalName": "Quest99",
            "displayName": "Prisma Bubble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest100", <DisplayNameModel>{
            "key": "item:Quest100",
            "namespace": "item",
            "internalName": "Quest100",
            "displayName": "Aether Fragment",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest101", <DisplayNameModel>{
            "key": "item:Quest101",
            "namespace": "item",
            "internalName": "Quest101",
            "displayName": "Arcane Rock",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest102", <DisplayNameModel>{
            "key": "item:Quest102",
            "namespace": "item",
            "internalName": "Quest102",
            "displayName": "Spirit Offering",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CaveGoldPiece", <DisplayNameModel>{
            "key": "item:CaveGoldPiece",
            "namespace": "item",
            "internalName": "CaveGoldPiece",
            "displayName": "Strange Gold Piece",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest103", <DisplayNameModel>{
            "key": "item:Quest103",
            "namespace": "item",
            "internalName": "Quest103",
            "displayName": "Fishbowl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest104", <DisplayNameModel>{
            "key": "item:Quest104",
            "namespace": "item",
            "internalName": "Quest104",
            "displayName": "Darts",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest105", <DisplayNameModel>{
            "key": "item:Quest105",
            "namespace": "item",
            "internalName": "Quest105",
            "displayName": "Unstable Reliquarium",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest106", <DisplayNameModel>{
            "key": "item:Quest106",
            "namespace": "item",
            "internalName": "Quest106",
            "displayName": "Urie's Special Childhood Rock",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest107", <DisplayNameModel>{
            "key": "item:Quest107",
            "namespace": "item",
            "internalName": "Quest107",
            "displayName": "Arcane Fragment",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest108", <DisplayNameModel>{
            "key": "item:Quest108",
            "namespace": "item",
            "internalName": "Quest108",
            "displayName": "Stamina Battery",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest109", <DisplayNameModel>{
            "key": "item:Quest109",
            "namespace": "item",
            "internalName": "Quest109",
            "displayName": "Cropfall Basket",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest110", <DisplayNameModel>{
            "key": "item:Quest110",
            "namespace": "item",
            "internalName": "Quest110",
            "displayName": "Zenith Cluster",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest113", <DisplayNameModel>{
            "key": "item:Quest113",
            "namespace": "item",
            "internalName": "Quest113",
            "displayName": "Giftmas Gift",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest114", <DisplayNameModel>{
            "key": "item:Quest114",
            "namespace": "item",
            "internalName": "Quest114",
            "displayName": "Glimmerwick Candle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest115", <DisplayNameModel>{
            "key": "item:Quest115",
            "namespace": "item",
            "internalName": "Quest115",
            "displayName": "Half Finished Research Papers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest117", <DisplayNameModel>{
            "key": "item:Quest117",
            "namespace": "item",
            "internalName": "Quest117",
            "displayName": "Edible Coin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest119", <DisplayNameModel>{
            "key": "item:Quest119",
            "namespace": "item",
            "internalName": "Quest119",
            "displayName": "Pet Bonus Token",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest120", <DisplayNameModel>{
            "key": "item:Quest120",
            "namespace": "item",
            "internalName": "Quest120",
            "displayName": "Skeleton Key",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Orblet", <DisplayNameModel>{
            "key": "item:Orblet",
            "namespace": "item",
            "internalName": "Orblet",
            "displayName": "Orblet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:CKsing", <DisplayNameModel>{
            "key": "item:CKsing",
            "namespace": "item",
            "internalName": "CKsing",
            "displayName": "Singularity Spiral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSmithingTabs2", <DisplayNameModel>{
            "key": "item:EquipmentSmithingTabs2",
            "namespace": "item",
            "internalName": "EquipmentSmithingTabs2",
            "displayName": "Anvil Tab 2",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSmithingTabs3", <DisplayNameModel>{
            "key": "item:EquipmentSmithingTabs3",
            "namespace": "item",
            "internalName": "EquipmentSmithingTabs3",
            "displayName": "Anvil Tab 3",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSmithingTabs4", <DisplayNameModel>{
            "key": "item:EquipmentSmithingTabs4",
            "namespace": "item",
            "internalName": "EquipmentSmithingTabs4",
            "displayName": "Anvil Tab 4",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSmithingTabs5", <DisplayNameModel>{
            "key": "item:EquipmentSmithingTabs5",
            "namespace": "item",
            "internalName": "EquipmentSmithingTabs5",
            "displayName": "Anvil Tab 5",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSmithingTabs6", <DisplayNameModel>{
            "key": "item:EquipmentSmithingTabs6",
            "namespace": "item",
            "internalName": "EquipmentSmithingTabs6",
            "displayName": "Anvil Tab 6",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSmithingTabs7", <DisplayNameModel>{
            "key": "item:EquipmentSmithingTabs7",
            "namespace": "item",
            "internalName": "EquipmentSmithingTabs7",
            "displayName": "Anvil Tab 7",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentSmithingTabs8", <DisplayNameModel>{
            "key": "item:EquipmentSmithingTabs8",
            "namespace": "item",
            "internalName": "EquipmentSmithingTabs8",
            "displayName": "Anvil Tab 8",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues1", <DisplayNameModel>{
            "key": "item:EquipmentStatues1",
            "namespace": "item",
            "internalName": "EquipmentStatues1",
            "displayName": "Power Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues2", <DisplayNameModel>{
            "key": "item:EquipmentStatues2",
            "namespace": "item",
            "internalName": "EquipmentStatues2",
            "displayName": "Speed Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues3", <DisplayNameModel>{
            "key": "item:EquipmentStatues3",
            "namespace": "item",
            "internalName": "EquipmentStatues3",
            "displayName": "Mining Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues4", <DisplayNameModel>{
            "key": "item:EquipmentStatues4",
            "namespace": "item",
            "internalName": "EquipmentStatues4",
            "displayName": "Feasty Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues5", <DisplayNameModel>{
            "key": "item:EquipmentStatues5",
            "namespace": "item",
            "internalName": "EquipmentStatues5",
            "displayName": "Health Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues6", <DisplayNameModel>{
            "key": "item:EquipmentStatues6",
            "namespace": "item",
            "internalName": "EquipmentStatues6",
            "displayName": "Kachow Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues7", <DisplayNameModel>{
            "key": "item:EquipmentStatues7",
            "namespace": "item",
            "internalName": "EquipmentStatues7",
            "displayName": "Lumberbob Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues8", <DisplayNameModel>{
            "key": "item:EquipmentStatues8",
            "namespace": "item",
            "internalName": "EquipmentStatues8",
            "displayName": "Thicc Skin Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues9", <DisplayNameModel>{
            "key": "item:EquipmentStatues9",
            "namespace": "item",
            "internalName": "EquipmentStatues9",
            "displayName": "Oceanman Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues10", <DisplayNameModel>{
            "key": "item:EquipmentStatues10",
            "namespace": "item",
            "internalName": "EquipmentStatues10",
            "displayName": "Ol Reliable Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues11", <DisplayNameModel>{
            "key": "item:EquipmentStatues11",
            "namespace": "item",
            "internalName": "EquipmentStatues11",
            "displayName": "Exp Book Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues12", <DisplayNameModel>{
            "key": "item:EquipmentStatues12",
            "namespace": "item",
            "internalName": "EquipmentStatues12",
            "displayName": "Anvil Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues13", <DisplayNameModel>{
            "key": "item:EquipmentStatues13",
            "namespace": "item",
            "internalName": "EquipmentStatues13",
            "displayName": "Cauldron Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues14", <DisplayNameModel>{
            "key": "item:EquipmentStatues14",
            "namespace": "item",
            "internalName": "EquipmentStatues14",
            "displayName": "Beholder Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues15", <DisplayNameModel>{
            "key": "item:EquipmentStatues15",
            "namespace": "item",
            "internalName": "EquipmentStatues15",
            "displayName": "Bullseye Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues16", <DisplayNameModel>{
            "key": "item:EquipmentStatues16",
            "namespace": "item",
            "internalName": "EquipmentStatues16",
            "displayName": "Box Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues17", <DisplayNameModel>{
            "key": "item:EquipmentStatues17",
            "namespace": "item",
            "internalName": "EquipmentStatues17",
            "displayName": "Twosoul Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues18", <DisplayNameModel>{
            "key": "item:EquipmentStatues18",
            "namespace": "item",
            "internalName": "EquipmentStatues18",
            "displayName": "EhExPee Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues19", <DisplayNameModel>{
            "key": "item:EquipmentStatues19",
            "namespace": "item",
            "internalName": "EquipmentStatues19",
            "displayName": "Seesaw Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues20", <DisplayNameModel>{
            "key": "item:EquipmentStatues20",
            "namespace": "item",
            "internalName": "EquipmentStatues20",
            "displayName": "Pecunia Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues21", <DisplayNameModel>{
            "key": "item:EquipmentStatues21",
            "namespace": "item",
            "internalName": "EquipmentStatues21",
            "displayName": "Mutton Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues22", <DisplayNameModel>{
            "key": "item:EquipmentStatues22",
            "namespace": "item",
            "internalName": "EquipmentStatues22",
            "displayName": "Egg Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues23", <DisplayNameModel>{
            "key": "item:EquipmentStatues23",
            "namespace": "item",
            "internalName": "EquipmentStatues23",
            "displayName": "Battleaxe Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues24", <DisplayNameModel>{
            "key": "item:EquipmentStatues24",
            "namespace": "item",
            "internalName": "EquipmentStatues24",
            "displayName": "Spiral Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues25", <DisplayNameModel>{
            "key": "item:EquipmentStatues25",
            "namespace": "item",
            "internalName": "EquipmentStatues25",
            "displayName": "Boat Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues26", <DisplayNameModel>{
            "key": "item:EquipmentStatues26",
            "namespace": "item",
            "internalName": "EquipmentStatues26",
            "displayName": "Compost Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues27", <DisplayNameModel>{
            "key": "item:EquipmentStatues27",
            "namespace": "item",
            "internalName": "EquipmentStatues27",
            "displayName": "Stealth Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues28", <DisplayNameModel>{
            "key": "item:EquipmentStatues28",
            "namespace": "item",
            "internalName": "EquipmentStatues28",
            "displayName": "Essence Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues29", <DisplayNameModel>{
            "key": "item:EquipmentStatues29",
            "namespace": "item",
            "internalName": "EquipmentStatues29",
            "displayName": "Villager Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues30", <DisplayNameModel>{
            "key": "item:EquipmentStatues30",
            "namespace": "item",
            "internalName": "EquipmentStatues30",
            "displayName": "Dragon Warrior Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues31", <DisplayNameModel>{
            "key": "item:EquipmentStatues31",
            "namespace": "item",
            "internalName": "EquipmentStatues31",
            "displayName": "Spelunky Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentStatues32", <DisplayNameModel>{
            "key": "item:EquipmentStatues32",
            "namespace": "item",
            "internalName": "EquipmentStatues32",
            "displayName": "Reef Coral Statue",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingRecipes1", <DisplayNameModel>{
            "key": "item:SmithingRecipes1",
            "namespace": "item",
            "internalName": "SmithingRecipes1",
            "displayName": "Beginner Recipe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingRecipes2", <DisplayNameModel>{
            "key": "item:SmithingRecipes2",
            "namespace": "item",
            "internalName": "SmithingRecipes2",
            "displayName": "Novice Recipe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingRecipes3", <DisplayNameModel>{
            "key": "item:SmithingRecipes3",
            "namespace": "item",
            "internalName": "SmithingRecipes3",
            "displayName": "Apprentice Recipe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingRecipes4", <DisplayNameModel>{
            "key": "item:SmithingRecipes4",
            "namespace": "item",
            "internalName": "SmithingRecipes4",
            "displayName": "Journeyman Recipe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingRecipes5", <DisplayNameModel>{
            "key": "item:SmithingRecipes5",
            "namespace": "item",
            "internalName": "SmithingRecipes5",
            "displayName": "Adept Recipe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingRecipes6", <DisplayNameModel>{
            "key": "item:SmithingRecipes6",
            "namespace": "item",
            "internalName": "SmithingRecipes6",
            "displayName": "Master Recipe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:SmithingRecipes7", <DisplayNameModel>{
            "key": "item:SmithingRecipes7",
            "namespace": "item",
            "internalName": "SmithingRecipes7",
            "displayName": "Virtuoso Recipe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentBook1", <DisplayNameModel>{
            "key": "item:TalentBook1",
            "namespace": "item",
            "internalName": "TalentBook1",
            "displayName": "Special Talent Book",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentBook2", <DisplayNameModel>{
            "key": "item:TalentBook2",
            "namespace": "item",
            "internalName": "TalentBook2",
            "displayName": "Beginner Talent Book",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentBook3", <DisplayNameModel>{
            "key": "item:TalentBook3",
            "namespace": "item",
            "internalName": "TalentBook3",
            "displayName": "Warrior Talent Book",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentBook4", <DisplayNameModel>{
            "key": "item:TalentBook4",
            "namespace": "item",
            "internalName": "TalentBook4",
            "displayName": "Archer Talent Book",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TalentBook5", <DisplayNameModel>{
            "key": "item:TalentBook5",
            "namespace": "item",
            "internalName": "TalentBook5",
            "displayName": "Wizard Talent Book",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ExpSmith1", <DisplayNameModel>{
            "key": "item:ExpSmith1",
            "namespace": "item",
            "internalName": "ExpSmith1",
            "displayName": "Smithing Exp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PureWater", <DisplayNameModel>{
            "key": "item:PureWater",
            "namespace": "item",
            "internalName": "PureWater",
            "displayName": "Distilled Water",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:PureWater2", <DisplayNameModel>{
            "key": "item:PureWater2",
            "namespace": "item",
            "internalName": "PureWater2",
            "displayName": "Dense Water",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Island0", <DisplayNameModel>{
            "key": "item:Island0",
            "namespace": "item",
            "internalName": "Island0",
            "displayName": "Garbage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Island1", <DisplayNameModel>{
            "key": "item:Island1",
            "namespace": "item",
            "internalName": "Island1",
            "displayName": "Bottle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ClamPearl0", <DisplayNameModel>{
            "key": "item:ClamPearl0",
            "namespace": "item",
            "internalName": "ClamPearl0",
            "displayName": "Clam Pearl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ClamPearl1", <DisplayNameModel>{
            "key": "item:ClamPearl1",
            "namespace": "item",
            "internalName": "ClamPearl1",
            "displayName": "Pure Pearl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Coral1", <DisplayNameModel>{
            "key": "item:Coral1",
            "namespace": "item",
            "internalName": "Coral1",
            "displayName": "Vibrant Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Coral2", <DisplayNameModel>{
            "key": "item:Coral2",
            "namespace": "item",
            "internalName": "Coral2",
            "displayName": "Glowing Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Coral3", <DisplayNameModel>{
            "key": "item:Coral3",
            "namespace": "item",
            "internalName": "Coral3",
            "displayName": "Char Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Coral4", <DisplayNameModel>{
            "key": "item:Coral4",
            "namespace": "item",
            "internalName": "Coral4",
            "displayName": "Neon Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Coral5", <DisplayNameModel>{
            "key": "item:Coral5",
            "namespace": "item",
            "internalName": "Coral5",
            "displayName": "Aegean Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Coral6", <DisplayNameModel>{
            "key": "item:Coral6",
            "namespace": "item",
            "internalName": "Coral6",
            "displayName": "Gilded Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Coral7", <DisplayNameModel>{
            "key": "item:Coral7",
            "namespace": "item",
            "internalName": "Coral7",
            "displayName": "Twisted Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Coral8", <DisplayNameModel>{
            "key": "item:Coral8",
            "namespace": "item",
            "internalName": "Coral8",
            "displayName": "Eternal Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bone0", <DisplayNameModel>{
            "key": "item:Bone0",
            "namespace": "item",
            "internalName": "Bone0",
            "displayName": "Femur",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bone1", <DisplayNameModel>{
            "key": "item:Bone1",
            "namespace": "item",
            "internalName": "Bone1",
            "displayName": "Ribcage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bone2", <DisplayNameModel>{
            "key": "item:Bone2",
            "namespace": "item",
            "internalName": "Bone2",
            "displayName": "Cranium",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Bone3", <DisplayNameModel>{
            "key": "item:Bone3",
            "namespace": "item",
            "internalName": "Bone3",
            "displayName": "Bovinae",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Dust0", <DisplayNameModel>{
            "key": "item:Dust0",
            "namespace": "item",
            "internalName": "Dust0",
            "displayName": "Stardust",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Dust1", <DisplayNameModel>{
            "key": "item:Dust1",
            "namespace": "item",
            "internalName": "Dust1",
            "displayName": "Moondust",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Dust2", <DisplayNameModel>{
            "key": "item:Dust2",
            "namespace": "item",
            "internalName": "Dust2",
            "displayName": "Solardust",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Dust3", <DisplayNameModel>{
            "key": "item:Dust3",
            "namespace": "item",
            "internalName": "Dust3",
            "displayName": "Cooldust",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Dust4", <DisplayNameModel>{
            "key": "item:Dust4",
            "namespace": "item",
            "internalName": "Dust4",
            "displayName": "Novadust",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:WWcoin", <DisplayNameModel>{
            "key": "item:WWcoin",
            "namespace": "item",
            "internalName": "WWcoin",
            "displayName": "Medallion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:ArcBallOmega", <DisplayNameModel>{
            "key": "item:ArcBallOmega",
            "namespace": "item",
            "internalName": "ArcBallOmega",
            "displayName": "Omega Arcade Ball",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest121", <DisplayNameModel>{
            "key": "item:Quest121",
            "namespace": "item",
            "internalName": "Quest121",
            "displayName": "Crystal Skull",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tach0", <DisplayNameModel>{
            "key": "item:Tach0",
            "namespace": "item",
            "internalName": "Tach0",
            "displayName": "Singulon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tach1", <DisplayNameModel>{
            "key": "item:Tach1",
            "namespace": "item",
            "internalName": "Tach1",
            "displayName": "Doubulon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tach2", <DisplayNameModel>{
            "key": "item:Tach2",
            "namespace": "item",
            "internalName": "Tach2",
            "displayName": "Verdon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tach3", <DisplayNameModel>{
            "key": "item:Tach3",
            "namespace": "item",
            "internalName": "Tach3",
            "displayName": "Bludon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tach4", <DisplayNameModel>{
            "key": "item:Tach4",
            "namespace": "item",
            "internalName": "Tach4",
            "displayName": "Massivon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Tach5", <DisplayNameModel>{
            "key": "item:Tach5",
            "namespace": "item",
            "internalName": "Tach5",
            "displayName": "Aurion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth1d", <DisplayNameModel>{
            "key": "item:FoodHealth1d",
            "namespace": "item",
            "internalName": "FoodHealth1d",
            "displayName": "Nomwich",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth2d", <DisplayNameModel>{
            "key": "item:FoodHealth2d",
            "namespace": "item",
            "internalName": "FoodHealth2d",
            "displayName": "Hotdog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:FoodHealth3d", <DisplayNameModel>{
            "key": "item:FoodHealth3d",
            "namespace": "item",
            "internalName": "FoodHealth3d",
            "displayName": "Big Cake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentWandsArc0", <DisplayNameModel>{
            "key": "item:EquipmentWandsArc0",
            "namespace": "item",
            "internalName": "EquipmentWandsArc0",
            "displayName": "Arcanist Staff",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsArc0", <DisplayNameModel>{
            "key": "item:EquipmentRingsArc0",
            "namespace": "item",
            "internalName": "EquipmentRingsArc0",
            "displayName": "Cultist Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBowsTempest0", <DisplayNameModel>{
            "key": "item:EquipmentBowsTempest0",
            "namespace": "item",
            "internalName": "EquipmentBowsTempest0",
            "displayName": "Tempest Bow of Dust",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBowsTempest1", <DisplayNameModel>{
            "key": "item:EquipmentBowsTempest1",
            "namespace": "item",
            "internalName": "EquipmentBowsTempest1",
            "displayName": "Tempest Bow of Ice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBowsTempest2", <DisplayNameModel>{
            "key": "item:EquipmentBowsTempest2",
            "namespace": "item",
            "internalName": "EquipmentBowsTempest2",
            "displayName": "Tempest Bow of Fire",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBowsTempest3", <DisplayNameModel>{
            "key": "item:EquipmentBowsTempest3",
            "namespace": "item",
            "internalName": "EquipmentBowsTempest3",
            "displayName": "Tempest Bow of Wind",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentBowsTempest4", <DisplayNameModel>{
            "key": "item:EquipmentBowsTempest4",
            "namespace": "item",
            "internalName": "EquipmentBowsTempest4",
            "displayName": "Tempest Bow of Grass",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest0", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest0",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest0",
            "displayName": "Tempest Ring of Leef",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest1", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest1",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest1",
            "displayName": "Tempest Ring of Ice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest2", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest2",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest2",
            "displayName": "Tempest Ring of Lava",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest3", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest3",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest3",
            "displayName": "Tempest Ring of Carbon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest4", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest4",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest4",
            "displayName": "Tempest Ring of Power",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest5", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest5",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest5",
            "displayName": "Tempest Ring of Defense",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest6", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest6",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest6",
            "displayName": "Tempest Ring of Gold",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest7", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest7",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest7",
            "displayName": "Tempest Ring of Death",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentRingsTempest8", <DisplayNameModel>{
            "key": "item:EquipmentRingsTempest8",
            "namespace": "item",
            "internalName": "EquipmentRingsTempest8",
            "displayName": "Tempest Ring of Punchies",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneTempestR0", <DisplayNameModel>{
            "key": "item:StoneTempestR0",
            "namespace": "item",
            "internalName": "StoneTempestR0",
            "displayName": "Tempest Ring Stone 60 PCT",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneTempestR1", <DisplayNameModel>{
            "key": "item:StoneTempestR1",
            "namespace": "item",
            "internalName": "StoneTempestR1",
            "displayName": "Tempest Ring Stone 30 PCT",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneTempestR2", <DisplayNameModel>{
            "key": "item:StoneTempestR2",
            "namespace": "item",
            "internalName": "StoneTempestR2",
            "displayName": "Tempest Ring Stone 10 PCT",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneTempestB0", <DisplayNameModel>{
            "key": "item:StoneTempestB0",
            "namespace": "item",
            "internalName": "StoneTempestB0",
            "displayName": "Tempest Bow Stone 60 PCT",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneTempestB1", <DisplayNameModel>{
            "key": "item:StoneTempestB1",
            "namespace": "item",
            "internalName": "StoneTempestB1",
            "displayName": "Tempest Bow Stone 30 PCT",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:StoneTempestB2", <DisplayNameModel>{
            "key": "item:StoneTempestB2",
            "namespace": "item",
            "internalName": "StoneTempestB2",
            "displayName": "Tempest Bow Stone 10 PCT",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchA1", <DisplayNameModel>{
            "key": "item:DungWeaponPunchA1",
            "namespace": "item",
            "internalName": "DungWeaponPunchA1",
            "displayName": "Boxing Gloves I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchA2", <DisplayNameModel>{
            "key": "item:DungWeaponPunchA2",
            "namespace": "item",
            "internalName": "DungWeaponPunchA2",
            "displayName": "Boxing Gloves II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchA3", <DisplayNameModel>{
            "key": "item:DungWeaponPunchA3",
            "namespace": "item",
            "internalName": "DungWeaponPunchA3",
            "displayName": "Boxing Gloves III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchA4", <DisplayNameModel>{
            "key": "item:DungWeaponPunchA4",
            "namespace": "item",
            "internalName": "DungWeaponPunchA4",
            "displayName": "Boxing Gloves IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchA5", <DisplayNameModel>{
            "key": "item:DungWeaponPunchA5",
            "namespace": "item",
            "internalName": "DungWeaponPunchA5",
            "displayName": "Boxing Gloves V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchB1", <DisplayNameModel>{
            "key": "item:DungWeaponPunchB1",
            "namespace": "item",
            "internalName": "DungWeaponPunchB1",
            "displayName": "The Stingers I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchB2", <DisplayNameModel>{
            "key": "item:DungWeaponPunchB2",
            "namespace": "item",
            "internalName": "DungWeaponPunchB2",
            "displayName": "The Stingers II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchB3", <DisplayNameModel>{
            "key": "item:DungWeaponPunchB3",
            "namespace": "item",
            "internalName": "DungWeaponPunchB3",
            "displayName": "The Stingers III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchB4", <DisplayNameModel>{
            "key": "item:DungWeaponPunchB4",
            "namespace": "item",
            "internalName": "DungWeaponPunchB4",
            "displayName": "The Stingers IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchB5", <DisplayNameModel>{
            "key": "item:DungWeaponPunchB5",
            "namespace": "item",
            "internalName": "DungWeaponPunchB5",
            "displayName": "The Stingers V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchC1", <DisplayNameModel>{
            "key": "item:DungWeaponPunchC1",
            "namespace": "item",
            "internalName": "DungWeaponPunchC1",
            "displayName": "Bandage Wraps I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchC2", <DisplayNameModel>{
            "key": "item:DungWeaponPunchC2",
            "namespace": "item",
            "internalName": "DungWeaponPunchC2",
            "displayName": "Bandage Wraps II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchC3", <DisplayNameModel>{
            "key": "item:DungWeaponPunchC3",
            "namespace": "item",
            "internalName": "DungWeaponPunchC3",
            "displayName": "Bandage Wraps III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchC4", <DisplayNameModel>{
            "key": "item:DungWeaponPunchC4",
            "namespace": "item",
            "internalName": "DungWeaponPunchC4",
            "displayName": "Bandage Wraps IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchC5", <DisplayNameModel>{
            "key": "item:DungWeaponPunchC5",
            "namespace": "item",
            "internalName": "DungWeaponPunchC5",
            "displayName": "Bandage Wraps V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchD1", <DisplayNameModel>{
            "key": "item:DungWeaponPunchD1",
            "namespace": "item",
            "internalName": "DungWeaponPunchD1",
            "displayName": "Uninflated Glove I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchD2", <DisplayNameModel>{
            "key": "item:DungWeaponPunchD2",
            "namespace": "item",
            "internalName": "DungWeaponPunchD2",
            "displayName": "Uninflated Glove II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchD3", <DisplayNameModel>{
            "key": "item:DungWeaponPunchD3",
            "namespace": "item",
            "internalName": "DungWeaponPunchD3",
            "displayName": "Uninflated Glove III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchD4", <DisplayNameModel>{
            "key": "item:DungWeaponPunchD4",
            "namespace": "item",
            "internalName": "DungWeaponPunchD4",
            "displayName": "Uninflated Glove IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchD5", <DisplayNameModel>{
            "key": "item:DungWeaponPunchD5",
            "namespace": "item",
            "internalName": "DungWeaponPunchD5",
            "displayName": "Uninflated Glove V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchE1", <DisplayNameModel>{
            "key": "item:DungWeaponPunchE1",
            "namespace": "item",
            "internalName": "DungWeaponPunchE1",
            "displayName": "Eclectic Ordeal I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchE2", <DisplayNameModel>{
            "key": "item:DungWeaponPunchE2",
            "namespace": "item",
            "internalName": "DungWeaponPunchE2",
            "displayName": "Eclectic Ordeal II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchE3", <DisplayNameModel>{
            "key": "item:DungWeaponPunchE3",
            "namespace": "item",
            "internalName": "DungWeaponPunchE3",
            "displayName": "Eclectic Ordeal III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchE4", <DisplayNameModel>{
            "key": "item:DungWeaponPunchE4",
            "namespace": "item",
            "internalName": "DungWeaponPunchE4",
            "displayName": "Eclectic Ordeal IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchE5", <DisplayNameModel>{
            "key": "item:DungWeaponPunchE5",
            "namespace": "item",
            "internalName": "DungWeaponPunchE5",
            "displayName": "Eclectic Ordeal V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchF1", <DisplayNameModel>{
            "key": "item:DungWeaponPunchF1",
            "namespace": "item",
            "internalName": "DungWeaponPunchF1",
            "displayName": "Knuckle Sabres I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchF2", <DisplayNameModel>{
            "key": "item:DungWeaponPunchF2",
            "namespace": "item",
            "internalName": "DungWeaponPunchF2",
            "displayName": "Knuckle Sabres II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchF3", <DisplayNameModel>{
            "key": "item:DungWeaponPunchF3",
            "namespace": "item",
            "internalName": "DungWeaponPunchF3",
            "displayName": "Knuckle Sabres III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchF4", <DisplayNameModel>{
            "key": "item:DungWeaponPunchF4",
            "namespace": "item",
            "internalName": "DungWeaponPunchF4",
            "displayName": "Knuckle Sabres IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponPunchF5", <DisplayNameModel>{
            "key": "item:DungWeaponPunchF5",
            "namespace": "item",
            "internalName": "DungWeaponPunchF5",
            "displayName": "Knuckle Sabres V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordA1", <DisplayNameModel>{
            "key": "item:DungWeaponSwordA1",
            "namespace": "item",
            "internalName": "DungWeaponSwordA1",
            "displayName": "Wooden Spear I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordA2", <DisplayNameModel>{
            "key": "item:DungWeaponSwordA2",
            "namespace": "item",
            "internalName": "DungWeaponSwordA2",
            "displayName": "Wooden Spear II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordA3", <DisplayNameModel>{
            "key": "item:DungWeaponSwordA3",
            "namespace": "item",
            "internalName": "DungWeaponSwordA3",
            "displayName": "Wooden Spear III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordA4", <DisplayNameModel>{
            "key": "item:DungWeaponSwordA4",
            "namespace": "item",
            "internalName": "DungWeaponSwordA4",
            "displayName": "Wooden Spear IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordA5", <DisplayNameModel>{
            "key": "item:DungWeaponSwordA5",
            "namespace": "item",
            "internalName": "DungWeaponSwordA5",
            "displayName": "Wooden Spear V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordB1", <DisplayNameModel>{
            "key": "item:DungWeaponSwordB1",
            "namespace": "item",
            "internalName": "DungWeaponSwordB1",
            "displayName": "Steel Axe I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordB2", <DisplayNameModel>{
            "key": "item:DungWeaponSwordB2",
            "namespace": "item",
            "internalName": "DungWeaponSwordB2",
            "displayName": "Steel Axe II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordB3", <DisplayNameModel>{
            "key": "item:DungWeaponSwordB3",
            "namespace": "item",
            "internalName": "DungWeaponSwordB3",
            "displayName": "Steel Axe III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordB4", <DisplayNameModel>{
            "key": "item:DungWeaponSwordB4",
            "namespace": "item",
            "internalName": "DungWeaponSwordB4",
            "displayName": "Steel Axe IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordB5", <DisplayNameModel>{
            "key": "item:DungWeaponSwordB5",
            "namespace": "item",
            "internalName": "DungWeaponSwordB5",
            "displayName": "Steel Axe V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordC1", <DisplayNameModel>{
            "key": "item:DungWeaponSwordC1",
            "namespace": "item",
            "internalName": "DungWeaponSwordC1",
            "displayName": "Royal Bayonet I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordC2", <DisplayNameModel>{
            "key": "item:DungWeaponSwordC2",
            "namespace": "item",
            "internalName": "DungWeaponSwordC2",
            "displayName": "Royal Bayonet II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordC3", <DisplayNameModel>{
            "key": "item:DungWeaponSwordC3",
            "namespace": "item",
            "internalName": "DungWeaponSwordC3",
            "displayName": "Royal Bayonet III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordC4", <DisplayNameModel>{
            "key": "item:DungWeaponSwordC4",
            "namespace": "item",
            "internalName": "DungWeaponSwordC4",
            "displayName": "Royal Bayonet IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordC5", <DisplayNameModel>{
            "key": "item:DungWeaponSwordC5",
            "namespace": "item",
            "internalName": "DungWeaponSwordC5",
            "displayName": "Royal Bayonet V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordD1", <DisplayNameModel>{
            "key": "item:DungWeaponSwordD1",
            "namespace": "item",
            "internalName": "DungWeaponSwordD1",
            "displayName": "Enforced Slasher I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordD2", <DisplayNameModel>{
            "key": "item:DungWeaponSwordD2",
            "namespace": "item",
            "internalName": "DungWeaponSwordD2",
            "displayName": "Enforced Slasher II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordD3", <DisplayNameModel>{
            "key": "item:DungWeaponSwordD3",
            "namespace": "item",
            "internalName": "DungWeaponSwordD3",
            "displayName": "Enforced Slasher III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordD4", <DisplayNameModel>{
            "key": "item:DungWeaponSwordD4",
            "namespace": "item",
            "internalName": "DungWeaponSwordD4",
            "displayName": "Enforced Slasher IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordD5", <DisplayNameModel>{
            "key": "item:DungWeaponSwordD5",
            "namespace": "item",
            "internalName": "DungWeaponSwordD5",
            "displayName": "Enforced Slasher V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordE1", <DisplayNameModel>{
            "key": "item:DungWeaponSwordE1",
            "namespace": "item",
            "internalName": "DungWeaponSwordE1",
            "displayName": "The Ice Breaker I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordE2", <DisplayNameModel>{
            "key": "item:DungWeaponSwordE2",
            "namespace": "item",
            "internalName": "DungWeaponSwordE2",
            "displayName": "The Ice Breaker II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordE3", <DisplayNameModel>{
            "key": "item:DungWeaponSwordE3",
            "namespace": "item",
            "internalName": "DungWeaponSwordE3",
            "displayName": "The Ice Breaker III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordE4", <DisplayNameModel>{
            "key": "item:DungWeaponSwordE4",
            "namespace": "item",
            "internalName": "DungWeaponSwordE4",
            "displayName": "The Ice Breaker IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordE5", <DisplayNameModel>{
            "key": "item:DungWeaponSwordE5",
            "namespace": "item",
            "internalName": "DungWeaponSwordE5",
            "displayName": "The Ice Breaker V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordF1", <DisplayNameModel>{
            "key": "item:DungWeaponSwordF1",
            "namespace": "item",
            "internalName": "DungWeaponSwordF1",
            "displayName": "Deuscythe I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordF2", <DisplayNameModel>{
            "key": "item:DungWeaponSwordF2",
            "namespace": "item",
            "internalName": "DungWeaponSwordF2",
            "displayName": "Deuscythe II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordF3", <DisplayNameModel>{
            "key": "item:DungWeaponSwordF3",
            "namespace": "item",
            "internalName": "DungWeaponSwordF3",
            "displayName": "Deuscythe III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordF4", <DisplayNameModel>{
            "key": "item:DungWeaponSwordF4",
            "namespace": "item",
            "internalName": "DungWeaponSwordF4",
            "displayName": "Deuscythe IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSwordF5", <DisplayNameModel>{
            "key": "item:DungWeaponSwordF5",
            "namespace": "item",
            "internalName": "DungWeaponSwordF5",
            "displayName": "Deuscythe V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowA1", <DisplayNameModel>{
            "key": "item:DungWeaponBowA1",
            "namespace": "item",
            "internalName": "DungWeaponBowA1",
            "displayName": "Wooden Bow I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowA2", <DisplayNameModel>{
            "key": "item:DungWeaponBowA2",
            "namespace": "item",
            "internalName": "DungWeaponBowA2",
            "displayName": "Wooden Bow II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowA3", <DisplayNameModel>{
            "key": "item:DungWeaponBowA3",
            "namespace": "item",
            "internalName": "DungWeaponBowA3",
            "displayName": "Wooden Bow III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowA4", <DisplayNameModel>{
            "key": "item:DungWeaponBowA4",
            "namespace": "item",
            "internalName": "DungWeaponBowA4",
            "displayName": "Wooden Bow IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowA5", <DisplayNameModel>{
            "key": "item:DungWeaponBowA5",
            "namespace": "item",
            "internalName": "DungWeaponBowA5",
            "displayName": "Wooden Bow V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowB1", <DisplayNameModel>{
            "key": "item:DungWeaponBowB1",
            "namespace": "item",
            "internalName": "DungWeaponBowB1",
            "displayName": "Birch Longbow I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowB2", <DisplayNameModel>{
            "key": "item:DungWeaponBowB2",
            "namespace": "item",
            "internalName": "DungWeaponBowB2",
            "displayName": "Birch Longbow II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowB3", <DisplayNameModel>{
            "key": "item:DungWeaponBowB3",
            "namespace": "item",
            "internalName": "DungWeaponBowB3",
            "displayName": "Birch Longbow III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowB4", <DisplayNameModel>{
            "key": "item:DungWeaponBowB4",
            "namespace": "item",
            "internalName": "DungWeaponBowB4",
            "displayName": "Birch Longbow IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowB5", <DisplayNameModel>{
            "key": "item:DungWeaponBowB5",
            "namespace": "item",
            "internalName": "DungWeaponBowB5",
            "displayName": "Birch Longbow V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowC1", <DisplayNameModel>{
            "key": "item:DungWeaponBowC1",
            "namespace": "item",
            "internalName": "DungWeaponBowC1",
            "displayName": "Spiked Menace I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowC2", <DisplayNameModel>{
            "key": "item:DungWeaponBowC2",
            "namespace": "item",
            "internalName": "DungWeaponBowC2",
            "displayName": "Spiked Menace II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowC3", <DisplayNameModel>{
            "key": "item:DungWeaponBowC3",
            "namespace": "item",
            "internalName": "DungWeaponBowC3",
            "displayName": "Spiked Menace III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowC4", <DisplayNameModel>{
            "key": "item:DungWeaponBowC4",
            "namespace": "item",
            "internalName": "DungWeaponBowC4",
            "displayName": "Spiked Menace IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowC5", <DisplayNameModel>{
            "key": "item:DungWeaponBowC5",
            "namespace": "item",
            "internalName": "DungWeaponBowC5",
            "displayName": "Spiked Menace V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowD1", <DisplayNameModel>{
            "key": "item:DungWeaponBowD1",
            "namespace": "item",
            "internalName": "DungWeaponBowD1",
            "displayName": "Pharoah Bow I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowD2", <DisplayNameModel>{
            "key": "item:DungWeaponBowD2",
            "namespace": "item",
            "internalName": "DungWeaponBowD2",
            "displayName": "Pharoah Bow II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowD3", <DisplayNameModel>{
            "key": "item:DungWeaponBowD3",
            "namespace": "item",
            "internalName": "DungWeaponBowD3",
            "displayName": "Pharoah Bow III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowD4", <DisplayNameModel>{
            "key": "item:DungWeaponBowD4",
            "namespace": "item",
            "internalName": "DungWeaponBowD4",
            "displayName": "Pharoah Bow IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowD5", <DisplayNameModel>{
            "key": "item:DungWeaponBowD5",
            "namespace": "item",
            "internalName": "DungWeaponBowD5",
            "displayName": "Pharoah Bow V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowE1", <DisplayNameModel>{
            "key": "item:DungWeaponBowE1",
            "namespace": "item",
            "internalName": "DungWeaponBowE1",
            "displayName": "Blizzard Bow I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowE2", <DisplayNameModel>{
            "key": "item:DungWeaponBowE2",
            "namespace": "item",
            "internalName": "DungWeaponBowE2",
            "displayName": "Blizzard Bow II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowE3", <DisplayNameModel>{
            "key": "item:DungWeaponBowE3",
            "namespace": "item",
            "internalName": "DungWeaponBowE3",
            "displayName": "Blizzard Bow III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowE4", <DisplayNameModel>{
            "key": "item:DungWeaponBowE4",
            "namespace": "item",
            "internalName": "DungWeaponBowE4",
            "displayName": "Blizzard Bow IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowE5", <DisplayNameModel>{
            "key": "item:DungWeaponBowE5",
            "namespace": "item",
            "internalName": "DungWeaponBowE5",
            "displayName": "Blizzard Bow V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowF1", <DisplayNameModel>{
            "key": "item:DungWeaponBowF1",
            "namespace": "item",
            "internalName": "DungWeaponBowF1",
            "displayName": "Blackhole Bow I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowF2", <DisplayNameModel>{
            "key": "item:DungWeaponBowF2",
            "namespace": "item",
            "internalName": "DungWeaponBowF2",
            "displayName": "Blackhole Bow II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowF3", <DisplayNameModel>{
            "key": "item:DungWeaponBowF3",
            "namespace": "item",
            "internalName": "DungWeaponBowF3",
            "displayName": "Blackhole Bow III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowF4", <DisplayNameModel>{
            "key": "item:DungWeaponBowF4",
            "namespace": "item",
            "internalName": "DungWeaponBowF4",
            "displayName": "Blackhole Bow IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBowF5", <DisplayNameModel>{
            "key": "item:DungWeaponBowF5",
            "namespace": "item",
            "internalName": "DungWeaponBowF5",
            "displayName": "Blackhole Bow V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandA1", <DisplayNameModel>{
            "key": "item:DungWeaponWandA1",
            "namespace": "item",
            "internalName": "DungWeaponWandA1",
            "displayName": "Gnarled Wand I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandA2", <DisplayNameModel>{
            "key": "item:DungWeaponWandA2",
            "namespace": "item",
            "internalName": "DungWeaponWandA2",
            "displayName": "Gnarled Wand II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandA3", <DisplayNameModel>{
            "key": "item:DungWeaponWandA3",
            "namespace": "item",
            "internalName": "DungWeaponWandA3",
            "displayName": "Gnarled Wand III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandA4", <DisplayNameModel>{
            "key": "item:DungWeaponWandA4",
            "namespace": "item",
            "internalName": "DungWeaponWandA4",
            "displayName": "Gnarled Wand IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandA5", <DisplayNameModel>{
            "key": "item:DungWeaponWandA5",
            "namespace": "item",
            "internalName": "DungWeaponWandA5",
            "displayName": "Gnarled Wand V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandB1", <DisplayNameModel>{
            "key": "item:DungWeaponWandB1",
            "namespace": "item",
            "internalName": "DungWeaponWandB1",
            "displayName": "Quarterstaff I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandB2", <DisplayNameModel>{
            "key": "item:DungWeaponWandB2",
            "namespace": "item",
            "internalName": "DungWeaponWandB2",
            "displayName": "Quarterstaff II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandB3", <DisplayNameModel>{
            "key": "item:DungWeaponWandB3",
            "namespace": "item",
            "internalName": "DungWeaponWandB3",
            "displayName": "Quarterstaff III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandB4", <DisplayNameModel>{
            "key": "item:DungWeaponWandB4",
            "namespace": "item",
            "internalName": "DungWeaponWandB4",
            "displayName": "Quarterstaff IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandB5", <DisplayNameModel>{
            "key": "item:DungWeaponWandB5",
            "namespace": "item",
            "internalName": "DungWeaponWandB5",
            "displayName": "Quarterstaff V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandC1", <DisplayNameModel>{
            "key": "item:DungWeaponWandC1",
            "namespace": "item",
            "internalName": "DungWeaponWandC1",
            "displayName": "Starlight I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandC2", <DisplayNameModel>{
            "key": "item:DungWeaponWandC2",
            "namespace": "item",
            "internalName": "DungWeaponWandC2",
            "displayName": "Starlight II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandC3", <DisplayNameModel>{
            "key": "item:DungWeaponWandC3",
            "namespace": "item",
            "internalName": "DungWeaponWandC3",
            "displayName": "Starlight III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandC4", <DisplayNameModel>{
            "key": "item:DungWeaponWandC4",
            "namespace": "item",
            "internalName": "DungWeaponWandC4",
            "displayName": "Starlight IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandC5", <DisplayNameModel>{
            "key": "item:DungWeaponWandC5",
            "namespace": "item",
            "internalName": "DungWeaponWandC5",
            "displayName": "Starlight V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandD1", <DisplayNameModel>{
            "key": "item:DungWeaponWandD1",
            "namespace": "item",
            "internalName": "DungWeaponWandD1",
            "displayName": "Crows Nest I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandD2", <DisplayNameModel>{
            "key": "item:DungWeaponWandD2",
            "namespace": "item",
            "internalName": "DungWeaponWandD2",
            "displayName": "Crows Nest II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandD3", <DisplayNameModel>{
            "key": "item:DungWeaponWandD3",
            "namespace": "item",
            "internalName": "DungWeaponWandD3",
            "displayName": "Crows Nest III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandD4", <DisplayNameModel>{
            "key": "item:DungWeaponWandD4",
            "namespace": "item",
            "internalName": "DungWeaponWandD4",
            "displayName": "Crows Nest IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandD5", <DisplayNameModel>{
            "key": "item:DungWeaponWandD5",
            "namespace": "item",
            "internalName": "DungWeaponWandD5",
            "displayName": "Crows Nest V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandE1", <DisplayNameModel>{
            "key": "item:DungWeaponWandE1",
            "namespace": "item",
            "internalName": "DungWeaponWandE1",
            "displayName": "Spriggly Storm I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandE2", <DisplayNameModel>{
            "key": "item:DungWeaponWandE2",
            "namespace": "item",
            "internalName": "DungWeaponWandE2",
            "displayName": "Spriggly Storm II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandE3", <DisplayNameModel>{
            "key": "item:DungWeaponWandE3",
            "namespace": "item",
            "internalName": "DungWeaponWandE3",
            "displayName": "Spriggly Storm III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandE4", <DisplayNameModel>{
            "key": "item:DungWeaponWandE4",
            "namespace": "item",
            "internalName": "DungWeaponWandE4",
            "displayName": "Spriggly Storm IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandE5", <DisplayNameModel>{
            "key": "item:DungWeaponWandE5",
            "namespace": "item",
            "internalName": "DungWeaponWandE5",
            "displayName": "Spriggly Storm V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandF1", <DisplayNameModel>{
            "key": "item:DungWeaponWandF1",
            "namespace": "item",
            "internalName": "DungWeaponWandF1",
            "displayName": "Grey Gatsby I",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandF2", <DisplayNameModel>{
            "key": "item:DungWeaponWandF2",
            "namespace": "item",
            "internalName": "DungWeaponWandF2",
            "displayName": "Grey Gatsby II",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandF3", <DisplayNameModel>{
            "key": "item:DungWeaponWandF3",
            "namespace": "item",
            "internalName": "DungWeaponWandF3",
            "displayName": "Grey Gatsby III",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandF4", <DisplayNameModel>{
            "key": "item:DungWeaponWandF4",
            "namespace": "item",
            "internalName": "DungWeaponWandF4",
            "displayName": "Grey Gatsby IV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWandF5", <DisplayNameModel>{
            "key": "item:DungWeaponWandF5",
            "namespace": "item",
            "internalName": "DungWeaponWandF5",
            "displayName": "Grey Gatsby V",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponSword1", <DisplayNameModel>{
            "key": "item:DungWeaponSword1",
            "namespace": "item",
            "internalName": "DungWeaponSword1",
            "displayName": "Wooden Spear",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponWand1", <DisplayNameModel>{
            "key": "item:DungWeaponWand1",
            "namespace": "item",
            "internalName": "DungWeaponWand1",
            "displayName": "Wooden Spear",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungWeaponBow1", <DisplayNameModel>{
            "key": "item:DungWeaponBow1",
            "namespace": "item",
            "internalName": "DungWeaponBow1",
            "displayName": "Wooden Spear",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentHats0", <DisplayNameModel>{
            "key": "item:DungEquipmentHats0",
            "namespace": "item",
            "internalName": "DungEquipmentHats0",
            "displayName": "Field Brim",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentHats1", <DisplayNameModel>{
            "key": "item:DungEquipmentHats1",
            "namespace": "item",
            "internalName": "DungEquipmentHats1",
            "displayName": "Grassy Brim",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentHats2", <DisplayNameModel>{
            "key": "item:DungEquipmentHats2",
            "namespace": "item",
            "internalName": "DungEquipmentHats2",
            "displayName": "Winter Brim",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentHats3", <DisplayNameModel>{
            "key": "item:DungEquipmentHats3",
            "namespace": "item",
            "internalName": "DungEquipmentHats3",
            "displayName": "Maize Brim",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentHats4", <DisplayNameModel>{
            "key": "item:DungEquipmentHats4",
            "namespace": "item",
            "internalName": "DungEquipmentHats4",
            "displayName": "The Crow Perch",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShirt0", <DisplayNameModel>{
            "key": "item:DungEquipmentShirt0",
            "namespace": "item",
            "internalName": "DungEquipmentShirt0",
            "displayName": "White Tee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShirt1", <DisplayNameModel>{
            "key": "item:DungEquipmentShirt1",
            "namespace": "item",
            "internalName": "DungEquipmentShirt1",
            "displayName": "Green Shirt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShirt2", <DisplayNameModel>{
            "key": "item:DungEquipmentShirt2",
            "namespace": "item",
            "internalName": "DungEquipmentShirt2",
            "displayName": "Blue Stripe Tee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShirt3", <DisplayNameModel>{
            "key": "item:DungEquipmentShirt3",
            "namespace": "item",
            "internalName": "DungEquipmentShirt3",
            "displayName": "Purple Diagonal Striped Shirt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShirt4", <DisplayNameModel>{
            "key": "item:DungEquipmentShirt4",
            "namespace": "item",
            "internalName": "DungEquipmentShirt4",
            "displayName": "Solar Shirt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPants0", <DisplayNameModel>{
            "key": "item:DungEquipmentPants0",
            "namespace": "item",
            "internalName": "DungEquipmentPants0",
            "displayName": "Boring Jeans",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPants1", <DisplayNameModel>{
            "key": "item:DungEquipmentPants1",
            "namespace": "item",
            "internalName": "DungEquipmentPants1",
            "displayName": "Camo Jeans",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPants2", <DisplayNameModel>{
            "key": "item:DungEquipmentPants2",
            "namespace": "item",
            "internalName": "DungEquipmentPants2",
            "displayName": "Sandblasted Jeans",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPants3", <DisplayNameModel>{
            "key": "item:DungEquipmentPants3",
            "namespace": "item",
            "internalName": "DungEquipmentPants3",
            "displayName": "Royale Jeans",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPants4", <DisplayNameModel>{
            "key": "item:DungEquipmentPants4",
            "namespace": "item",
            "internalName": "DungEquipmentPants4",
            "displayName": "Pop Lock and Drop Jeans",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShoes0", <DisplayNameModel>{
            "key": "item:DungEquipmentShoes0",
            "namespace": "item",
            "internalName": "DungEquipmentShoes0",
            "displayName": "Dull Flops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShoes1", <DisplayNameModel>{
            "key": "item:DungEquipmentShoes1",
            "namespace": "item",
            "internalName": "DungEquipmentShoes1",
            "displayName": "Flap Flops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShoes2", <DisplayNameModel>{
            "key": "item:DungEquipmentShoes2",
            "namespace": "item",
            "internalName": "DungEquipmentShoes2",
            "displayName": "Floop Floops",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShoes3", <DisplayNameModel>{
            "key": "item:DungEquipmentShoes3",
            "namespace": "item",
            "internalName": "DungEquipmentShoes3",
            "displayName": "Fluppo Wuppos",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentShoes4", <DisplayNameModel>{
            "key": "item:DungEquipmentShoes4",
            "namespace": "item",
            "internalName": "DungEquipmentShoes4",
            "displayName": "Flipper Snapper Slipper Floppers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPendant0", <DisplayNameModel>{
            "key": "item:DungEquipmentPendant0",
            "namespace": "item",
            "internalName": "DungEquipmentPendant0",
            "displayName": "Quartz Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPendant1", <DisplayNameModel>{
            "key": "item:DungEquipmentPendant1",
            "namespace": "item",
            "internalName": "DungEquipmentPendant1",
            "displayName": "Shruck Stone Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPendant2", <DisplayNameModel>{
            "key": "item:DungEquipmentPendant2",
            "namespace": "item",
            "internalName": "DungEquipmentPendant2",
            "displayName": "Skydive Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPendant3", <DisplayNameModel>{
            "key": "item:DungEquipmentPendant3",
            "namespace": "item",
            "internalName": "DungEquipmentPendant3",
            "displayName": "Maegatia Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentPendant4", <DisplayNameModel>{
            "key": "item:DungEquipmentPendant4",
            "namespace": "item",
            "internalName": "DungEquipmentPendant4",
            "displayName": "Lava Diamond Double Pendant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentRings0", <DisplayNameModel>{
            "key": "item:DungEquipmentRings0",
            "namespace": "item",
            "internalName": "DungEquipmentRings0",
            "displayName": "Silver Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentRings1", <DisplayNameModel>{
            "key": "item:DungEquipmentRings1",
            "namespace": "item",
            "internalName": "DungEquipmentRings1",
            "displayName": "Booger Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentRings2", <DisplayNameModel>{
            "key": "item:DungEquipmentRings2",
            "namespace": "item",
            "internalName": "DungEquipmentRings2",
            "displayName": "Cold Fusion Rock Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentRings3", <DisplayNameModel>{
            "key": "item:DungEquipmentRings3",
            "namespace": "item",
            "internalName": "DungEquipmentRings3",
            "displayName": "Creeper Peeper Ring",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:DungEquipmentRings4", <DisplayNameModel>{
            "key": "item:DungEquipmentRings4",
            "namespace": "item",
            "internalName": "DungEquipmentRings4",
            "displayName": "Jewels of the Setting Sun",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ1", <DisplayNameModel>{
            "key": "item:GemQ1",
            "namespace": "item",
            "internalName": "GemQ1",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ2", <DisplayNameModel>{
            "key": "item:GemQ2",
            "namespace": "item",
            "internalName": "GemQ2",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ3", <DisplayNameModel>{
            "key": "item:GemQ3",
            "namespace": "item",
            "internalName": "GemQ3",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ4", <DisplayNameModel>{
            "key": "item:GemQ4",
            "namespace": "item",
            "internalName": "GemQ4",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ5", <DisplayNameModel>{
            "key": "item:GemQ5",
            "namespace": "item",
            "internalName": "GemQ5",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ6", <DisplayNameModel>{
            "key": "item:GemQ6",
            "namespace": "item",
            "internalName": "GemQ6",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ7", <DisplayNameModel>{
            "key": "item:GemQ7",
            "namespace": "item",
            "internalName": "GemQ7",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ8", <DisplayNameModel>{
            "key": "item:GemQ8",
            "namespace": "item",
            "internalName": "GemQ8",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ9", <DisplayNameModel>{
            "key": "item:GemQ9",
            "namespace": "item",
            "internalName": "GemQ9",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ10", <DisplayNameModel>{
            "key": "item:GemQ10",
            "namespace": "item",
            "internalName": "GemQ10",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ11", <DisplayNameModel>{
            "key": "item:GemQ11",
            "namespace": "item",
            "internalName": "GemQ11",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ12", <DisplayNameModel>{
            "key": "item:GemQ12",
            "namespace": "item",
            "internalName": "GemQ12",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ13", <DisplayNameModel>{
            "key": "item:GemQ13",
            "namespace": "item",
            "internalName": "GemQ13",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ14", <DisplayNameModel>{
            "key": "item:GemQ14",
            "namespace": "item",
            "internalName": "GemQ14",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ15", <DisplayNameModel>{
            "key": "item:GemQ15",
            "namespace": "item",
            "internalName": "GemQ15",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ16", <DisplayNameModel>{
            "key": "item:GemQ16",
            "namespace": "item",
            "internalName": "GemQ16",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemQ17", <DisplayNameModel>{
            "key": "item:GemQ17",
            "namespace": "item",
            "internalName": "GemQ17",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP1", <DisplayNameModel>{
            "key": "item:GemP1",
            "namespace": "item",
            "internalName": "GemP1",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP36", <DisplayNameModel>{
            "key": "item:GemP36",
            "namespace": "item",
            "internalName": "GemP36",
            "displayName": "Funny 2hr Fishy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP37", <DisplayNameModel>{
            "key": "item:GemP37",
            "namespace": "item",
            "internalName": "GemP37",
            "displayName": "Funny 2hr Feather",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Quest112", <DisplayNameModel>{
            "key": "item:Quest112",
            "namespace": "item",
            "internalName": "Quest112",
            "displayName": "Funny 2hr Slice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP9", <DisplayNameModel>{
            "key": "item:GemP9",
            "namespace": "item",
            "internalName": "GemP9",
            "displayName": "Quality Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP10", <DisplayNameModel>{
            "key": "item:GemP10",
            "namespace": "item",
            "internalName": "GemP10",
            "displayName": "Marvelous Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP11", <DisplayNameModel>{
            "key": "item:GemP11",
            "namespace": "item",
            "internalName": "GemP11",
            "displayName": "Marvelous Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP12", <DisplayNameModel>{
            "key": "item:GemP12",
            "namespace": "item",
            "internalName": "GemP12",
            "displayName": "Marvelous Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP13", <DisplayNameModel>{
            "key": "item:GemP13",
            "namespace": "item",
            "internalName": "GemP13",
            "displayName": "Marvelous Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP14", <DisplayNameModel>{
            "key": "item:GemP14",
            "namespace": "item",
            "internalName": "GemP14",
            "displayName": "Marvelous Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP15", <DisplayNameModel>{
            "key": "item:GemP15",
            "namespace": "item",
            "internalName": "GemP15",
            "displayName": "Marvelous Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP16", <DisplayNameModel>{
            "key": "item:GemP16",
            "namespace": "item",
            "internalName": "GemP16",
            "displayName": "Dungeon Loot Dice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP19", <DisplayNameModel>{
            "key": "item:GemP19",
            "namespace": "item",
            "internalName": "GemP19",
            "displayName": "Bossius Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP20", <DisplayNameModel>{
            "key": "item:GemP20",
            "namespace": "item",
            "internalName": "GemP20",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP21", <DisplayNameModel>{
            "key": "item:GemP21",
            "namespace": "item",
            "internalName": "GemP21",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP22", <DisplayNameModel>{
            "key": "item:GemP22",
            "namespace": "item",
            "internalName": "GemP22",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP23", <DisplayNameModel>{
            "key": "item:GemP23",
            "namespace": "item",
            "internalName": "GemP23",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP24", <DisplayNameModel>{
            "key": "item:GemP24",
            "namespace": "item",
            "internalName": "GemP24",
            "displayName": "Infinite Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP25", <DisplayNameModel>{
            "key": "item:GemP25",
            "namespace": "item",
            "internalName": "GemP25",
            "displayName": "Hyper Obol Stack",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:GemP30", <DisplayNameModel>{
            "key": "item:GemP30",
            "namespace": "item",
            "internalName": "GemP30",
            "displayName": "Sand of Time",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape0", <DisplayNameModel>{
            "key": "item:HoleGshape0",
            "namespace": "item",
            "internalName": "HoleGshape0",
            "displayName": "Gooey Triangle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape1", <DisplayNameModel>{
            "key": "item:HoleGshape1",
            "namespace": "item",
            "internalName": "HoleGshape1",
            "displayName": "Gooey Square",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape2", <DisplayNameModel>{
            "key": "item:HoleGshape2",
            "namespace": "item",
            "internalName": "HoleGshape2",
            "displayName": "Gooey Pentagon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape3", <DisplayNameModel>{
            "key": "item:HoleGshape3",
            "namespace": "item",
            "internalName": "HoleGshape3",
            "displayName": "Gooey Hexagon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape4", <DisplayNameModel>{
            "key": "item:HoleGshape4",
            "namespace": "item",
            "internalName": "HoleGshape4",
            "displayName": "Gooey Heptagon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape5", <DisplayNameModel>{
            "key": "item:HoleGshape5",
            "namespace": "item",
            "internalName": "HoleGshape5",
            "displayName": "Gooey Nonagon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape6", <DisplayNameModel>{
            "key": "item:HoleGshape6",
            "namespace": "item",
            "internalName": "HoleGshape6",
            "displayName": "Quartz Prismagon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape7", <DisplayNameModel>{
            "key": "item:HoleGshape7",
            "namespace": "item",
            "internalName": "HoleGshape7",
            "displayName": "Quartz Cubigon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape8", <DisplayNameModel>{
            "key": "item:HoleGshape8",
            "namespace": "item",
            "internalName": "HoleGshape8",
            "displayName": "Quartz Pointagon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape9", <DisplayNameModel>{
            "key": "item:HoleGshape9",
            "namespace": "item",
            "internalName": "HoleGshape9",
            "displayName": "Quartz Octergon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape10", <DisplayNameModel>{
            "key": "item:HoleGshape10",
            "namespace": "item",
            "internalName": "HoleGshape10",
            "displayName": "Quartz Nullagon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:HoleGshape11", <DisplayNameModel>{
            "key": "item:HoleGshape11",
            "namespace": "item",
            "internalName": "HoleGshape11",
            "displayName": "Quartz Brillagon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy1", <DisplayNameModel>{
            "key": "item:Trophy1",
            "namespace": "item",
            "internalName": "Trophy1",
            "displayName": "King of Food",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy2", <DisplayNameModel>{
            "key": "item:Trophy2",
            "namespace": "item",
            "internalName": "Trophy2",
            "displayName": "Lucky Lad",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy3", <DisplayNameModel>{
            "key": "item:Trophy3",
            "namespace": "item",
            "internalName": "Trophy3",
            "displayName": "Club Member",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy4", <DisplayNameModel>{
            "key": "item:Trophy4",
            "namespace": "item",
            "internalName": "Trophy4",
            "displayName": "I Made This Game",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy5", <DisplayNameModel>{
            "key": "item:Trophy5",
            "namespace": "item",
            "internalName": "Trophy5",
            "displayName": "Dice Dynamo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy6", <DisplayNameModel>{
            "key": "item:Trophy6",
            "namespace": "item",
            "internalName": "Trophy6",
            "displayName": "Blunder Hero",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy7", <DisplayNameModel>{
            "key": "item:Trophy7",
            "namespace": "item",
            "internalName": "Trophy7",
            "displayName": "Original Gamer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy8", <DisplayNameModel>{
            "key": "item:Trophy8",
            "namespace": "item",
            "internalName": "Trophy8",
            "displayName": "Trailblazer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy9", <DisplayNameModel>{
            "key": "item:Trophy9",
            "namespace": "item",
            "internalName": "Trophy9",
            "displayName": "Ultra Unboxer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy10", <DisplayNameModel>{
            "key": "item:Trophy10",
            "namespace": "item",
            "internalName": "Trophy10",
            "displayName": "Critter Baron",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy11", <DisplayNameModel>{
            "key": "item:Trophy11",
            "namespace": "item",
            "internalName": "Trophy11",
            "displayName": "YumYum Sheriff",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy12", <DisplayNameModel>{
            "key": "item:Trophy12",
            "namespace": "item",
            "internalName": "Trophy12",
            "displayName": "Megalodon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy13", <DisplayNameModel>{
            "key": "item:Trophy13",
            "namespace": "item",
            "internalName": "Trophy13",
            "displayName": "Club Maestro",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy14", <DisplayNameModel>{
            "key": "item:Trophy14",
            "namespace": "item",
            "internalName": "Trophy14",
            "displayName": "Beach Bro",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy15", <DisplayNameModel>{
            "key": "item:Trophy15",
            "namespace": "item",
            "internalName": "Trophy15",
            "displayName": "Frost Prince",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy16", <DisplayNameModel>{
            "key": "item:Trophy16",
            "namespace": "item",
            "internalName": "Trophy16",
            "displayName": "Idle Skiller",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy17", <DisplayNameModel>{
            "key": "item:Trophy17",
            "namespace": "item",
            "internalName": "Trophy17",
            "displayName": "One of the Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy18", <DisplayNameModel>{
            "key": "item:Trophy18",
            "namespace": "item",
            "internalName": "Trophy18",
            "displayName": "Master of Nothing",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy19", <DisplayNameModel>{
            "key": "item:Trophy19",
            "namespace": "item",
            "internalName": "Trophy19",
            "displayName": "Nebula Royal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy20", <DisplayNameModel>{
            "key": "item:Trophy20",
            "namespace": "item",
            "internalName": "Trophy20",
            "displayName": "Luckier Lad",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy21", <DisplayNameModel>{
            "key": "item:Trophy21",
            "namespace": "item",
            "internalName": "Trophy21",
            "displayName": "Baller",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy22", <DisplayNameModel>{
            "key": "item:Trophy22",
            "namespace": "item",
            "internalName": "Trophy22",
            "displayName": "Gladiator",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy23", <DisplayNameModel>{
            "key": "item:Trophy23",
            "namespace": "item",
            "internalName": "Trophy23",
            "displayName": "Heroic Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy24", <DisplayNameModel>{
            "key": "item:Trophy24",
            "namespace": "item",
            "internalName": "Trophy24",
            "displayName": "Nine Dart Finish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:Trophy25", <DisplayNameModel>{
            "key": "item:Trophy25",
            "namespace": "item",
            "internalName": "Trophy25",
            "displayName": "Luckiest Lad",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica0", <DisplayNameModel>{
            "key": "item:TrophyReplica0",
            "namespace": "item",
            "internalName": "TrophyReplica0",
            "displayName": "Replica Trophy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica1", <DisplayNameModel>{
            "key": "item:TrophyReplica1",
            "namespace": "item",
            "internalName": "TrophyReplica1",
            "displayName": "King of Food",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica2", <DisplayNameModel>{
            "key": "item:TrophyReplica2",
            "namespace": "item",
            "internalName": "TrophyReplica2",
            "displayName": "Lucky Lad",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica3", <DisplayNameModel>{
            "key": "item:TrophyReplica3",
            "namespace": "item",
            "internalName": "TrophyReplica3",
            "displayName": "Club Member",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica4", <DisplayNameModel>{
            "key": "item:TrophyReplica4",
            "namespace": "item",
            "internalName": "TrophyReplica4",
            "displayName": "I Made This Game",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica5", <DisplayNameModel>{
            "key": "item:TrophyReplica5",
            "namespace": "item",
            "internalName": "TrophyReplica5",
            "displayName": "Dice Dynamo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica6", <DisplayNameModel>{
            "key": "item:TrophyReplica6",
            "namespace": "item",
            "internalName": "TrophyReplica6",
            "displayName": "Blunder Hero",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica7", <DisplayNameModel>{
            "key": "item:TrophyReplica7",
            "namespace": "item",
            "internalName": "TrophyReplica7",
            "displayName": "Original Gamer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica8", <DisplayNameModel>{
            "key": "item:TrophyReplica8",
            "namespace": "item",
            "internalName": "TrophyReplica8",
            "displayName": "Trailblazer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica9", <DisplayNameModel>{
            "key": "item:TrophyReplica9",
            "namespace": "item",
            "internalName": "TrophyReplica9",
            "displayName": "Ultra Unboxer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica10", <DisplayNameModel>{
            "key": "item:TrophyReplica10",
            "namespace": "item",
            "internalName": "TrophyReplica10",
            "displayName": "Critter Baron",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica11", <DisplayNameModel>{
            "key": "item:TrophyReplica11",
            "namespace": "item",
            "internalName": "TrophyReplica11",
            "displayName": "YumYum Sheriff",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica12", <DisplayNameModel>{
            "key": "item:TrophyReplica12",
            "namespace": "item",
            "internalName": "TrophyReplica12",
            "displayName": "Megalodon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica13", <DisplayNameModel>{
            "key": "item:TrophyReplica13",
            "namespace": "item",
            "internalName": "TrophyReplica13",
            "displayName": "Club Maestro",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica14", <DisplayNameModel>{
            "key": "item:TrophyReplica14",
            "namespace": "item",
            "internalName": "TrophyReplica14",
            "displayName": "Beach Bro",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica15", <DisplayNameModel>{
            "key": "item:TrophyReplica15",
            "namespace": "item",
            "internalName": "TrophyReplica15",
            "displayName": "Frost Prince",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica16", <DisplayNameModel>{
            "key": "item:TrophyReplica16",
            "namespace": "item",
            "internalName": "TrophyReplica16",
            "displayName": "Idle Skiller",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica17", <DisplayNameModel>{
            "key": "item:TrophyReplica17",
            "namespace": "item",
            "internalName": "TrophyReplica17",
            "displayName": "One of the Divine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica18", <DisplayNameModel>{
            "key": "item:TrophyReplica18",
            "namespace": "item",
            "internalName": "TrophyReplica18",
            "displayName": "Master of Nothing",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica19", <DisplayNameModel>{
            "key": "item:TrophyReplica19",
            "namespace": "item",
            "internalName": "TrophyReplica19",
            "displayName": "Nebula Royal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica20", <DisplayNameModel>{
            "key": "item:TrophyReplica20",
            "namespace": "item",
            "internalName": "TrophyReplica20",
            "displayName": "Luckier Lad",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica21", <DisplayNameModel>{
            "key": "item:TrophyReplica21",
            "namespace": "item",
            "internalName": "TrophyReplica21",
            "displayName": "Baller",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica22", <DisplayNameModel>{
            "key": "item:TrophyReplica22",
            "namespace": "item",
            "internalName": "TrophyReplica22",
            "displayName": "Gladiator",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica23", <DisplayNameModel>{
            "key": "item:TrophyReplica23",
            "namespace": "item",
            "internalName": "TrophyReplica23",
            "displayName": "Heroic Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica24", <DisplayNameModel>{
            "key": "item:TrophyReplica24",
            "namespace": "item",
            "internalName": "TrophyReplica24",
            "displayName": "Nine Dart Finish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:TrophyReplica25", <DisplayNameModel>{
            "key": "item:TrophyReplica25",
            "namespace": "item",
            "internalName": "TrophyReplica25",
            "displayName": "Nine Dart Finish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag1", <DisplayNameModel>{
            "key": "item:EquipmentNametag1",
            "namespace": "item",
            "internalName": "EquipmentNametag1",
            "displayName": "Riftwalker Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag2", <DisplayNameModel>{
            "key": "item:EquipmentNametag2",
            "namespace": "item",
            "internalName": "EquipmentNametag2",
            "displayName": "Lava's Awesome Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag3", <DisplayNameModel>{
            "key": "item:EquipmentNametag3",
            "namespace": "item",
            "internalName": "EquipmentNametag3",
            "displayName": "Balling Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag4", <DisplayNameModel>{
            "key": "item:EquipmentNametag4",
            "namespace": "item",
            "internalName": "EquipmentNametag4",
            "displayName": "Vman Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag5", <DisplayNameModel>{
            "key": "item:EquipmentNametag5",
            "namespace": "item",
            "internalName": "EquipmentNametag5",
            "displayName": "Spring Flowers Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag6b", <DisplayNameModel>{
            "key": "item:EquipmentNametag6b",
            "namespace": "item",
            "internalName": "EquipmentNametag6b",
            "displayName": "Trash Tuna Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag7", <DisplayNameModel>{
            "key": "item:EquipmentNametag7",
            "namespace": "item",
            "internalName": "EquipmentNametag7",
            "displayName": "Island Adventurer Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag8", <DisplayNameModel>{
            "key": "item:EquipmentNametag8",
            "namespace": "item",
            "internalName": "EquipmentNametag8",
            "displayName": "Summer Shovel Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag9", <DisplayNameModel>{
            "key": "item:EquipmentNametag9",
            "namespace": "item",
            "internalName": "EquipmentNametag9",
            "displayName": "Falloween Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag10", <DisplayNameModel>{
            "key": "item:EquipmentNametag10",
            "namespace": "item",
            "internalName": "EquipmentNametag10",
            "displayName": "3rd Anniversary IdleOn Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag11", <DisplayNameModel>{
            "key": "item:EquipmentNametag11",
            "namespace": "item",
            "internalName": "EquipmentNametag11",
            "displayName": "Nightshade Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag12", <DisplayNameModel>{
            "key": "item:EquipmentNametag12",
            "namespace": "item",
            "internalName": "EquipmentNametag12",
            "displayName": "Megafeather Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag13", <DisplayNameModel>{
            "key": "item:EquipmentNametag13",
            "namespace": "item",
            "internalName": "EquipmentNametag13",
            "displayName": "Timeless Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag14", <DisplayNameModel>{
            "key": "item:EquipmentNametag14",
            "namespace": "item",
            "internalName": "EquipmentNametag14",
            "displayName": "Snowflake Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag15", <DisplayNameModel>{
            "key": "item:EquipmentNametag15",
            "namespace": "item",
            "internalName": "EquipmentNametag15",
            "displayName": "Frostyman Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag16", <DisplayNameModel>{
            "key": "item:EquipmentNametag16",
            "namespace": "item",
            "internalName": "EquipmentNametag16",
            "displayName": "Lovely Day Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag17", <DisplayNameModel>{
            "key": "item:EquipmentNametag17",
            "namespace": "item",
            "internalName": "EquipmentNametag17",
            "displayName": "Spectacular 4th Year Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag18", <DisplayNameModel>{
            "key": "item:EquipmentNametag18",
            "namespace": "item",
            "internalName": "EquipmentNametag18",
            "displayName": "4th Anniversary IdleOn Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag19", <DisplayNameModel>{
            "key": "item:EquipmentNametag19",
            "namespace": "item",
            "internalName": "EquipmentNametag19",
            "displayName": "Aethermoon Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag20", <DisplayNameModel>{
            "key": "item:EquipmentNametag20",
            "namespace": "item",
            "internalName": "EquipmentNametag20",
            "displayName": "Deadbones Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag21", <DisplayNameModel>{
            "key": "item:EquipmentNametag21",
            "namespace": "item",
            "internalName": "EquipmentNametag21",
            "displayName": "Treasure Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag22", <DisplayNameModel>{
            "key": "item:EquipmentNametag22",
            "namespace": "item",
            "internalName": "EquipmentNametag22",
            "displayName": "Tome Apprentice Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag23", <DisplayNameModel>{
            "key": "item:EquipmentNametag23",
            "namespace": "item",
            "internalName": "EquipmentNametag23",
            "displayName": "Tome Journeyman Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag24", <DisplayNameModel>{
            "key": "item:EquipmentNametag24",
            "namespace": "item",
            "internalName": "EquipmentNametag24",
            "displayName": "Tome Expert Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag25", <DisplayNameModel>{
            "key": "item:EquipmentNametag25",
            "namespace": "item",
            "internalName": "EquipmentNametag25",
            "displayName": "Tome Elite Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag26", <DisplayNameModel>{
            "key": "item:EquipmentNametag26",
            "namespace": "item",
            "internalName": "EquipmentNametag26",
            "displayName": "Tome Pro Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag27", <DisplayNameModel>{
            "key": "item:EquipmentNametag27",
            "namespace": "item",
            "internalName": "EquipmentNametag27",
            "displayName": "Tome Master Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag28", <DisplayNameModel>{
            "key": "item:EquipmentNametag28",
            "namespace": "item",
            "internalName": "EquipmentNametag28",
            "displayName": "Tome Legend Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag29", <DisplayNameModel>{
            "key": "item:EquipmentNametag29",
            "namespace": "item",
            "internalName": "EquipmentNametag29",
            "displayName": "Reliquarium Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag30", <DisplayNameModel>{
            "key": "item:EquipmentNametag30",
            "namespace": "item",
            "internalName": "EquipmentNametag30",
            "displayName": "Cropfall Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag31", <DisplayNameModel>{
            "key": "item:EquipmentNametag31",
            "namespace": "item",
            "internalName": "EquipmentNametag31",
            "displayName": "Gingerbread Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag32", <DisplayNameModel>{
            "key": "item:EquipmentNametag32",
            "namespace": "item",
            "internalName": "EquipmentNametag32",
            "displayName": "Sweet Chocolate Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag33", <DisplayNameModel>{
            "key": "item:EquipmentNametag33",
            "namespace": "item",
            "internalName": "EquipmentNametag33",
            "displayName": "Pot of Gold Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag34", <DisplayNameModel>{
            "key": "item:EquipmentNametag34",
            "namespace": "item",
            "internalName": "EquipmentNametag34",
            "displayName": "Emerald Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag35", <DisplayNameModel>{
            "key": "item:EquipmentNametag35",
            "namespace": "item",
            "internalName": "EquipmentNametag35",
            "displayName": "5th Anniversary IdleOn Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag36", <DisplayNameModel>{
            "key": "item:EquipmentNametag36",
            "namespace": "item",
            "internalName": "EquipmentNametag36",
            "displayName": "Wonderful 5th Year Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag37", <DisplayNameModel>{
            "key": "item:EquipmentNametag37",
            "namespace": "item",
            "internalName": "EquipmentNametag37",
            "displayName": "Grand Egg Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag41", <DisplayNameModel>{
            "key": "item:EquipmentNametag41",
            "namespace": "item",
            "internalName": "EquipmentNametag41",
            "displayName": "All That Glitters Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag42", <DisplayNameModel>{
            "key": "item:EquipmentNametag42",
            "namespace": "item",
            "internalName": "EquipmentNametag42",
            "displayName": "Singed Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag44", <DisplayNameModel>{
            "key": "item:EquipmentNametag44",
            "namespace": "item",
            "internalName": "EquipmentNametag44",
            "displayName": "Spooky Scary Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag45", <DisplayNameModel>{
            "key": "item:EquipmentNametag45",
            "namespace": "item",
            "internalName": "EquipmentNametag45",
            "displayName": "Evermine Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametag46", <DisplayNameModel>{
            "key": "item:EquipmentNametag46",
            "namespace": "item",
            "internalName": "EquipmentNametag46",
            "displayName": "Wreath Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica0", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica0",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica0",
            "displayName": "Replica Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica1", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica1",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica1",
            "displayName": "Riftwalker Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica2", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica2",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica2",
            "displayName": "Lava's Awesome Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica3", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica3",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica3",
            "displayName": "Balling Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica4", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica4",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica4",
            "displayName": "Vman Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica5", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica5",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica5",
            "displayName": "Spring Flowers Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica6", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica6",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica6",
            "displayName": "Trash Tuna Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica7", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica7",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica7",
            "displayName": "Island Adventurer Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica8", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica8",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica8",
            "displayName": "Summer Shovel Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica9", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica9",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica9",
            "displayName": "Falloween Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica10", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica10",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica10",
            "displayName": "3rd Anniversary IdleOn Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica11", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica11",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica11",
            "displayName": "Nightshade Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica12", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica12",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica12",
            "displayName": "Megafeather Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica13", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica13",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica13",
            "displayName": "Timeless Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica14", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica14",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica14",
            "displayName": "Snowflake Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica15", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica15",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica15",
            "displayName": "Frostyman Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica16", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica16",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica16",
            "displayName": "Lovely Day Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica17", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica17",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica17",
            "displayName": "Spectacular 4th Year Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica18", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica18",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica18",
            "displayName": "4th Anniversary IdleOn Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica19", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica19",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica19",
            "displayName": "Aethermoon Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica20", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica20",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica20",
            "displayName": "Deadbones Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica21", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica21",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica21",
            "displayName": "Treasure Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica22", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica22",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica22",
            "displayName": "Tome Apprentice Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica23", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica23",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica23",
            "displayName": "Tome Journeyman Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica24", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica24",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica24",
            "displayName": "Tome Expert Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica25", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica25",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica25",
            "displayName": "Tome Elite Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica26", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica26",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica26",
            "displayName": "Tome Pro Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica27", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica27",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica27",
            "displayName": "Tome Master Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica28", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica28",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica28",
            "displayName": "Tome Legend Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica29", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica29",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica29",
            "displayName": "Reliquarium Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica30", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica30",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica30",
            "displayName": "Cropfall Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica31", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica31",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica31",
            "displayName": "Gingerbread Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica32", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica32",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica32",
            "displayName": "Sweet Chocolate Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica33", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica33",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica33",
            "displayName": "Pot of Gold Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica34", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica34",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica34",
            "displayName": "Emerald Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica35", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica35",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica35",
            "displayName": "5th Anniversary IdleOn Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica36", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica36",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica36",
            "displayName": "Wonderful 5th Year Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica37", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica37",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica37",
            "displayName": "Grand Egg Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica38", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica38",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica38",
            "displayName": "Bronze Tournament Border Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica39", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica39",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica39",
            "displayName": "Silver Tournament Border Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica40", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica40",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica40",
            "displayName": "Gold Tournament Border Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica41", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica41",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica41",
            "displayName": "All That Glitters Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica42", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica42",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica42",
            "displayName": "Singed Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica43", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica43",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica43",
            "displayName": "Tome Immortal Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica44", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica44",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica44",
            "displayName": "Spooky Scary Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica45", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica45",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica45",
            "displayName": "Evermine Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentNametagReplica46", <DisplayNameModel>{
            "key": "item:EquipmentNametagReplica46",
            "namespace": "item",
            "internalName": "EquipmentNametagReplica46",
            "displayName": "Wreath Nametag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats31", <DisplayNameModel>{
            "key": "item:EquipmentHats31",
            "namespace": "item",
            "internalName": "EquipmentHats31",
            "displayName": "Smitty's Bubble Blowing Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats32", <DisplayNameModel>{
            "key": "item:EquipmentHats32",
            "namespace": "item",
            "internalName": "EquipmentHats32",
            "displayName": "Bandit Bob Mask",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats33", <DisplayNameModel>{
            "key": "item:EquipmentHats33",
            "namespace": "item",
            "internalName": "EquipmentHats33",
            "displayName": "Paper Bag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats34", <DisplayNameModel>{
            "key": "item:EquipmentHats34",
            "namespace": "item",
            "internalName": "EquipmentHats34",
            "displayName": "Parasite",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats35", <DisplayNameModel>{
            "key": "item:EquipmentHats35",
            "namespace": "item",
            "internalName": "EquipmentHats35",
            "displayName": "Diamond Horns",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats36", <DisplayNameModel>{
            "key": "item:EquipmentHats36",
            "namespace": "item",
            "internalName": "EquipmentHats36",
            "displayName": "Halloween Pumpkin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats40", <DisplayNameModel>{
            "key": "item:EquipmentHats40",
            "namespace": "item",
            "internalName": "EquipmentHats40",
            "displayName": "Pardoned Turkey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats37", <DisplayNameModel>{
            "key": "item:EquipmentHats37",
            "namespace": "item",
            "internalName": "EquipmentHats37",
            "displayName": "Hotdog Hero",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats38", <DisplayNameModel>{
            "key": "item:EquipmentHats38",
            "namespace": "item",
            "internalName": "EquipmentHats38",
            "displayName": "Invisible Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats46", <DisplayNameModel>{
            "key": "item:EquipmentHats46",
            "namespace": "item",
            "internalName": "EquipmentHats46",
            "displayName": "Strawbiggy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats47", <DisplayNameModel>{
            "key": "item:EquipmentHats47",
            "namespace": "item",
            "internalName": "EquipmentHats47",
            "displayName": "Pop Cat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats48", <DisplayNameModel>{
            "key": "item:EquipmentHats48",
            "namespace": "item",
            "internalName": "EquipmentHats48",
            "displayName": "Dairy Dunk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats49", <DisplayNameModel>{
            "key": "item:EquipmentHats49",
            "namespace": "item",
            "internalName": "EquipmentHats49",
            "displayName": "The Classic",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats50", <DisplayNameModel>{
            "key": "item:EquipmentHats50",
            "namespace": "item",
            "internalName": "EquipmentHats50",
            "displayName": "Green Beanie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats43", <DisplayNameModel>{
            "key": "item:EquipmentHats43",
            "namespace": "item",
            "internalName": "EquipmentHats43",
            "displayName": "Snowman",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats45", <DisplayNameModel>{
            "key": "item:EquipmentHats45",
            "namespace": "item",
            "internalName": "EquipmentHats45",
            "displayName": "Giftmas Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats57", <DisplayNameModel>{
            "key": "item:EquipmentHats57",
            "namespace": "item",
            "internalName": "EquipmentHats57",
            "displayName": "Big Bunny",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats62", <DisplayNameModel>{
            "key": "item:EquipmentHats62",
            "namespace": "item",
            "internalName": "EquipmentHats62",
            "displayName": "Fluffy Ramsy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats65", <DisplayNameModel>{
            "key": "item:EquipmentHats65",
            "namespace": "item",
            "internalName": "EquipmentHats65",
            "displayName": "The Red Boaty",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats69", <DisplayNameModel>{
            "key": "item:EquipmentHats69",
            "namespace": "item",
            "internalName": "EquipmentHats69",
            "displayName": "Giftmas Snoozy Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats80", <DisplayNameModel>{
            "key": "item:EquipmentHats80",
            "namespace": "item",
            "internalName": "EquipmentHats80",
            "displayName": "Corgi Topper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats109", <DisplayNameModel>{
            "key": "item:EquipmentHats109",
            "namespace": "item",
            "internalName": "EquipmentHats109",
            "displayName": "Husky Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats81", <DisplayNameModel>{
            "key": "item:EquipmentHats81",
            "namespace": "item",
            "internalName": "EquipmentHats81",
            "displayName": "Siege Captain Cap",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats82", <DisplayNameModel>{
            "key": "item:EquipmentHats82",
            "namespace": "item",
            "internalName": "EquipmentHats82",
            "displayName": "Ele Sorcerer Pointed Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats85", <DisplayNameModel>{
            "key": "item:EquipmentHats85",
            "namespace": "item",
            "internalName": "EquipmentHats85",
            "displayName": "Bedsheet with Holes",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats86", <DisplayNameModel>{
            "key": "item:EquipmentHats86",
            "namespace": "item",
            "internalName": "EquipmentHats86",
            "displayName": "Carrotman Mask",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats87", <DisplayNameModel>{
            "key": "item:EquipmentHats87",
            "namespace": "item",
            "internalName": "EquipmentHats87",
            "displayName": "Glublin Mask",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats88", <DisplayNameModel>{
            "key": "item:EquipmentHats88",
            "namespace": "item",
            "internalName": "EquipmentHats88",
            "displayName": "Bloque Mask",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats89", <DisplayNameModel>{
            "key": "item:EquipmentHats89",
            "namespace": "item",
            "internalName": "EquipmentHats89",
            "displayName": "Borzoi Topper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats90", <DisplayNameModel>{
            "key": "item:EquipmentHats90",
            "namespace": "item",
            "internalName": "EquipmentHats90",
            "displayName": "Straw Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats91", <DisplayNameModel>{
            "key": "item:EquipmentHats91",
            "namespace": "item",
            "internalName": "EquipmentHats91",
            "displayName": "Wig Bandana",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats92", <DisplayNameModel>{
            "key": "item:EquipmentHats92",
            "namespace": "item",
            "internalName": "EquipmentHats92",
            "displayName": "Funky Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats93", <DisplayNameModel>{
            "key": "item:EquipmentHats93",
            "namespace": "item",
            "internalName": "EquipmentHats93",
            "displayName": "Reinforced Headband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats94", <DisplayNameModel>{
            "key": "item:EquipmentHats94",
            "namespace": "item",
            "internalName": "EquipmentHats94",
            "displayName": "Shogun Helmet",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats95", <DisplayNameModel>{
            "key": "item:EquipmentHats95",
            "namespace": "item",
            "internalName": "EquipmentHats95",
            "displayName": "Gilded Headband",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats96", <DisplayNameModel>{
            "key": "item:EquipmentHats96",
            "namespace": "item",
            "internalName": "EquipmentHats96",
            "displayName": "Bamboo Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats97", <DisplayNameModel>{
            "key": "item:EquipmentHats97",
            "namespace": "item",
            "internalName": "EquipmentHats97",
            "displayName": "Festive Beast Mask",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats98", <DisplayNameModel>{
            "key": "item:EquipmentHats98",
            "namespace": "item",
            "internalName": "EquipmentHats98",
            "displayName": "Heiress Headdress",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats99", <DisplayNameModel>{
            "key": "item:EquipmentHats99",
            "namespace": "item",
            "internalName": "EquipmentHats99",
            "displayName": "Spirited Mane",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats100", <DisplayNameModel>{
            "key": "item:EquipmentHats100",
            "namespace": "item",
            "internalName": "EquipmentHats100",
            "displayName": "Fiery Mane",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats101", <DisplayNameModel>{
            "key": "item:EquipmentHats101",
            "namespace": "item",
            "internalName": "EquipmentHats101",
            "displayName": "Guardian Mane",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats102", <DisplayNameModel>{
            "key": "item:EquipmentHats102",
            "namespace": "item",
            "internalName": "EquipmentHats102",
            "displayName": "Fanned Blossomage",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats103", <DisplayNameModel>{
            "key": "item:EquipmentHats103",
            "namespace": "item",
            "internalName": "EquipmentHats103",
            "displayName": "Dainty Brim",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats104", <DisplayNameModel>{
            "key": "item:EquipmentHats104",
            "namespace": "item",
            "internalName": "EquipmentHats104",
            "displayName": "Charcoal Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats110", <DisplayNameModel>{
            "key": "item:EquipmentHats110",
            "namespace": "item",
            "internalName": "EquipmentHats110",
            "displayName": "Yellow Beanie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats112", <DisplayNameModel>{
            "key": "item:EquipmentHats112",
            "namespace": "item",
            "internalName": "EquipmentHats112",
            "displayName": "Deathbringer Hood of Death",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats113", <DisplayNameModel>{
            "key": "item:EquipmentHats113",
            "namespace": "item",
            "internalName": "EquipmentHats113",
            "displayName": "Pink Beanie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats114", <DisplayNameModel>{
            "key": "item:EquipmentHats114",
            "namespace": "item",
            "internalName": "EquipmentHats114",
            "displayName": "True Crown",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats115", <DisplayNameModel>{
            "key": "item:EquipmentHats115",
            "namespace": "item",
            "internalName": "EquipmentHats115",
            "displayName": "Celebration Mane",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats116", <DisplayNameModel>{
            "key": "item:EquipmentHats116",
            "namespace": "item",
            "internalName": "EquipmentHats116",
            "displayName": "Goldberry",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats117", <DisplayNameModel>{
            "key": "item:EquipmentHats117",
            "namespace": "item",
            "internalName": "EquipmentHats117",
            "displayName": "Orange Beanie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats118", <DisplayNameModel>{
            "key": "item:EquipmentHats118",
            "namespace": "item",
            "internalName": "EquipmentHats118",
            "displayName": "Windwalker Hood",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats120", <DisplayNameModel>{
            "key": "item:EquipmentHats120",
            "namespace": "item",
            "internalName": "EquipmentHats120",
            "displayName": "Umbrella Brim",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats121", <DisplayNameModel>{
            "key": "item:EquipmentHats121",
            "namespace": "item",
            "internalName": "EquipmentHats121",
            "displayName": "Bloo Creamer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats122", <DisplayNameModel>{
            "key": "item:EquipmentHats122",
            "namespace": "item",
            "internalName": "EquipmentHats122",
            "displayName": "Arcanist Crown",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats124", <DisplayNameModel>{
            "key": "item:EquipmentHats124",
            "namespace": "item",
            "internalName": "EquipmentHats124",
            "displayName": "Alpine Beanie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats125", <DisplayNameModel>{
            "key": "item:EquipmentHats125",
            "namespace": "item",
            "internalName": "EquipmentHats125",
            "displayName": "Rudolph Antlers",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats126", <DisplayNameModel>{
            "key": "item:EquipmentHats126",
            "namespace": "item",
            "internalName": "EquipmentHats126",
            "displayName": "Helper Elf Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats127", <DisplayNameModel>{
            "key": "item:EquipmentHats127",
            "namespace": "item",
            "internalName": "EquipmentHats127",
            "displayName": "Seal Team Skipper Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats128", <DisplayNameModel>{
            "key": "item:EquipmentHats128",
            "namespace": "item",
            "internalName": "EquipmentHats128",
            "displayName": "Lovely Top Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats129", <DisplayNameModel>{
            "key": "item:EquipmentHats129",
            "namespace": "item",
            "internalName": "EquipmentHats129",
            "displayName": "Polkadot Beanie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats130", <DisplayNameModel>{
            "key": "item:EquipmentHats130",
            "namespace": "item",
            "internalName": "EquipmentHats130",
            "displayName": "Leprechaun Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats131", <DisplayNameModel>{
            "key": "item:EquipmentHats131",
            "namespace": "item",
            "internalName": "EquipmentHats131",
            "displayName": "Lucky Ducky Brim",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats132", <DisplayNameModel>{
            "key": "item:EquipmentHats132",
            "namespace": "item",
            "internalName": "EquipmentHats132",
            "displayName": "Time Traveler Top Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats133", <DisplayNameModel>{
            "key": "item:EquipmentHats133",
            "namespace": "item",
            "internalName": "EquipmentHats133",
            "displayName": "Native Headdress",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats134", <DisplayNameModel>{
            "key": "item:EquipmentHats134",
            "namespace": "item",
            "internalName": "EquipmentHats134",
            "displayName": "Starry Hairpins",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats135", <DisplayNameModel>{
            "key": "item:EquipmentHats135",
            "namespace": "item",
            "internalName": "EquipmentHats135",
            "displayName": "Blonde Hairpiece",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats139", <DisplayNameModel>{
            "key": "item:EquipmentHats139",
            "namespace": "item",
            "internalName": "EquipmentHats139",
            "displayName": "Sun Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats140", <DisplayNameModel>{
            "key": "item:EquipmentHats140",
            "namespace": "item",
            "internalName": "EquipmentHats140",
            "displayName": "Legion Commander Bicorne",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats141", <DisplayNameModel>{
            "key": "item:EquipmentHats141",
            "namespace": "item",
            "internalName": "EquipmentHats141",
            "displayName": "Fudd Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats145", <DisplayNameModel>{
            "key": "item:EquipmentHats145",
            "namespace": "item",
            "internalName": "EquipmentHats145",
            "displayName": "Witch Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats146", <DisplayNameModel>{
            "key": "item:EquipmentHats146",
            "namespace": "item",
            "internalName": "EquipmentHats146",
            "displayName": "Stiltmole Mask",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats147", <DisplayNameModel>{
            "key": "item:EquipmentHats147",
            "namespace": "item",
            "internalName": "EquipmentHats147",
            "displayName": "Warlock Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats152", <DisplayNameModel>{
            "key": "item:EquipmentHats152",
            "namespace": "item",
            "internalName": "EquipmentHats152",
            "displayName": "Diggy Diggy Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats153", <DisplayNameModel>{
            "key": "item:EquipmentHats153",
            "namespace": "item",
            "internalName": "EquipmentHats153",
            "displayName": "Comfy Fur Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats136", <DisplayNameModel>{
            "key": "item:EquipmentHats136",
            "namespace": "item",
            "internalName": "EquipmentHats136",
            "displayName": "Bronze Tournament Spike Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats137", <DisplayNameModel>{
            "key": "item:EquipmentHats137",
            "namespace": "item",
            "internalName": "EquipmentHats137",
            "displayName": "Silver Tournament Spike Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats138", <DisplayNameModel>{
            "key": "item:EquipmentHats138",
            "namespace": "item",
            "internalName": "EquipmentHats138",
            "displayName": "Gold Tournament Spike Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats142", <DisplayNameModel>{
            "key": "item:EquipmentHats142",
            "namespace": "item",
            "internalName": "EquipmentHats142",
            "displayName": "Bronze Tournament Wrapped Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats143", <DisplayNameModel>{
            "key": "item:EquipmentHats143",
            "namespace": "item",
            "internalName": "EquipmentHats143",
            "displayName": "Silver Tournament Wrapped Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats144", <DisplayNameModel>{
            "key": "item:EquipmentHats144",
            "namespace": "item",
            "internalName": "EquipmentHats144",
            "displayName": "Gold Tournament Wrapped Hat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats148", <DisplayNameModel>{
            "key": "item:EquipmentHats148",
            "namespace": "item",
            "internalName": "EquipmentHats148",
            "displayName": "Bronze Tournament Conehead",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats149", <DisplayNameModel>{
            "key": "item:EquipmentHats149",
            "namespace": "item",
            "internalName": "EquipmentHats149",
            "displayName": "Silver Tournament Conehead",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats150", <DisplayNameModel>{
            "key": "item:EquipmentHats150",
            "namespace": "item",
            "internalName": "EquipmentHats150",
            "displayName": "Gold Tournament Conehead",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats154", <DisplayNameModel>{
            "key": "item:EquipmentHats154",
            "namespace": "item",
            "internalName": "EquipmentHats154",
            "displayName": "Bronze Tournament Honker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats155", <DisplayNameModel>{
            "key": "item:EquipmentHats155",
            "namespace": "item",
            "internalName": "EquipmentHats155",
            "displayName": "Silver Tournament Honker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:EquipmentHats156", <DisplayNameModel>{
            "key": "item:EquipmentHats156",
            "namespace": "item",
            "internalName": "EquipmentHats156",
            "displayName": "Gold Tournament Honker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGenh", <DisplayNameModel>{
            "key": "item:RGenh",
            "namespace": "item",
            "internalName": "RGenh",
            "displayName": "Parchment of Enchantment",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGenhB", <DisplayNameModel>{
            "key": "item:RGenhB",
            "namespace": "item",
            "internalName": "RGenhB",
            "displayName": "Parchment of Cease and Desist",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGshard0", <DisplayNameModel>{
            "key": "item:RGshard0",
            "namespace": "item",
            "internalName": "RGshard0",
            "displayName": "Leafy Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGshard1", <DisplayNameModel>{
            "key": "item:RGshard1",
            "namespace": "item",
            "internalName": "RGshard1",
            "displayName": "Sandy Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGshard2", <DisplayNameModel>{
            "key": "item:RGshard2",
            "namespace": "item",
            "internalName": "RGshard2",
            "displayName": "Frosty Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGshard3", <DisplayNameModel>{
            "key": "item:RGshard3",
            "namespace": "item",
            "internalName": "RGshard3",
            "displayName": "Sparkly Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGshard4", <DisplayNameModel>{
            "key": "item:RGshard4",
            "namespace": "item",
            "internalName": "RGshard4",
            "displayName": "Toasty Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGshard5", <DisplayNameModel>{
            "key": "item:RGshard5",
            "namespace": "item",
            "internalName": "RGshard5",
            "displayName": "Wispy Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGshard6", <DisplayNameModel>{
            "key": "item:RGshard6",
            "namespace": "item",
            "internalName": "RGshard6",
            "displayName": "Briny Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("item:RGshard7", <DisplayNameModel>{
            "key": "item:RGshard7",
            "namespace": "item",
            "internalName": "RGshard7",
            "displayName": "NoNotYety Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ForgeA", <DisplayNameModel>{
            "key": "monster:ForgeA",
            "namespace": "monster",
            "internalName": "ForgeA",
            "displayName": "Fire Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ForgeB", <DisplayNameModel>{
            "key": "monster:ForgeB",
            "namespace": "monster",
            "internalName": "ForgeB",
            "displayName": "Cinder Forge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bandit_Bob", <DisplayNameModel>{
            "key": "monster:Bandit_Bob",
            "namespace": "monster",
            "internalName": "Bandit_Bob",
            "displayName": "Bandit Bob",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SoulCard1", <DisplayNameModel>{
            "key": "monster:SoulCard1",
            "namespace": "monster",
            "internalName": "SoulCard1",
            "displayName": "Forest Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SoulCard2", <DisplayNameModel>{
            "key": "monster:SoulCard2",
            "namespace": "monster",
            "internalName": "SoulCard2",
            "displayName": "Dune Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SoulCard3", <DisplayNameModel>{
            "key": "monster:SoulCard3",
            "namespace": "monster",
            "internalName": "SoulCard3",
            "displayName": "Rooted Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SoulCard4", <DisplayNameModel>{
            "key": "monster:SoulCard4",
            "namespace": "monster",
            "internalName": "SoulCard4",
            "displayName": "Frigid Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SoulCard5", <DisplayNameModel>{
            "key": "monster:SoulCard5",
            "namespace": "monster",
            "internalName": "SoulCard5",
            "displayName": "Squishy Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SoulCard6", <DisplayNameModel>{
            "key": "monster:SoulCard6",
            "namespace": "monster",
            "internalName": "SoulCard6",
            "displayName": "Oozie Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SoulCard7", <DisplayNameModel>{
            "key": "monster:SoulCard7",
            "namespace": "monster",
            "internalName": "SoulCard7",
            "displayName": "Breezy Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SoulCard8", <DisplayNameModel>{
            "key": "monster:SoulCard8",
            "namespace": "monster",
            "internalName": "SoulCard8",
            "displayName": "Deepsea Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard1", <DisplayNameModel>{
            "key": "monster:CritterCard1",
            "namespace": "monster",
            "internalName": "CritterCard1",
            "displayName": "Froge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard2", <DisplayNameModel>{
            "key": "monster:CritterCard2",
            "namespace": "monster",
            "internalName": "CritterCard2",
            "displayName": "Crabbo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard3", <DisplayNameModel>{
            "key": "monster:CritterCard3",
            "namespace": "monster",
            "internalName": "CritterCard3",
            "displayName": "Scorpie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard4", <DisplayNameModel>{
            "key": "monster:CritterCard4",
            "namespace": "monster",
            "internalName": "CritterCard4",
            "displayName": "Mousey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard5", <DisplayNameModel>{
            "key": "monster:CritterCard5",
            "namespace": "monster",
            "internalName": "CritterCard5",
            "displayName": "Owlio",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard6", <DisplayNameModel>{
            "key": "monster:CritterCard6",
            "namespace": "monster",
            "internalName": "CritterCard6",
            "displayName": "Pingy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard7", <DisplayNameModel>{
            "key": "monster:CritterCard7",
            "namespace": "monster",
            "internalName": "CritterCard7",
            "displayName": "Bunny",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard8", <DisplayNameModel>{
            "key": "monster:CritterCard8",
            "namespace": "monster",
            "internalName": "CritterCard8",
            "displayName": "Dung Beat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard9", <DisplayNameModel>{
            "key": "monster:CritterCard9",
            "namespace": "monster",
            "internalName": "CritterCard9",
            "displayName": "Honker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard10", <DisplayNameModel>{
            "key": "monster:CritterCard10",
            "namespace": "monster",
            "internalName": "CritterCard10",
            "displayName": "Blobfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:CritterCard11", <DisplayNameModel>{
            "key": "monster:CritterCard11",
            "namespace": "monster",
            "internalName": "CritterCard11",
            "displayName": "Tuttle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Cooking", <DisplayNameModel>{
            "key": "monster:Cooking",
            "namespace": "monster",
            "internalName": "Cooking",
            "displayName": "Cooking",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Laboratory", <DisplayNameModel>{
            "key": "monster:Laboratory",
            "namespace": "monster",
            "internalName": "Laboratory",
            "displayName": "Laboratory",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Divinity", <DisplayNameModel>{
            "key": "monster:Divinity",
            "namespace": "monster",
            "internalName": "Divinity",
            "displayName": "Divinity",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:riftAll", <DisplayNameModel>{
            "key": "monster:riftAll",
            "namespace": "monster",
            "internalName": "riftAll",
            "displayName": "The Rift",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rift1", <DisplayNameModel>{
            "key": "monster:rift1",
            "namespace": "monster",
            "internalName": "rift1",
            "displayName": "Rift Spooker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rift2", <DisplayNameModel>{
            "key": "monster:rift2",
            "namespace": "monster",
            "internalName": "rift2",
            "displayName": "Rift Slug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rift3", <DisplayNameModel>{
            "key": "monster:rift3",
            "namespace": "monster",
            "internalName": "rift3",
            "displayName": "Rift Jocund",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rift4", <DisplayNameModel>{
            "key": "monster:rift4",
            "namespace": "monster",
            "internalName": "rift4",
            "displayName": "Rift Hivemind",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rift5", <DisplayNameModel>{
            "key": "monster:rift5",
            "namespace": "monster",
            "internalName": "rift5",
            "displayName": "Rift Stalker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogP", <DisplayNameModel>{
            "key": "monster:frogP",
            "namespace": "monster",
            "internalName": "frogP",
            "displayName": "Poisonic Frog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogNest", <DisplayNameModel>{
            "key": "monster:frogNest",
            "namespace": "monster",
            "internalName": "frogNest",
            "displayName": "Frog Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogD", <DisplayNameModel>{
            "key": "monster:frogD",
            "namespace": "monster",
            "internalName": "frogD",
            "displayName": "Globohopper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogY", <DisplayNameModel>{
            "key": "monster:frogY",
            "namespace": "monster",
            "internalName": "frogY",
            "displayName": "King Frog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogR", <DisplayNameModel>{
            "key": "monster:frogR",
            "namespace": "monster",
            "internalName": "frogR",
            "displayName": "Lava Slimer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogW", <DisplayNameModel>{
            "key": "monster:frogW",
            "namespace": "monster",
            "internalName": "frogW",
            "displayName": "Chromatium Frog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogGG", <DisplayNameModel>{
            "key": "monster:frogGG",
            "namespace": "monster",
            "internalName": "frogGG",
            "displayName": "Eldritch Croaker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogGR", <DisplayNameModel>{
            "key": "monster:frogGR",
            "namespace": "monster",
            "internalName": "frogGR",
            "displayName": "Grandfrogger",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogGR2", <DisplayNameModel>{
            "key": "monster:frogGR2",
            "namespace": "monster",
            "internalName": "frogGR2",
            "displayName": "Rotting Grandfrogger",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogGR3", <DisplayNameModel>{
            "key": "monster:frogGR3",
            "namespace": "monster",
            "internalName": "frogGR3",
            "displayName": "Forlorn Grandfrogger",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogGR4", <DisplayNameModel>{
            "key": "monster:frogGR4",
            "namespace": "monster",
            "internalName": "frogGR4",
            "displayName": "Vengeful Grandfrogger",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Meteor", <DisplayNameModel>{
            "key": "monster:Meteor",
            "namespace": "monster",
            "internalName": "Meteor",
            "displayName": "Fallen Meteor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rocky", <DisplayNameModel>{
            "key": "monster:rocky",
            "namespace": "monster",
            "internalName": "rocky",
            "displayName": "Grumblo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:cactus", <DisplayNameModel>{
            "key": "monster:cactus",
            "namespace": "monster",
            "internalName": "cactus",
            "displayName": "Cactopunk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:totem", <DisplayNameModel>{
            "key": "monster:totem",
            "namespace": "monster",
            "internalName": "totem",
            "displayName": "Lazlo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:target", <DisplayNameModel>{
            "key": "monster:target",
            "namespace": "monster",
            "internalName": "target",
            "displayName": "Target",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:steakR", <DisplayNameModel>{
            "key": "monster:steakR",
            "namespace": "monster",
            "internalName": "steakR",
            "displayName": "Beefie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:potatoB", <DisplayNameModel>{
            "key": "monster:potatoB",
            "namespace": "monster",
            "internalName": "potatoB",
            "displayName": "Crescent Spud",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snakeZ", <DisplayNameModel>{
            "key": "monster:snakeZ",
            "namespace": "monster",
            "internalName": "snakeZ",
            "displayName": "Snakenhotep",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snakeZ2", <DisplayNameModel>{
            "key": "monster:snakeZ2",
            "namespace": "monster",
            "internalName": "snakeZ2",
            "displayName": "Enraged Snakenhotep",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snakeZ3", <DisplayNameModel>{
            "key": "monster:snakeZ3",
            "namespace": "monster",
            "internalName": "snakeZ3",
            "displayName": "Inevitable Snakenhotep",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:iceknight", <DisplayNameModel>{
            "key": "monster:iceknight",
            "namespace": "monster",
            "internalName": "iceknight",
            "displayName": "Ice Guard",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:iceBossZ", <DisplayNameModel>{
            "key": "monster:iceBossZ",
            "namespace": "monster",
            "internalName": "iceBossZ",
            "displayName": "Glaciaxus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:iceBossZ2", <DisplayNameModel>{
            "key": "monster:iceBossZ2",
            "namespace": "monster",
            "internalName": "iceBossZ2",
            "displayName": "Golden Glaciaxus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:iceBossZ3", <DisplayNameModel>{
            "key": "monster:iceBossZ3",
            "namespace": "monster",
            "internalName": "iceBossZ3",
            "displayName": "Caustic Glaciaxus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Crystal0", <DisplayNameModel>{
            "key": "monster:Crystal0",
            "namespace": "monster",
            "internalName": "Crystal0",
            "displayName": "Crystal Carrot",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Crystal1", <DisplayNameModel>{
            "key": "monster:Crystal1",
            "namespace": "monster",
            "internalName": "Crystal1",
            "displayName": "Crystal Crabal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Crystal2", <DisplayNameModel>{
            "key": "monster:Crystal2",
            "namespace": "monster",
            "internalName": "Crystal2",
            "displayName": "Crystal Cattle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Crystal3", <DisplayNameModel>{
            "key": "monster:Crystal3",
            "namespace": "monster",
            "internalName": "Crystal3",
            "displayName": "Crystal Custard",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Crystal4", <DisplayNameModel>{
            "key": "monster:Crystal4",
            "namespace": "monster",
            "internalName": "Crystal4",
            "displayName": "Crystal Capybara",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Crystal5", <DisplayNameModel>{
            "key": "monster:Crystal5",
            "namespace": "monster",
            "internalName": "Crystal5",
            "displayName": "Crystal Candalight",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Crystal6", <DisplayNameModel>{
            "key": "monster:Crystal6",
            "namespace": "monster",
            "internalName": "Crystal6",
            "displayName": "Crystal Cuttlefish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mushG", <DisplayNameModel>{
            "key": "monster:mushG",
            "namespace": "monster",
            "internalName": "mushG",
            "displayName": "Green Mushroom",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogG", <DisplayNameModel>{
            "key": "monster:frogG",
            "namespace": "monster",
            "internalName": "frogG",
            "displayName": "Frog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:beanG", <DisplayNameModel>{
            "key": "monster:beanG",
            "namespace": "monster",
            "internalName": "beanG",
            "displayName": "Bored Bean",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:slimeG", <DisplayNameModel>{
            "key": "monster:slimeG",
            "namespace": "monster",
            "internalName": "slimeG",
            "displayName": "Slime",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snakeG", <DisplayNameModel>{
            "key": "monster:snakeG",
            "namespace": "monster",
            "internalName": "snakeG",
            "displayName": "Baby Boa",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:carrotO", <DisplayNameModel>{
            "key": "monster:carrotO",
            "namespace": "monster",
            "internalName": "carrotO",
            "displayName": "Carrotman",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:goblinG", <DisplayNameModel>{
            "key": "monster:goblinG",
            "namespace": "monster",
            "internalName": "goblinG",
            "displayName": "Glublin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:plank", <DisplayNameModel>{
            "key": "monster:plank",
            "namespace": "monster",
            "internalName": "plank",
            "displayName": "Wode Board",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:frogBIG", <DisplayNameModel>{
            "key": "monster:frogBIG",
            "namespace": "monster",
            "internalName": "frogBIG",
            "displayName": "Gigafrog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:branch", <DisplayNameModel>{
            "key": "monster:branch",
            "namespace": "monster",
            "internalName": "branch",
            "displayName": "Walking Stick",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:acorn", <DisplayNameModel>{
            "key": "monster:acorn",
            "namespace": "monster",
            "internalName": "acorn",
            "displayName": "Nutto",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mushW", <DisplayNameModel>{
            "key": "monster:mushW",
            "namespace": "monster",
            "internalName": "mushW",
            "displayName": "Wood Mushroom",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:poopSmall", <DisplayNameModel>{
            "key": "monster:poopSmall",
            "namespace": "monster",
            "internalName": "poopSmall",
            "displayName": "Poop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ratB", <DisplayNameModel>{
            "key": "monster:ratB",
            "namespace": "monster",
            "internalName": "ratB",
            "displayName": "Rat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:poopD", <DisplayNameModel>{
            "key": "monster:poopD",
            "namespace": "monster",
            "internalName": "poopD",
            "displayName": "Boop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rockG", <DisplayNameModel>{
            "key": "monster:rockG",
            "namespace": "monster",
            "internalName": "rockG",
            "displayName": "Healing Rune",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rockB", <DisplayNameModel>{
            "key": "monster:rockB",
            "namespace": "monster",
            "internalName": "rockB",
            "displayName": "Shielding Rune",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:rockS", <DisplayNameModel>{
            "key": "monster:rockS",
            "namespace": "monster",
            "internalName": "rockS",
            "displayName": "Skeleton Rune",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:jarSand", <DisplayNameModel>{
            "key": "monster:jarSand",
            "namespace": "monster",
            "internalName": "jarSand",
            "displayName": "Sandy Pot",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mimicA", <DisplayNameModel>{
            "key": "monster:mimicA",
            "namespace": "monster",
            "internalName": "mimicA",
            "displayName": "Mimic",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:crabcake", <DisplayNameModel>{
            "key": "monster:crabcake",
            "namespace": "monster",
            "internalName": "crabcake",
            "displayName": "Crabcake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:coconut", <DisplayNameModel>{
            "key": "monster:coconut",
            "namespace": "monster",
            "internalName": "coconut",
            "displayName": "Mafioso",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:sandcastle", <DisplayNameModel>{
            "key": "monster:sandcastle",
            "namespace": "monster",
            "internalName": "sandcastle",
            "displayName": "Sand Castle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:pincermin", <DisplayNameModel>{
            "key": "monster:pincermin",
            "namespace": "monster",
            "internalName": "pincermin",
            "displayName": "Pincermin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:potato", <DisplayNameModel>{
            "key": "monster:potato",
            "namespace": "monster",
            "internalName": "potato",
            "displayName": "Mashed Potato",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:steak", <DisplayNameModel>{
            "key": "monster:steak",
            "namespace": "monster",
            "internalName": "steak",
            "displayName": "Tyson",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:moonman", <DisplayNameModel>{
            "key": "monster:moonman",
            "namespace": "monster",
            "internalName": "moonman",
            "displayName": "Moonmoon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:sandgiant", <DisplayNameModel>{
            "key": "monster:sandgiant",
            "namespace": "monster",
            "internalName": "sandgiant",
            "displayName": "Sand Giant",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snailZ", <DisplayNameModel>{
            "key": "monster:snailZ",
            "namespace": "monster",
            "internalName": "snailZ",
            "displayName": "Snelbie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:sheep", <DisplayNameModel>{
            "key": "monster:sheep",
            "namespace": "monster",
            "internalName": "sheep",
            "displayName": "Sheepie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:flake", <DisplayNameModel>{
            "key": "monster:flake",
            "namespace": "monster",
            "internalName": "flake",
            "displayName": "Frost Flake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:stache", <DisplayNameModel>{
            "key": "monster:stache",
            "namespace": "monster",
            "internalName": "stache",
            "displayName": "Sir Stache",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ram", <DisplayNameModel>{
            "key": "monster:ram",
            "namespace": "monster",
            "internalName": "ram",
            "displayName": "Dedotated Ram",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:bloque", <DisplayNameModel>{
            "key": "monster:bloque",
            "namespace": "monster",
            "internalName": "bloque",
            "displayName": "Bloque",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mamoth", <DisplayNameModel>{
            "key": "monster:mamoth",
            "namespace": "monster",
            "internalName": "mamoth",
            "displayName": "Mamooth",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snowball", <DisplayNameModel>{
            "key": "monster:snowball",
            "namespace": "monster",
            "internalName": "snowball",
            "displayName": "Snowman",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:penguin", <DisplayNameModel>{
            "key": "monster:penguin",
            "namespace": "monster",
            "internalName": "penguin",
            "displayName": "Penguin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:thermostat", <DisplayNameModel>{
            "key": "monster:thermostat",
            "namespace": "monster",
            "internalName": "thermostat",
            "displayName": "Thermister",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:glass", <DisplayNameModel>{
            "key": "monster:glass",
            "namespace": "monster",
            "internalName": "glass",
            "displayName": "Quenchie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snakeB", <DisplayNameModel>{
            "key": "monster:snakeB",
            "namespace": "monster",
            "internalName": "snakeB",
            "displayName": "Cryosnake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:speaker", <DisplayNameModel>{
            "key": "monster:speaker",
            "namespace": "monster",
            "internalName": "speaker",
            "displayName": "Bop Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:eye", <DisplayNameModel>{
            "key": "monster:eye",
            "namespace": "monster",
            "internalName": "eye",
            "displayName": "Neyeptune",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Iceball", <DisplayNameModel>{
            "key": "monster:Iceball",
            "namespace": "monster",
            "internalName": "Iceball",
            "displayName": "Ice Ball",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mushP", <DisplayNameModel>{
            "key": "monster:mushP",
            "namespace": "monster",
            "internalName": "mushP",
            "displayName": "Purp Mushroom",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4a2", <DisplayNameModel>{
            "key": "monster:w4a2",
            "namespace": "monster",
            "internalName": "w4a2",
            "displayName": "TV",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4a3", <DisplayNameModel>{
            "key": "monster:w4a3",
            "namespace": "monster",
            "internalName": "w4a3",
            "displayName": "Donut",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:demonP", <DisplayNameModel>{
            "key": "monster:demonP",
            "namespace": "monster",
            "internalName": "demonP",
            "displayName": "Demon Genie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4b2", <DisplayNameModel>{
            "key": "monster:w4b2",
            "namespace": "monster",
            "internalName": "w4b2",
            "displayName": "Soda Can",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4b1", <DisplayNameModel>{
            "key": "monster:w4b1",
            "namespace": "monster",
            "internalName": "w4b1",
            "displayName": "Flying Worm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4b3", <DisplayNameModel>{
            "key": "monster:w4b3",
            "namespace": "monster",
            "internalName": "w4b3",
            "displayName": "Gelatinous Cuboid",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4b4", <DisplayNameModel>{
            "key": "monster:w4b4",
            "namespace": "monster",
            "internalName": "w4b4",
            "displayName": "Choccie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4b5", <DisplayNameModel>{
            "key": "monster:w4b5",
            "namespace": "monster",
            "internalName": "w4b5",
            "displayName": "Biggole Wurm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4c1", <DisplayNameModel>{
            "key": "monster:w4c1",
            "namespace": "monster",
            "internalName": "w4c1",
            "displayName": "Clammie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4c2", <DisplayNameModel>{
            "key": "monster:w4c2",
            "namespace": "monster",
            "internalName": "w4c2",
            "displayName": "Octodar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4c3", <DisplayNameModel>{
            "key": "monster:w4c3",
            "namespace": "monster",
            "internalName": "w4c3",
            "displayName": "Flombeige",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4c4", <DisplayNameModel>{
            "key": "monster:w4c4",
            "namespace": "monster",
            "internalName": "w4c4",
            "displayName": "Stilted Seeker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5a1", <DisplayNameModel>{
            "key": "monster:w5a1",
            "namespace": "monster",
            "internalName": "w5a1",
            "displayName": "Suggma",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5a2", <DisplayNameModel>{
            "key": "monster:w5a2",
            "namespace": "monster",
            "internalName": "w5a2",
            "displayName": "Maccie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5a3", <DisplayNameModel>{
            "key": "monster:w5a3",
            "namespace": "monster",
            "internalName": "w5a3",
            "displayName": "Mister Brightside",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5a4", <DisplayNameModel>{
            "key": "monster:w5a4",
            "namespace": "monster",
            "internalName": "w5a4",
            "displayName": "Cheese Nub",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5a5", <DisplayNameModel>{
            "key": "monster:w5a5",
            "namespace": "monster",
            "internalName": "w5a5",
            "displayName": "Stiltmole",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5b1", <DisplayNameModel>{
            "key": "monster:w5b1",
            "namespace": "monster",
            "internalName": "w5b1",
            "displayName": "Molti",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5b2", <DisplayNameModel>{
            "key": "monster:w5b2",
            "namespace": "monster",
            "internalName": "w5b2",
            "displayName": "Purgatory Stalker",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5b3", <DisplayNameModel>{
            "key": "monster:w5b3",
            "namespace": "monster",
            "internalName": "w5b3",
            "displayName": "Citringe",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5b4", <DisplayNameModel>{
            "key": "monster:w5b4",
            "namespace": "monster",
            "internalName": "w5b4",
            "displayName": "Lampar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5b5", <DisplayNameModel>{
            "key": "monster:w5b5",
            "namespace": "monster",
            "internalName": "w5b5",
            "displayName": "Fire Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5b6", <DisplayNameModel>{
            "key": "monster:w5b6",
            "namespace": "monster",
            "internalName": "w5b6",
            "displayName": "Biggole Mole",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5c1", <DisplayNameModel>{
            "key": "monster:w5c1",
            "namespace": "monster",
            "internalName": "w5c1",
            "displayName": "Crawler",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5c2", <DisplayNameModel>{
            "key": "monster:w5c2",
            "namespace": "monster",
            "internalName": "w5c2",
            "displayName": "Tremor Wurm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6a1", <DisplayNameModel>{
            "key": "monster:w6a1",
            "namespace": "monster",
            "internalName": "w6a1",
            "displayName": "Sprout Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6a2", <DisplayNameModel>{
            "key": "monster:w6a2",
            "namespace": "monster",
            "internalName": "w6a2",
            "displayName": "Ricecake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6a3", <DisplayNameModel>{
            "key": "monster:w6a3",
            "namespace": "monster",
            "internalName": "w6a3",
            "displayName": "River Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6a4", <DisplayNameModel>{
            "key": "monster:w6a4",
            "namespace": "monster",
            "internalName": "w6a4",
            "displayName": "Baby Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6a5", <DisplayNameModel>{
            "key": "monster:w6a5",
            "namespace": "monster",
            "internalName": "w6a5",
            "displayName": "Woodlin Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6b1", <DisplayNameModel>{
            "key": "monster:w6b1",
            "namespace": "monster",
            "internalName": "w6b1",
            "displayName": "Bamboo Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6b2", <DisplayNameModel>{
            "key": "monster:w6b2",
            "namespace": "monster",
            "internalName": "w6b2",
            "displayName": "Lantern Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6b3", <DisplayNameModel>{
            "key": "monster:w6b3",
            "namespace": "monster",
            "internalName": "w6b3",
            "displayName": "Mama Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6b4", <DisplayNameModel>{
            "key": "monster:w6b4",
            "namespace": "monster",
            "internalName": "w6b4",
            "displayName": "Leek Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6c1", <DisplayNameModel>{
            "key": "monster:w6c1",
            "namespace": "monster",
            "internalName": "w6c1",
            "displayName": "Ceramic Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6c2", <DisplayNameModel>{
            "key": "monster:w6c2",
            "namespace": "monster",
            "internalName": "w6c2",
            "displayName": "Skydoggie Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6d1", <DisplayNameModel>{
            "key": "monster:w6d1",
            "namespace": "monster",
            "internalName": "w6d1",
            "displayName": "Royal Egg",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6d2", <DisplayNameModel>{
            "key": "monster:w6d2",
            "namespace": "monster",
            "internalName": "w6d2",
            "displayName": "Minichief Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6d3", <DisplayNameModel>{
            "key": "monster:w6d3",
            "namespace": "monster",
            "internalName": "w6d3",
            "displayName": "Samurai Guardian",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:caveA", <DisplayNameModel>{
            "key": "monster:caveA",
            "namespace": "monster",
            "internalName": "caveA",
            "displayName": "Demon Hound",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:caveB", <DisplayNameModel>{
            "key": "monster:caveB",
            "namespace": "monster",
            "internalName": "caveB",
            "displayName": "Gloomie Mushroom",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:caveC", <DisplayNameModel>{
            "key": "monster:caveC",
            "namespace": "monster",
            "internalName": "caveC",
            "displayName": "Ancient Golem",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:caveD", <DisplayNameModel>{
            "key": "monster:caveD",
            "namespace": "monster",
            "internalName": "caveD",
            "displayName": "Crystal Glunko",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:reindeer", <DisplayNameModel>{
            "key": "monster:reindeer",
            "namespace": "monster",
            "internalName": "reindeer",
            "displayName": "Spirit Reindeer",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a1", <DisplayNameModel>{
            "key": "monster:w7a1",
            "namespace": "monster",
            "internalName": "w7a1",
            "displayName": "Equinox Broadbass",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a2", <DisplayNameModel>{
            "key": "monster:w7a2",
            "namespace": "monster",
            "internalName": "w7a2",
            "displayName": "Doodlefish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a3", <DisplayNameModel>{
            "key": "monster:w7a3",
            "namespace": "monster",
            "internalName": "w7a3",
            "displayName": "Eamsy Earl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a4", <DisplayNameModel>{
            "key": "monster:w7a4",
            "namespace": "monster",
            "internalName": "w7a4",
            "displayName": "Shellslug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a5", <DisplayNameModel>{
            "key": "monster:w7a5",
            "namespace": "monster",
            "internalName": "w7a5",
            "displayName": "Balloonfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a6", <DisplayNameModel>{
            "key": "monster:w7a6",
            "namespace": "monster",
            "internalName": "w7a6",
            "displayName": "Noble Clam",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a7", <DisplayNameModel>{
            "key": "monster:w7a7",
            "namespace": "monster",
            "internalName": "w7a7",
            "displayName": "Litterfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a8", <DisplayNameModel>{
            "key": "monster:w7a8",
            "namespace": "monster",
            "internalName": "w7a8",
            "displayName": "Pufferblob",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a10", <DisplayNameModel>{
            "key": "monster:w7a10",
            "namespace": "monster",
            "internalName": "w7a10",
            "displayName": "Spearfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a9", <DisplayNameModel>{
            "key": "monster:w7a9",
            "namespace": "monster",
            "internalName": "w7a9",
            "displayName": "Demonblub",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a11", <DisplayNameModel>{
            "key": "monster:w7a11",
            "namespace": "monster",
            "internalName": "w7a11",
            "displayName": "Coralcave Crab",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7a12", <DisplayNameModel>{
            "key": "monster:w7a12",
            "namespace": "monster",
            "internalName": "w7a12",
            "displayName": "Coralcave Guardian",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b1", <DisplayNameModel>{
            "key": "monster:w7b1",
            "namespace": "monster",
            "internalName": "w7b1",
            "displayName": "Trench Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b2", <DisplayNameModel>{
            "key": "monster:w7b2",
            "namespace": "monster",
            "internalName": "w7b2",
            "displayName": "Boomy Mine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b3", <DisplayNameModel>{
            "key": "monster:w7b3",
            "namespace": "monster",
            "internalName": "w7b3",
            "displayName": "Pirate Underling",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b4", <DisplayNameModel>{
            "key": "monster:w7b4",
            "namespace": "monster",
            "internalName": "w7b4",
            "displayName": "Eggroll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b5", <DisplayNameModel>{
            "key": "monster:w7b5",
            "namespace": "monster",
            "internalName": "w7b5",
            "displayName": "Jellofish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b6", <DisplayNameModel>{
            "key": "monster:w7b6",
            "namespace": "monster",
            "internalName": "w7b6",
            "displayName": "Kelpfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b7", <DisplayNameModel>{
            "key": "monster:w7b7",
            "namespace": "monster",
            "internalName": "w7b7",
            "displayName": "Mantaray",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b8", <DisplayNameModel>{
            "key": "monster:w7b8",
            "namespace": "monster",
            "internalName": "w7b8",
            "displayName": "Glowfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b9", <DisplayNameModel>{
            "key": "monster:w7b9",
            "namespace": "monster",
            "internalName": "w7b9",
            "displayName": "Ancientfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b10", <DisplayNameModel>{
            "key": "monster:w7b10",
            "namespace": "monster",
            "internalName": "w7b10",
            "displayName": "Magni Pufferfin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b11", <DisplayNameModel>{
            "key": "monster:w7b11",
            "namespace": "monster",
            "internalName": "w7b11",
            "displayName": "Pirate Deckhand",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b12", <DisplayNameModel>{
            "key": "monster:w7b12",
            "namespace": "monster",
            "internalName": "w7b12",
            "displayName": "Dreadnaught Captain",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7c3", <DisplayNameModel>{
            "key": "monster:w7c3",
            "namespace": "monster",
            "internalName": "w7c3",
            "displayName": "Guppy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7e1", <DisplayNameModel>{
            "key": "monster:w7e1",
            "namespace": "monster",
            "internalName": "w7e1",
            "displayName": "Whallamus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7d1", <DisplayNameModel>{
            "key": "monster:w7d1",
            "namespace": "monster",
            "internalName": "w7d1",
            "displayName": "RIP Tide",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mushR", <DisplayNameModel>{
            "key": "monster:mushR",
            "namespace": "monster",
            "internalName": "mushR",
            "displayName": "Red Mushroom",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:shovelR", <DisplayNameModel>{
            "key": "monster:shovelR",
            "namespace": "monster",
            "internalName": "shovelR",
            "displayName": "Dig Doug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:skele", <DisplayNameModel>{
            "key": "monster:skele",
            "namespace": "monster",
            "internalName": "skele",
            "displayName": "Xylobone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:skele2", <DisplayNameModel>{
            "key": "monster:skele2",
            "namespace": "monster",
            "internalName": "skele2",
            "displayName": "Bloodbone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:wolfA", <DisplayNameModel>{
            "key": "monster:wolfA",
            "namespace": "monster",
            "internalName": "wolfA",
            "displayName": "Amarok",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:wolfB", <DisplayNameModel>{
            "key": "monster:wolfB",
            "namespace": "monster",
            "internalName": "wolfB",
            "displayName": "Chaotic Amarok",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:wolfC", <DisplayNameModel>{
            "key": "monster:wolfC",
            "namespace": "monster",
            "internalName": "wolfC",
            "displayName": "Radiant Amarok",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss2A", <DisplayNameModel>{
            "key": "monster:Boss2A",
            "namespace": "monster",
            "internalName": "Boss2A",
            "displayName": "Efaunt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss2B", <DisplayNameModel>{
            "key": "monster:Boss2B",
            "namespace": "monster",
            "internalName": "Boss2B",
            "displayName": "Chaotic Efaunt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss2C", <DisplayNameModel>{
            "key": "monster:Boss2C",
            "namespace": "monster",
            "internalName": "Boss2C",
            "displayName": "Gilded Efaunt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss3A", <DisplayNameModel>{
            "key": "monster:Boss3A",
            "namespace": "monster",
            "internalName": "Boss3A",
            "displayName": "Chizoar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss3B", <DisplayNameModel>{
            "key": "monster:Boss3B",
            "namespace": "monster",
            "internalName": "Boss3B",
            "displayName": "Chaotic Chizoar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss3C", <DisplayNameModel>{
            "key": "monster:Boss3C",
            "namespace": "monster",
            "internalName": "Boss3C",
            "displayName": "Blighted Chizoar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss4A", <DisplayNameModel>{
            "key": "monster:Boss4A",
            "namespace": "monster",
            "internalName": "Boss4A",
            "displayName": "Massive Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss4B", <DisplayNameModel>{
            "key": "monster:Boss4B",
            "namespace": "monster",
            "internalName": "Boss4B",
            "displayName": "Chaotic Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss4C", <DisplayNameModel>{
            "key": "monster:Boss4C",
            "namespace": "monster",
            "internalName": "Boss4C",
            "displayName": "Blitzkrieg Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss5A", <DisplayNameModel>{
            "key": "monster:Boss5A",
            "namespace": "monster",
            "internalName": "Boss5A",
            "displayName": "Kattlekruk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss5B", <DisplayNameModel>{
            "key": "monster:Boss5B",
            "namespace": "monster",
            "internalName": "Boss5B",
            "displayName": "Chaotic Kattlekruk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss5C", <DisplayNameModel>{
            "key": "monster:Boss5C",
            "namespace": "monster",
            "internalName": "Boss5C",
            "displayName": "Sacrilegious Kattlekruk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss6A", <DisplayNameModel>{
            "key": "monster:Boss6A",
            "namespace": "monster",
            "internalName": "Boss6A",
            "displayName": "Emperor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss6B", <DisplayNameModel>{
            "key": "monster:Boss6B",
            "namespace": "monster",
            "internalName": "Boss6B",
            "displayName": "Chaotic Emperor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Boss6C", <DisplayNameModel>{
            "key": "monster:Boss6C",
            "namespace": "monster",
            "internalName": "Boss6C",
            "displayName": "Sovereign Emperor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:poopBig", <DisplayNameModel>{
            "key": "monster:poopBig",
            "namespace": "monster",
            "internalName": "poopBig",
            "displayName": "Dr Defecaus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:babayaga", <DisplayNameModel>{
            "key": "monster:babayaga",
            "namespace": "monster",
            "internalName": "babayaga",
            "displayName": "Baba Yaga",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:slimeB", <DisplayNameModel>{
            "key": "monster:slimeB",
            "namespace": "monster",
            "internalName": "slimeB",
            "displayName": "Glunko The Massive",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:slimeBz", <DisplayNameModel>{
            "key": "monster:slimeBz",
            "namespace": "monster",
            "internalName": "slimeBz",
            "displayName": "Glunko Supreme",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:babaHour", <DisplayNameModel>{
            "key": "monster:babaHour",
            "namespace": "monster",
            "internalName": "babaHour",
            "displayName": "Biggie Hours",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:babaMummy", <DisplayNameModel>{
            "key": "monster:babaMummy",
            "namespace": "monster",
            "internalName": "babaMummy",
            "displayName": "King Doot",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mini3a", <DisplayNameModel>{
            "key": "monster:mini3a",
            "namespace": "monster",
            "internalName": "mini3a",
            "displayName": "Dilapidated Slush",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mini4a", <DisplayNameModel>{
            "key": "monster:mini4a",
            "namespace": "monster",
            "internalName": "mini4a",
            "displayName": "Mutated Mush",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mini5a", <DisplayNameModel>{
            "key": "monster:mini5a",
            "namespace": "monster",
            "internalName": "mini5a",
            "displayName": "Domeo Magmus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mini6a", <DisplayNameModel>{
            "key": "monster:mini6a",
            "namespace": "monster",
            "internalName": "mini6a",
            "displayName": "Demented Spiritlord",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:xmasEvent", <DisplayNameModel>{
            "key": "monster:xmasEvent",
            "namespace": "monster",
            "internalName": "xmasEvent",
            "displayName": "Giftmas Blobulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:xmasEvent2", <DisplayNameModel>{
            "key": "monster:xmasEvent2",
            "namespace": "monster",
            "internalName": "xmasEvent2",
            "displayName": "Meaning of Giftmas",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:xmasEvent3", <DisplayNameModel>{
            "key": "monster:xmasEvent3",
            "namespace": "monster",
            "internalName": "xmasEvent3",
            "displayName": "Golden Giftmas Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:xmasEvent4", <DisplayNameModel>{
            "key": "monster:xmasEvent4",
            "namespace": "monster",
            "internalName": "xmasEvent4",
            "displayName": "Big Ol Giftmas Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:loveEvent", <DisplayNameModel>{
            "key": "monster:loveEvent",
            "namespace": "monster",
            "internalName": "loveEvent",
            "displayName": "Loveulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:loveEvent2", <DisplayNameModel>{
            "key": "monster:loveEvent2",
            "namespace": "monster",
            "internalName": "loveEvent2",
            "displayName": "Chocco Box",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:loveEvent3", <DisplayNameModel>{
            "key": "monster:loveEvent3",
            "namespace": "monster",
            "internalName": "loveEvent3",
            "displayName": "Giant Rose",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:EasterEvent1", <DisplayNameModel>{
            "key": "monster:EasterEvent1",
            "namespace": "monster",
            "internalName": "EasterEvent1",
            "displayName": "Egggulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:EasterEvent2", <DisplayNameModel>{
            "key": "monster:EasterEvent2",
            "namespace": "monster",
            "internalName": "EasterEvent2",
            "displayName": "Egg Capsule",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SummerEvent1", <DisplayNameModel>{
            "key": "monster:SummerEvent1",
            "namespace": "monster",
            "internalName": "SummerEvent1",
            "displayName": "Coastiolyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SummerEvent2", <DisplayNameModel>{
            "key": "monster:SummerEvent2",
            "namespace": "monster",
            "internalName": "SummerEvent2",
            "displayName": "Summer Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:springEvent1", <DisplayNameModel>{
            "key": "monster:springEvent1",
            "namespace": "monster",
            "internalName": "springEvent1",
            "displayName": "Bubbulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:springEvent2", <DisplayNameModel>{
            "key": "monster:springEvent2",
            "namespace": "monster",
            "internalName": "springEvent2",
            "displayName": "Spring Splendor",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:fallEvent1", <DisplayNameModel>{
            "key": "monster:fallEvent1",
            "namespace": "monster",
            "internalName": "fallEvent1",
            "displayName": "Halloween Pumpkin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:anni4Event1", <DisplayNameModel>{
            "key": "monster:anni4Event1",
            "namespace": "monster",
            "internalName": "anni4Event1",
            "displayName": "IdleOn 4th Anniversary",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:cropfallEvent1", <DisplayNameModel>{
            "key": "monster:cropfallEvent1",
            "namespace": "monster",
            "internalName": "cropfallEvent1",
            "displayName": "Bort The Cornhusk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:luckEvent1", <DisplayNameModel>{
            "key": "monster:luckEvent1",
            "namespace": "monster",
            "internalName": "luckEvent1",
            "displayName": "Luckulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:luckEvent2", <DisplayNameModel>{
            "key": "monster:luckEvent2",
            "namespace": "monster",
            "internalName": "luckEvent2",
            "displayName": "Potluck",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:anni5Event1", <DisplayNameModel>{
            "key": "monster:anni5Event1",
            "namespace": "monster",
            "internalName": "anni5Event1",
            "displayName": "IdleOn 5th Anniversary",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:fallEvent2", <DisplayNameModel>{
            "key": "monster:fallEvent2",
            "namespace": "monster",
            "internalName": "fallEvent2",
            "displayName": "Halloween Grave",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:xmasEvent5", <DisplayNameModel>{
            "key": "monster:xmasEvent5",
            "namespace": "monster",
            "internalName": "xmasEvent5",
            "displayName": "Giftmas Snowman Friend",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Blank0ramaFiller", <DisplayNameModel>{
            "key": "monster:Blank0ramaFiller",
            "namespace": "monster",
            "internalName": "Blank0ramaFiller",
            "displayName": "Nightmare Amarok",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ghost", <DisplayNameModel>{
            "key": "monster:ghost",
            "namespace": "monster",
            "internalName": "ghost",
            "displayName": "Ghost",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:slimeR", <DisplayNameModel>{
            "key": "monster:slimeR",
            "namespace": "monster",
            "internalName": "slimeR",
            "displayName": "Valenslime",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:sheepB", <DisplayNameModel>{
            "key": "monster:sheepB",
            "namespace": "monster",
            "internalName": "sheepB",
            "displayName": "Floofie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snakeY", <DisplayNameModel>{
            "key": "monster:snakeY",
            "namespace": "monster",
            "internalName": "snakeY",
            "displayName": "Shell Snake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:snakeR", <DisplayNameModel>{
            "key": "monster:snakeR",
            "namespace": "monster",
            "internalName": "snakeR",
            "displayName": "Santa Snake",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6c2b", <DisplayNameModel>{
            "key": "monster:w6c2b",
            "namespace": "monster",
            "internalName": "w6c2b",
            "displayName": "Santas Little Helper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w4b4b", <DisplayNameModel>{
            "key": "monster:w4b4b",
            "namespace": "monster",
            "internalName": "w4b4b",
            "displayName": "Vanillie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w6b2b", <DisplayNameModel>{
            "key": "monster:w6b2b",
            "namespace": "monster",
            "internalName": "w6b2b",
            "displayName": "Wickerlight Spirit",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w5b5b", <DisplayNameModel>{
            "key": "monster:w5b5b",
            "namespace": "monster",
            "internalName": "w5b5b",
            "displayName": "Smoke Devil",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b1b", <DisplayNameModel>{
            "key": "monster:w7b1b",
            "namespace": "monster",
            "internalName": "w7b1b",
            "displayName": "Koi Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b6b", <DisplayNameModel>{
            "key": "monster:w7b6b",
            "namespace": "monster",
            "internalName": "w7b6b",
            "displayName": "Neonscale",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:w7b3b", <DisplayNameModel>{
            "key": "monster:w7b3b",
            "namespace": "monster",
            "internalName": "w7b3b",
            "displayName": "Glimbo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:slugG", <DisplayNameModel>{
            "key": "monster:slugG",
            "namespace": "monster",
            "internalName": "slugG",
            "displayName": "Lucky Slug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:PotG", <DisplayNameModel>{
            "key": "monster:PotG",
            "namespace": "monster",
            "internalName": "PotG",
            "displayName": "Potluck",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:crabcakeB", <DisplayNameModel>{
            "key": "monster:crabcakeB",
            "namespace": "monster",
            "internalName": "crabcakeB",
            "displayName": "Mr Blueberry",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:shovelY", <DisplayNameModel>{
            "key": "monster:shovelY",
            "namespace": "monster",
            "internalName": "shovelY",
            "displayName": "Plasti Doug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:pghost", <DisplayNameModel>{
            "key": "monster:pghost",
            "namespace": "monster",
            "internalName": "pghost",
            "displayName": "Ghost",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet0", <DisplayNameModel>{
            "key": "monster:Pet0",
            "namespace": "monster",
            "internalName": "Pet0",
            "displayName": "Squirrel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet1", <DisplayNameModel>{
            "key": "monster:Pet1",
            "namespace": "monster",
            "internalName": "Pet1",
            "displayName": "Mr Pig",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet2", <DisplayNameModel>{
            "key": "monster:Pet2",
            "namespace": "monster",
            "internalName": "Pet2",
            "displayName": "Wild Boar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet3", <DisplayNameModel>{
            "key": "monster:Pet3",
            "namespace": "monster",
            "internalName": "Pet3",
            "displayName": "Mallay",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet4", <DisplayNameModel>{
            "key": "monster:Pet4",
            "namespace": "monster",
            "internalName": "Pet4",
            "displayName": "Whale",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet5", <DisplayNameModel>{
            "key": "monster:Pet5",
            "namespace": "monster",
            "internalName": "Pet5",
            "displayName": "Chippy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet6", <DisplayNameModel>{
            "key": "monster:Pet6",
            "namespace": "monster",
            "internalName": "Pet6",
            "displayName": "Bunny",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet7", <DisplayNameModel>{
            "key": "monster:Pet7",
            "namespace": "monster",
            "internalName": "Pet7",
            "displayName": "Mechanical Mouse",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet8", <DisplayNameModel>{
            "key": "monster:Pet8",
            "namespace": "monster",
            "internalName": "Pet8",
            "displayName": "Panda",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet9", <DisplayNameModel>{
            "key": "monster:Pet9",
            "namespace": "monster",
            "internalName": "Pet9",
            "displayName": "Dog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet10", <DisplayNameModel>{
            "key": "monster:Pet10",
            "namespace": "monster",
            "internalName": "Pet10",
            "displayName": "Cool Bird",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet11", <DisplayNameModel>{
            "key": "monster:Pet11",
            "namespace": "monster",
            "internalName": "Pet11",
            "displayName": "Hedgehog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Pet12", <DisplayNameModel>{
            "key": "monster:Pet12",
            "namespace": "monster",
            "internalName": "Pet12",
            "displayName": "Axolotl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:bubba", <DisplayNameModel>{
            "key": "monster:bubba",
            "namespace": "monster",
            "internalName": "bubba",
            "displayName": "Bubba the Seal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:bubbab", <DisplayNameModel>{
            "key": "monster:bubbab",
            "namespace": "monster",
            "internalName": "bubbab",
            "displayName": "Bubba Supreme",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:poppy", <DisplayNameModel>{
            "key": "monster:poppy",
            "namespace": "monster",
            "internalName": "poppy",
            "displayName": "Poppy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:cathie", <DisplayNameModel>{
            "key": "monster:cathie",
            "namespace": "monster",
            "internalName": "cathie",
            "displayName": "Catherine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:OM1", <DisplayNameModel>{
            "key": "monster:OM1",
            "namespace": "monster",
            "internalName": "OM1",
            "displayName": "Ore Muncher",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:fm_frog", <DisplayNameModel>{
            "key": "monster:fm_frog",
            "namespace": "monster",
            "internalName": "fm_frog",
            "displayName": "Abacus Frog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:fm_goose", <DisplayNameModel>{
            "key": "monster:fm_goose",
            "namespace": "monster",
            "internalName": "fm_goose",
            "displayName": "Bin Goosey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:fm_rat", <DisplayNameModel>{
            "key": "monster:fm_rat",
            "namespace": "monster",
            "internalName": "fm_rat",
            "displayName": "Verminous",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T1a", <DisplayNameModel>{
            "key": "monster:T1a",
            "namespace": "monster",
            "internalName": "T1a",
            "displayName": "Bronze Champion Ram",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T1b", <DisplayNameModel>{
            "key": "monster:T1b",
            "namespace": "monster",
            "internalName": "T1b",
            "displayName": "Silver Champion Ram",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T1c", <DisplayNameModel>{
            "key": "monster:T1c",
            "namespace": "monster",
            "internalName": "T1c",
            "displayName": "Gold Champion Ram",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T2a", <DisplayNameModel>{
            "key": "monster:T2a",
            "namespace": "monster",
            "internalName": "T2a",
            "displayName": "Bronze Champion Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T2b", <DisplayNameModel>{
            "key": "monster:T2b",
            "namespace": "monster",
            "internalName": "T2b",
            "displayName": "Silver Champion Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T2c", <DisplayNameModel>{
            "key": "monster:T2c",
            "namespace": "monster",
            "internalName": "T2c",
            "displayName": "Gold Champion Troll",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T3a", <DisplayNameModel>{
            "key": "monster:T3a",
            "namespace": "monster",
            "internalName": "T3a",
            "displayName": "Bronze Champion Earl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T3b", <DisplayNameModel>{
            "key": "monster:T3b",
            "namespace": "monster",
            "internalName": "T3b",
            "displayName": "Silver Champion Earl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:T3c", <DisplayNameModel>{
            "key": "monster:T3c",
            "namespace": "monster",
            "internalName": "T3c",
            "displayName": "Gold Champion Earl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:r0a", <DisplayNameModel>{
            "key": "monster:r0a",
            "namespace": "monster",
            "internalName": "r0a",
            "displayName": "Magician Grub",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:r0b", <DisplayNameModel>{
            "key": "monster:r0b",
            "namespace": "monster",
            "internalName": "r0b",
            "displayName": "Armadillo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:r0c", <DisplayNameModel>{
            "key": "monster:r0c",
            "namespace": "monster",
            "internalName": "r0c",
            "displayName": "Imperial Ogre",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:r0d", <DisplayNameModel>{
            "key": "monster:r0d",
            "namespace": "monster",
            "internalName": "r0d",
            "displayName": "Pipsqueak",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Copper", <DisplayNameModel>{
            "key": "monster:Copper",
            "namespace": "monster",
            "internalName": "Copper",
            "displayName": "Copper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Iron", <DisplayNameModel>{
            "key": "monster:Iron",
            "namespace": "monster",
            "internalName": "Iron",
            "displayName": "Iron",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Gold", <DisplayNameModel>{
            "key": "monster:Gold",
            "namespace": "monster",
            "internalName": "Gold",
            "displayName": "Gold",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Plat", <DisplayNameModel>{
            "key": "monster:Plat",
            "namespace": "monster",
            "internalName": "Plat",
            "displayName": "Plat",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Dementia", <DisplayNameModel>{
            "key": "monster:Dementia",
            "namespace": "monster",
            "internalName": "Dementia",
            "displayName": "Dementia",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Void", <DisplayNameModel>{
            "key": "monster:Void",
            "namespace": "monster",
            "internalName": "Void",
            "displayName": "Void",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Lustre", <DisplayNameModel>{
            "key": "monster:Lustre",
            "namespace": "monster",
            "internalName": "Lustre",
            "displayName": "Lustre",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Starfire", <DisplayNameModel>{
            "key": "monster:Starfire",
            "namespace": "monster",
            "internalName": "Starfire",
            "displayName": "Starfire",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Dreadlo", <DisplayNameModel>{
            "key": "monster:Dreadlo",
            "namespace": "monster",
            "internalName": "Dreadlo",
            "displayName": "Dreadlo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Godshard", <DisplayNameModel>{
            "key": "monster:Godshard",
            "namespace": "monster",
            "internalName": "Godshard",
            "displayName": "Godshard",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Prehistrium", <DisplayNameModel>{
            "key": "monster:Prehistrium",
            "namespace": "monster",
            "internalName": "Prehistrium",
            "displayName": "Prehistrium",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore1", <DisplayNameModel>{
            "key": "monster:Ore1",
            "namespace": "monster",
            "internalName": "Ore1",
            "displayName": "Sparkie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore2", <DisplayNameModel>{
            "key": "monster:Ore2",
            "namespace": "monster",
            "internalName": "Ore2",
            "displayName": "Flintil",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore3", <DisplayNameModel>{
            "key": "monster:Ore3",
            "namespace": "monster",
            "internalName": "Ore3",
            "displayName": "Lunarite",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore4", <DisplayNameModel>{
            "key": "monster:Ore4",
            "namespace": "monster",
            "internalName": "Ore4",
            "displayName": "Celestium",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore5", <DisplayNameModel>{
            "key": "monster:Ore5",
            "namespace": "monster",
            "internalName": "Ore5",
            "displayName": "Faberge",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore6", <DisplayNameModel>{
            "key": "monster:Ore6",
            "namespace": "monster",
            "internalName": "Ore6",
            "displayName": "Vampirium",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore7", <DisplayNameModel>{
            "key": "monster:Ore7",
            "namespace": "monster",
            "internalName": "Ore7",
            "displayName": "Glausse",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore8", <DisplayNameModel>{
            "key": "monster:Ore8",
            "namespace": "monster",
            "internalName": "Ore8",
            "displayName": "Evermere",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore9", <DisplayNameModel>{
            "key": "monster:Ore9",
            "namespace": "monster",
            "internalName": "Ore9",
            "displayName": "Molt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore10", <DisplayNameModel>{
            "key": "monster:Ore10",
            "namespace": "monster",
            "internalName": "Ore10",
            "displayName": "Bauble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore11", <DisplayNameModel>{
            "key": "monster:Ore11",
            "namespace": "monster",
            "internalName": "Ore11",
            "displayName": "Gemerald",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore12", <DisplayNameModel>{
            "key": "monster:Ore12",
            "namespace": "monster",
            "internalName": "Ore12",
            "displayName": "Topazium",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore13", <DisplayNameModel>{
            "key": "monster:Ore13",
            "namespace": "monster",
            "internalName": "Ore13",
            "displayName": "Quartz",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Ore14", <DisplayNameModel>{
            "key": "monster:Ore14",
            "namespace": "monster",
            "internalName": "Ore14",
            "displayName": "Behemoure",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Marble", <DisplayNameModel>{
            "key": "monster:Marble",
            "namespace": "monster",
            "internalName": "Marble",
            "displayName": "Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Motherlode", <DisplayNameModel>{
            "key": "monster:Motherlode",
            "namespace": "monster",
            "internalName": "Motherlode",
            "displayName": "Motherlode",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:OakTree", <DisplayNameModel>{
            "key": "monster:OakTree",
            "namespace": "monster",
            "internalName": "OakTree",
            "displayName": "Oak Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BirchTree", <DisplayNameModel>{
            "key": "monster:BirchTree",
            "namespace": "monster",
            "internalName": "BirchTree",
            "displayName": "Birch Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:JungleTree", <DisplayNameModel>{
            "key": "monster:JungleTree",
            "namespace": "monster",
            "internalName": "JungleTree",
            "displayName": "Jungle Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ForestTree", <DisplayNameModel>{
            "key": "monster:ForestTree",
            "namespace": "monster",
            "internalName": "ForestTree",
            "displayName": "Forest Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:PalmTree", <DisplayNameModel>{
            "key": "monster:PalmTree",
            "namespace": "monster",
            "internalName": "PalmTree",
            "displayName": "Palm Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ToiletTree", <DisplayNameModel>{
            "key": "monster:ToiletTree",
            "namespace": "monster",
            "internalName": "ToiletTree",
            "displayName": "Toilet Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:StumpTree", <DisplayNameModel>{
            "key": "monster:StumpTree",
            "namespace": "monster",
            "internalName": "StumpTree",
            "displayName": "Stump Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SaharanFoal", <DisplayNameModel>{
            "key": "monster:SaharanFoal",
            "namespace": "monster",
            "internalName": "SaharanFoal",
            "displayName": "Saharan Foal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Tree7", <DisplayNameModel>{
            "key": "monster:Tree7",
            "namespace": "monster",
            "internalName": "Tree7",
            "displayName": "Wispy Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:AlienTree", <DisplayNameModel>{
            "key": "monster:AlienTree",
            "namespace": "monster",
            "internalName": "AlienTree",
            "displayName": "Alien Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Tree8", <DisplayNameModel>{
            "key": "monster:Tree8",
            "namespace": "monster",
            "internalName": "Tree8",
            "displayName": "Cubed Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Tree9", <DisplayNameModel>{
            "key": "monster:Tree9",
            "namespace": "monster",
            "internalName": "Tree9",
            "displayName": "Maple Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Tree10", <DisplayNameModel>{
            "key": "monster:Tree10",
            "namespace": "monster",
            "internalName": "Tree10",
            "displayName": "Dandelioli Tree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Tree11", <DisplayNameModel>{
            "key": "monster:Tree11",
            "namespace": "monster",
            "internalName": "Tree11",
            "displayName": "Equinox Willow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Tree12", <DisplayNameModel>{
            "key": "monster:Tree12",
            "namespace": "monster",
            "internalName": "Tree12",
            "displayName": "Bamboo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Tree13", <DisplayNameModel>{
            "key": "monster:Tree13",
            "namespace": "monster",
            "internalName": "Tree13",
            "displayName": "Effervescent Eucalyptus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Tree14", <DisplayNameModel>{
            "key": "monster:Tree14",
            "namespace": "monster",
            "internalName": "Tree14",
            "displayName": "Ancient Seaweed",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:MotherlodeTREE", <DisplayNameModel>{
            "key": "monster:MotherlodeTREE",
            "namespace": "monster",
            "internalName": "MotherlodeTREE",
            "displayName": "Evertree",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:FishSmall", <DisplayNameModel>{
            "key": "monster:FishSmall",
            "namespace": "monster",
            "internalName": "FishSmall",
            "displayName": "Small Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:FishMed", <DisplayNameModel>{
            "key": "monster:FishMed",
            "namespace": "monster",
            "internalName": "FishMed",
            "displayName": "Medium Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:FishBig", <DisplayNameModel>{
            "key": "monster:FishBig",
            "namespace": "monster",
            "internalName": "FishBig",
            "displayName": "Large Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:FishEquinox", <DisplayNameModel>{
            "key": "monster:FishEquinox",
            "namespace": "monster",
            "internalName": "FishEquinox",
            "displayName": "Equinox Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:MotherlodeFISH", <DisplayNameModel>{
            "key": "monster:MotherlodeFISH",
            "namespace": "monster",
            "internalName": "MotherlodeFISH",
            "displayName": "Trench Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish1", <DisplayNameModel>{
            "key": "monster:Fish1",
            "namespace": "monster",
            "internalName": "Fish1",
            "displayName": "Goldfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish2", <DisplayNameModel>{
            "key": "monster:Fish2",
            "namespace": "monster",
            "internalName": "Fish2",
            "displayName": "Hermit Can",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish3", <DisplayNameModel>{
            "key": "monster:Fish3",
            "namespace": "monster",
            "internalName": "Fish3",
            "displayName": "Jellyfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish4", <DisplayNameModel>{
            "key": "monster:Fish4",
            "namespace": "monster",
            "internalName": "Fish4",
            "displayName": "Bloach",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish5", <DisplayNameModel>{
            "key": "monster:Fish5",
            "namespace": "monster",
            "internalName": "Fish5",
            "displayName": "Skelefish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish6", <DisplayNameModel>{
            "key": "monster:Fish6",
            "namespace": "monster",
            "internalName": "Fish6",
            "displayName": "Shark",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish7", <DisplayNameModel>{
            "key": "monster:Fish7",
            "namespace": "monster",
            "internalName": "Fish7",
            "displayName": "Manta Ray",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish8", <DisplayNameModel>{
            "key": "monster:Fish8",
            "namespace": "monster",
            "internalName": "Fish8",
            "displayName": "Kraken",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish9", <DisplayNameModel>{
            "key": "monster:Fish9",
            "namespace": "monster",
            "internalName": "Fish9",
            "displayName": "Icefish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish10", <DisplayNameModel>{
            "key": "monster:Fish10",
            "namespace": "monster",
            "internalName": "Fish10",
            "displayName": "Shellfish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish11", <DisplayNameModel>{
            "key": "monster:Fish11",
            "namespace": "monster",
            "internalName": "Fish11",
            "displayName": "Jumbo Shrimp",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish12", <DisplayNameModel>{
            "key": "monster:Fish12",
            "namespace": "monster",
            "internalName": "Fish12",
            "displayName": "Caulifish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish13", <DisplayNameModel>{
            "key": "monster:Fish13",
            "namespace": "monster",
            "internalName": "Fish13",
            "displayName": "Equinox Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Fish14", <DisplayNameModel>{
            "key": "monster:Fish14",
            "namespace": "monster",
            "internalName": "Fish14",
            "displayName": "Trench Fish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest1", <DisplayNameModel>{
            "key": "monster:BugNest1",
            "namespace": "monster",
            "internalName": "BugNest1",
            "displayName": "Fly Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest2", <DisplayNameModel>{
            "key": "monster:BugNest2",
            "namespace": "monster",
            "internalName": "BugNest2",
            "displayName": "Butterfly Bar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest3", <DisplayNameModel>{
            "key": "monster:BugNest3",
            "namespace": "monster",
            "internalName": "BugNest3",
            "displayName": "Sentient Bowl",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest4", <DisplayNameModel>{
            "key": "monster:BugNest4",
            "namespace": "monster",
            "internalName": "BugNest4",
            "displayName": "Grocery Bag",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest5", <DisplayNameModel>{
            "key": "monster:BugNest5",
            "namespace": "monster",
            "internalName": "BugNest5",
            "displayName": "Snowden",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest6", <DisplayNameModel>{
            "key": "monster:BugNest6",
            "namespace": "monster",
            "internalName": "BugNest6",
            "displayName": "Icicle Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest7", <DisplayNameModel>{
            "key": "monster:BugNest7",
            "namespace": "monster",
            "internalName": "BugNest7",
            "displayName": "Bee Hive",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest8", <DisplayNameModel>{
            "key": "monster:BugNest8",
            "namespace": "monster",
            "internalName": "BugNest8",
            "displayName": "Fairy Hovel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest9", <DisplayNameModel>{
            "key": "monster:BugNest9",
            "namespace": "monster",
            "internalName": "BugNest9",
            "displayName": "Scarab Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest10", <DisplayNameModel>{
            "key": "monster:BugNest10",
            "namespace": "monster",
            "internalName": "BugNest10",
            "displayName": "Mote Hovel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest11", <DisplayNameModel>{
            "key": "monster:BugNest11",
            "namespace": "monster",
            "internalName": "BugNest11",
            "displayName": "Equinox Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest12", <DisplayNameModel>{
            "key": "monster:BugNest12",
            "namespace": "monster",
            "internalName": "BugNest12",
            "displayName": "Ladybug Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest13", <DisplayNameModel>{
            "key": "monster:BugNest13",
            "namespace": "monster",
            "internalName": "BugNest13",
            "displayName": "Firefly Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest14", <DisplayNameModel>{
            "key": "monster:BugNest14",
            "namespace": "monster",
            "internalName": "BugNest14",
            "displayName": "Fractal Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BugNest15", <DisplayNameModel>{
            "key": "monster:BugNest15",
            "namespace": "monster",
            "internalName": "BugNest15",
            "displayName": "Litter Nest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug1", <DisplayNameModel>{
            "key": "monster:Bug1",
            "namespace": "monster",
            "internalName": "Bug1",
            "displayName": "Flies",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug2", <DisplayNameModel>{
            "key": "monster:Bug2",
            "namespace": "monster",
            "internalName": "Bug2",
            "displayName": "Butterflies",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug3", <DisplayNameModel>{
            "key": "monster:Bug3",
            "namespace": "monster",
            "internalName": "Bug3",
            "displayName": "Sentient Cereal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug4", <DisplayNameModel>{
            "key": "monster:Bug4",
            "namespace": "monster",
            "internalName": "Bug4",
            "displayName": "Fruitflies",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug5", <DisplayNameModel>{
            "key": "monster:Bug5",
            "namespace": "monster",
            "internalName": "Bug5",
            "displayName": "Mosquisnow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug6", <DisplayNameModel>{
            "key": "monster:Bug6",
            "namespace": "monster",
            "internalName": "Bug6",
            "displayName": "Flycicle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug7", <DisplayNameModel>{
            "key": "monster:Bug7",
            "namespace": "monster",
            "internalName": "Bug7",
            "displayName": "Bumble Bee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug8", <DisplayNameModel>{
            "key": "monster:Bug8",
            "namespace": "monster",
            "internalName": "Bug8",
            "displayName": "Fairy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug9", <DisplayNameModel>{
            "key": "monster:Bug9",
            "namespace": "monster",
            "internalName": "Bug9",
            "displayName": "Scarab",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug10", <DisplayNameModel>{
            "key": "monster:Bug10",
            "namespace": "monster",
            "internalName": "Bug10",
            "displayName": "Dust Mote",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug11", <DisplayNameModel>{
            "key": "monster:Bug11",
            "namespace": "monster",
            "internalName": "Bug11",
            "displayName": "Dream Particulate",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug12", <DisplayNameModel>{
            "key": "monster:Bug12",
            "namespace": "monster",
            "internalName": "Bug12",
            "displayName": "Ladybug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug13", <DisplayNameModel>{
            "key": "monster:Bug13",
            "namespace": "monster",
            "internalName": "Bug13",
            "displayName": "Firefly",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug15", <DisplayNameModel>{
            "key": "monster:Bug15",
            "namespace": "monster",
            "internalName": "Bug15",
            "displayName": "Litterbug",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bug14", <DisplayNameModel>{
            "key": "monster:Bug14",
            "namespace": "monster",
            "internalName": "Bug14",
            "displayName": "Fractalfly",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:BossPart", <DisplayNameModel>{
            "key": "monster:BossPart",
            "namespace": "monster",
            "internalName": "BossPart",
            "displayName": "Error",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:EfauntArm", <DisplayNameModel>{
            "key": "monster:EfauntArm",
            "namespace": "monster",
            "internalName": "EfauntArm",
            "displayName": "Error",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Spelunking0", <DisplayNameModel>{
            "key": "monster:Spelunking0",
            "namespace": "monster",
            "internalName": "Spelunking0",
            "displayName": "Fearful Tunnel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Spelunking1", <DisplayNameModel>{
            "key": "monster:Spelunking1",
            "namespace": "monster",
            "internalName": "Spelunking1",
            "displayName": "Decaying Crevasse",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Spelunking2", <DisplayNameModel>{
            "key": "monster:Spelunking2",
            "namespace": "monster",
            "internalName": "Spelunking2",
            "displayName": "Buried Church",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Spelunking3", <DisplayNameModel>{
            "key": "monster:Spelunking3",
            "namespace": "monster",
            "internalName": "Spelunking3",
            "displayName": "One Way Opening",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Spelunking4", <DisplayNameModel>{
            "key": "monster:Spelunking4",
            "namespace": "monster",
            "internalName": "Spelunking4",
            "displayName": "Plunder Cranny",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Spelunking5", <DisplayNameModel>{
            "key": "monster:Spelunking5",
            "namespace": "monster",
            "internalName": "Spelunking5",
            "displayName": "Kelp Forest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Spelunking6", <DisplayNameModel>{
            "key": "monster:Spelunking6",
            "namespace": "monster",
            "internalName": "Spelunking6",
            "displayName": "Burned Tunnel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SpelunkingCard0", <DisplayNameModel>{
            "key": "monster:SpelunkingCard0",
            "namespace": "monster",
            "internalName": "SpelunkingCard0",
            "displayName": "Fearful Tunnel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SpelunkingCard1", <DisplayNameModel>{
            "key": "monster:SpelunkingCard1",
            "namespace": "monster",
            "internalName": "SpelunkingCard1",
            "displayName": "Decaying Crevasse",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SpelunkingCard2", <DisplayNameModel>{
            "key": "monster:SpelunkingCard2",
            "namespace": "monster",
            "internalName": "SpelunkingCard2",
            "displayName": "Buried Church",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SpelunkingCard3", <DisplayNameModel>{
            "key": "monster:SpelunkingCard3",
            "namespace": "monster",
            "internalName": "SpelunkingCard3",
            "displayName": "One Way Opening",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SpelunkingCard4", <DisplayNameModel>{
            "key": "monster:SpelunkingCard4",
            "namespace": "monster",
            "internalName": "SpelunkingCard4",
            "displayName": "Plunder Cranny",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SpelunkingCard5", <DisplayNameModel>{
            "key": "monster:SpelunkingCard5",
            "namespace": "monster",
            "internalName": "SpelunkingCard5",
            "displayName": "Kelp Forest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:SpelunkingCard6", <DisplayNameModel>{
            "key": "monster:SpelunkingCard6",
            "namespace": "monster",
            "internalName": "SpelunkingCard6",
            "displayName": "Burned Tunnel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestA1", <DisplayNameModel>{
            "key": "monster:ChestA1",
            "namespace": "monster",
            "internalName": "ChestA1",
            "displayName": "Bronze Chest(W1)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestB1", <DisplayNameModel>{
            "key": "monster:ChestB1",
            "namespace": "monster",
            "internalName": "ChestB1",
            "displayName": "Silver Chest(W1)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestC1", <DisplayNameModel>{
            "key": "monster:ChestC1",
            "namespace": "monster",
            "internalName": "ChestC1",
            "displayName": "Golden Chest(W1)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestD1", <DisplayNameModel>{
            "key": "monster:ChestD1",
            "namespace": "monster",
            "internalName": "ChestD1",
            "displayName": "Legendary Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestA2", <DisplayNameModel>{
            "key": "monster:ChestA2",
            "namespace": "monster",
            "internalName": "ChestA2",
            "displayName": "Bronze Chest(W2)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestB2", <DisplayNameModel>{
            "key": "monster:ChestB2",
            "namespace": "monster",
            "internalName": "ChestB2",
            "displayName": "Silver Chest(W2)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestC2", <DisplayNameModel>{
            "key": "monster:ChestC2",
            "namespace": "monster",
            "internalName": "ChestC2",
            "displayName": "Golden Chest(W2)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestD2", <DisplayNameModel>{
            "key": "monster:ChestD2",
            "namespace": "monster",
            "internalName": "ChestD2",
            "displayName": "Legendary Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestA3", <DisplayNameModel>{
            "key": "monster:ChestA3",
            "namespace": "monster",
            "internalName": "ChestA3",
            "displayName": "Bronze Chest(W3)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestB3", <DisplayNameModel>{
            "key": "monster:ChestB3",
            "namespace": "monster",
            "internalName": "ChestB3",
            "displayName": "Silver Chest(W3)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestC3", <DisplayNameModel>{
            "key": "monster:ChestC3",
            "namespace": "monster",
            "internalName": "ChestC3",
            "displayName": "Golden Chest(W3)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestD3", <DisplayNameModel>{
            "key": "monster:ChestD3",
            "namespace": "monster",
            "internalName": "ChestD3",
            "displayName": "Legendary Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestA4", <DisplayNameModel>{
            "key": "monster:ChestA4",
            "namespace": "monster",
            "internalName": "ChestA4",
            "displayName": "Bronze Chest(W4)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestB4", <DisplayNameModel>{
            "key": "monster:ChestB4",
            "namespace": "monster",
            "internalName": "ChestB4",
            "displayName": "Silver Chest(W4)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestC4", <DisplayNameModel>{
            "key": "monster:ChestC4",
            "namespace": "monster",
            "internalName": "ChestC4",
            "displayName": "Golden Chest(W4)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestD4", <DisplayNameModel>{
            "key": "monster:ChestD4",
            "namespace": "monster",
            "internalName": "ChestD4",
            "displayName": "Legendary Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestA5", <DisplayNameModel>{
            "key": "monster:ChestA5",
            "namespace": "monster",
            "internalName": "ChestA5",
            "displayName": "Bronze Chest(W5)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestB5", <DisplayNameModel>{
            "key": "monster:ChestB5",
            "namespace": "monster",
            "internalName": "ChestB5",
            "displayName": "Silver Chest(W5)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestC5", <DisplayNameModel>{
            "key": "monster:ChestC5",
            "namespace": "monster",
            "internalName": "ChestC5",
            "displayName": "Golden Chest(W5)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestD5", <DisplayNameModel>{
            "key": "monster:ChestD5",
            "namespace": "monster",
            "internalName": "ChestD5",
            "displayName": "Legendary Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestA6", <DisplayNameModel>{
            "key": "monster:ChestA6",
            "namespace": "monster",
            "internalName": "ChestA6",
            "displayName": "Bronze Chest(W6)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestB6", <DisplayNameModel>{
            "key": "monster:ChestB6",
            "namespace": "monster",
            "internalName": "ChestB6",
            "displayName": "Silver Chest(W6)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestC6", <DisplayNameModel>{
            "key": "monster:ChestC6",
            "namespace": "monster",
            "internalName": "ChestC6",
            "displayName": "Golden Chest(W6)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestD6", <DisplayNameModel>{
            "key": "monster:ChestD6",
            "namespace": "monster",
            "internalName": "ChestD6",
            "displayName": "Legendary Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestA7", <DisplayNameModel>{
            "key": "monster:ChestA7",
            "namespace": "monster",
            "internalName": "ChestA7",
            "displayName": "Bronze Chest(W7)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestB7", <DisplayNameModel>{
            "key": "monster:ChestB7",
            "namespace": "monster",
            "internalName": "ChestB7",
            "displayName": "Silver Chest(W7)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestC7", <DisplayNameModel>{
            "key": "monster:ChestC7",
            "namespace": "monster",
            "internalName": "ChestC7",
            "displayName": "Golden Chest(W7)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestD7", <DisplayNameModel>{
            "key": "monster:ChestD7",
            "namespace": "monster",
            "internalName": "ChestD7",
            "displayName": "Legendary Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestA8", <DisplayNameModel>{
            "key": "monster:ChestA8",
            "namespace": "monster",
            "internalName": "ChestA8",
            "displayName": "Bronze Chest(W8)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestB8", <DisplayNameModel>{
            "key": "monster:ChestB8",
            "namespace": "monster",
            "internalName": "ChestB8",
            "displayName": "Silver Chest(W8)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestC8", <DisplayNameModel>{
            "key": "monster:ChestC8",
            "namespace": "monster",
            "internalName": "ChestC8",
            "displayName": "Golden Chest(W8)",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:ChestD8", <DisplayNameModel>{
            "key": "monster:ChestD8",
            "namespace": "monster",
            "internalName": "ChestD8",
            "displayName": "Legendary Chest",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:mushPtutorial", <DisplayNameModel>{
            "key": "monster:mushPtutorial",
            "namespace": "monster",
            "internalName": "mushPtutorial",
            "displayName": "Error",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:demonPtutorial", <DisplayNameModel>{
            "key": "monster:demonPtutorial",
            "namespace": "monster",
            "internalName": "demonPtutorial",
            "displayName": "Error",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:AlienTreetutorial", <DisplayNameModel>{
            "key": "monster:AlienTreetutorial",
            "namespace": "monster",
            "internalName": "AlienTreetutorial",
            "displayName": "Error",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Starlight", <DisplayNameModel>{
            "key": "monster:Starlight",
            "namespace": "monster",
            "internalName": "Starlight",
            "displayName": "Error",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:behemoth", <DisplayNameModel>{
            "key": "monster:behemoth",
            "namespace": "monster",
            "internalName": "behemoth",
            "displayName": "Error",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Bravery_Monument", <DisplayNameModel>{
            "key": "monster:Bravery_Monument",
            "namespace": "monster",
            "internalName": "Bravery_Monument",
            "displayName": "Bravery",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Justice_Monument", <DisplayNameModel>{
            "key": "monster:Justice_Monument",
            "namespace": "monster",
            "internalName": "Justice_Monument",
            "displayName": "Justice",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("monster:Wisdom_Monument", <DisplayNameModel>{
            "key": "monster:Wisdom_Monument",
            "namespace": "monster",
            "internalName": "Wisdom_Monument",
            "displayName": "Wisdom",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:TP_Pete", <DisplayNameModel>{
            "key": "npc:TP_Pete",
            "namespace": "npc",
            "internalName": "TP_Pete",
            "displayName": "TP Pete",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Secretkeeper", <DisplayNameModel>{
            "key": "npc:Secretkeeper",
            "namespace": "npc",
            "internalName": "Secretkeeper",
            "displayName": "Secretkeeper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Game_Message", <DisplayNameModel>{
            "key": "npc:Game_Message",
            "namespace": "npc",
            "internalName": "Game_Message",
            "displayName": "Game Message",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Unmade_Character", <DisplayNameModel>{
            "key": "npc:Unmade_Character",
            "namespace": "npc",
            "internalName": "Unmade_Character",
            "displayName": "Unmade Character",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Sprout", <DisplayNameModel>{
            "key": "npc:Sprout",
            "namespace": "npc",
            "internalName": "Sprout",
            "displayName": "Sprout",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Town_Marble", <DisplayNameModel>{
            "key": "npc:Town_Marble",
            "namespace": "npc",
            "internalName": "Town_Marble",
            "displayName": "Town Marble",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Obol_Altar", <DisplayNameModel>{
            "key": "npc:Obol_Altar",
            "namespace": "npc",
            "internalName": "Obol_Altar",
            "displayName": "Obol Altar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Woodsman", <DisplayNameModel>{
            "key": "npc:Woodsman",
            "namespace": "npc",
            "internalName": "Woodsman",
            "displayName": "Woodsman",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Scripticus", <DisplayNameModel>{
            "key": "npc:Scripticus",
            "namespace": "npc",
            "internalName": "Scripticus",
            "displayName": "Scripticus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Krunk", <DisplayNameModel>{
            "key": "npc:Krunk",
            "namespace": "npc",
            "internalName": "Krunk",
            "displayName": "Krunk",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Glumlee", <DisplayNameModel>{
            "key": "npc:Glumlee",
            "namespace": "npc",
            "internalName": "Glumlee",
            "displayName": "Glumlee",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Picnic_Stowaway", <DisplayNameModel>{
            "key": "npc:Picnic_Stowaway",
            "namespace": "npc",
            "internalName": "Picnic_Stowaway",
            "displayName": "Picnic Stowaway",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Hamish", <DisplayNameModel>{
            "key": "npc:Hamish",
            "namespace": "npc",
            "internalName": "Hamish",
            "displayName": "Hamish",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Grasslands_Gary", <DisplayNameModel>{
            "key": "npc:Grasslands_Gary",
            "namespace": "npc",
            "internalName": "Grasslands_Gary",
            "displayName": "Grasslands Gary",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Mr_Pigibank", <DisplayNameModel>{
            "key": "npc:Mr_Pigibank",
            "namespace": "npc",
            "internalName": "Mr_Pigibank",
            "displayName": "Mr Pigibank",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Promotheus", <DisplayNameModel>{
            "key": "npc:Promotheus",
            "namespace": "npc",
            "internalName": "Promotheus",
            "displayName": "Promotheus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Bushlyte", <DisplayNameModel>{
            "key": "npc:Bushlyte",
            "namespace": "npc",
            "internalName": "Bushlyte",
            "displayName": "Bushlyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Rocklyte", <DisplayNameModel>{
            "key": "npc:Rocklyte",
            "namespace": "npc",
            "internalName": "Rocklyte",
            "displayName": "Rocklyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Cactolyte", <DisplayNameModel>{
            "key": "npc:Cactolyte",
            "namespace": "npc",
            "internalName": "Cactolyte",
            "displayName": "Cactolyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Stiltzcho", <DisplayNameModel>{
            "key": "npc:Stiltzcho",
            "namespace": "npc",
            "internalName": "Stiltzcho",
            "displayName": "Stiltzcho",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Funguy", <DisplayNameModel>{
            "key": "npc:Funguy",
            "namespace": "npc",
            "internalName": "Funguy",
            "displayName": "Funguy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Tiki_Chief", <DisplayNameModel>{
            "key": "npc:Tiki_Chief",
            "namespace": "npc",
            "internalName": "Tiki_Chief",
            "displayName": "Tiki Chief",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Dog_Bone", <DisplayNameModel>{
            "key": "npc:Dog_Bone",
            "namespace": "npc",
            "internalName": "Dog_Bone",
            "displayName": "Dog Bone",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Builder_Bird", <DisplayNameModel>{
            "key": "npc:Builder_Bird",
            "namespace": "npc",
            "internalName": "Builder_Bird",
            "displayName": "Builder Bird",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Constructor_Crow", <DisplayNameModel>{
            "key": "npc:Constructor_Crow",
            "namespace": "npc",
            "internalName": "Constructor_Crow",
            "displayName": "Constructor Crow",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Papua_Piggea", <DisplayNameModel>{
            "key": "npc:Papua_Piggea",
            "namespace": "npc",
            "internalName": "Papua_Piggea",
            "displayName": "Papua Piggea",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Desert_Davey", <DisplayNameModel>{
            "key": "npc:Desert_Davey",
            "namespace": "npc",
            "internalName": "Desert_Davey",
            "displayName": "Desert Davey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Mutton", <DisplayNameModel>{
            "key": "npc:Mutton",
            "namespace": "npc",
            "internalName": "Mutton",
            "displayName": "Mutton",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Speccius", <DisplayNameModel>{
            "key": "npc:Speccius",
            "namespace": "npc",
            "internalName": "Speccius",
            "displayName": "Speccius",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Fishpaste97", <DisplayNameModel>{
            "key": "npc:Fishpaste97",
            "namespace": "npc",
            "internalName": "Fishpaste97",
            "displayName": "Fishpaste97",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Scubidew", <DisplayNameModel>{
            "key": "npc:Scubidew",
            "namespace": "npc",
            "internalName": "Scubidew",
            "displayName": "Scubidew",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Whattso", <DisplayNameModel>{
            "key": "npc:Whattso",
            "namespace": "npc",
            "internalName": "Whattso",
            "displayName": "Whattso",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Postboy_Pablob", <DisplayNameModel>{
            "key": "npc:Postboy_Pablob",
            "namespace": "npc",
            "internalName": "Postboy_Pablob",
            "displayName": "Postboy Pablob",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Bandit_Bob", <DisplayNameModel>{
            "key": "npc:Bandit_Bob",
            "namespace": "npc",
            "internalName": "Bandit_Bob",
            "displayName": "Bandit Bob",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Carpetiem", <DisplayNameModel>{
            "key": "npc:Carpetiem",
            "namespace": "npc",
            "internalName": "Carpetiem",
            "displayName": "Carpetiem",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Djonnut", <DisplayNameModel>{
            "key": "npc:Djonnut",
            "namespace": "npc",
            "internalName": "Djonnut",
            "displayName": "Djonnut",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Goldric", <DisplayNameModel>{
            "key": "npc:Goldric",
            "namespace": "npc",
            "internalName": "Goldric",
            "displayName": "Goldric",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Omar_Da_Ogar", <DisplayNameModel>{
            "key": "npc:Omar_Da_Ogar",
            "namespace": "npc",
            "internalName": "Omar_Da_Ogar",
            "displayName": "Omar Da Ogar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Meel", <DisplayNameModel>{
            "key": "npc:Meel",
            "namespace": "npc",
            "internalName": "Meel",
            "displayName": "Meel",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Clown", <DisplayNameModel>{
            "key": "npc:Clown",
            "namespace": "npc",
            "internalName": "Clown",
            "displayName": "Clown",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Snake_Jar", <DisplayNameModel>{
            "key": "npc:Snake_Jar",
            "namespace": "npc",
            "internalName": "Snake_Jar",
            "displayName": "Snake Jar",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Loominadi", <DisplayNameModel>{
            "key": "npc:Loominadi",
            "namespace": "npc",
            "internalName": "Loominadi",
            "displayName": "Loominadi",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Wellington", <DisplayNameModel>{
            "key": "npc:Wellington",
            "namespace": "npc",
            "internalName": "Wellington",
            "displayName": "Wellington",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Dazey", <DisplayNameModel>{
            "key": "npc:Dazey",
            "namespace": "npc",
            "internalName": "Dazey",
            "displayName": "Dazey",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Cowbo_Jones", <DisplayNameModel>{
            "key": "npc:Cowbo_Jones",
            "namespace": "npc",
            "internalName": "Cowbo_Jones",
            "displayName": "Cowbo Jones",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Typhoon", <DisplayNameModel>{
            "key": "npc:Typhoon",
            "namespace": "npc",
            "internalName": "Typhoon",
            "displayName": "Typhoon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Centurion", <DisplayNameModel>{
            "key": "npc:Centurion",
            "namespace": "npc",
            "internalName": "Centurion",
            "displayName": "Centurion",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:XxX_Cattleprod_XxX", <DisplayNameModel>{
            "key": "npc:XxX_Cattleprod_XxX",
            "namespace": "npc",
            "internalName": "XxX_Cattleprod_XxX",
            "displayName": "XxX Cattleprod XxX",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Giftmas_Blobulyte", <DisplayNameModel>{
            "key": "npc:Giftmas_Blobulyte",
            "namespace": "npc",
            "internalName": "Giftmas_Blobulyte",
            "displayName": "Giftmas Blobulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Telescope", <DisplayNameModel>{
            "key": "npc:Telescope",
            "namespace": "npc",
            "internalName": "Telescope",
            "displayName": "Telescope",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Loveulyte", <DisplayNameModel>{
            "key": "npc:Loveulyte",
            "namespace": "npc",
            "internalName": "Loveulyte",
            "displayName": "Loveulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Egggulyte", <DisplayNameModel>{
            "key": "npc:Egggulyte",
            "namespace": "npc",
            "internalName": "Egggulyte",
            "displayName": "Egggulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Iceland_Irwin", <DisplayNameModel>{
            "key": "npc:Iceland_Irwin",
            "namespace": "npc",
            "internalName": "Iceland_Irwin",
            "displayName": "Iceland Irwin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Hoggindaz", <DisplayNameModel>{
            "key": "npc:Hoggindaz",
            "namespace": "npc",
            "internalName": "Hoggindaz",
            "displayName": "Hoggindaz",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Bill_Brr", <DisplayNameModel>{
            "key": "npc:Bill_Brr",
            "namespace": "npc",
            "internalName": "Bill_Brr",
            "displayName": "Bill Brr",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Bellows", <DisplayNameModel>{
            "key": "npc:Bellows",
            "namespace": "npc",
            "internalName": "Bellows",
            "displayName": "Bellows",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Crystalswine", <DisplayNameModel>{
            "key": "npc:Crystalswine",
            "namespace": "npc",
            "internalName": "Crystalswine",
            "displayName": "Crystalswine",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Yondergreen", <DisplayNameModel>{
            "key": "npc:Yondergreen",
            "namespace": "npc",
            "internalName": "Yondergreen",
            "displayName": "Yondergreen",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Worldo", <DisplayNameModel>{
            "key": "npc:Worldo",
            "namespace": "npc",
            "internalName": "Worldo",
            "displayName": "Worldo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Shuvelle", <DisplayNameModel>{
            "key": "npc:Shuvelle",
            "namespace": "npc",
            "internalName": "Shuvelle",
            "displayName": "Shuvelle",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Lonely_Hunter", <DisplayNameModel>{
            "key": "npc:Lonely_Hunter",
            "namespace": "npc",
            "internalName": "Lonely_Hunter",
            "displayName": "Lonely Hunter",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Carpenter_Cardinal", <DisplayNameModel>{
            "key": "npc:Carpenter_Cardinal",
            "namespace": "npc",
            "internalName": "Carpenter_Cardinal",
            "displayName": "Carpenter Cardinal",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Lord_of_the_Hunt", <DisplayNameModel>{
            "key": "npc:Lord_of_the_Hunt",
            "namespace": "npc",
            "internalName": "Lord_of_the_Hunt",
            "displayName": "Lord of the Hunt",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Snouts", <DisplayNameModel>{
            "key": "npc:Snouts",
            "namespace": "npc",
            "internalName": "Snouts",
            "displayName": "Snouts",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Coastiolyte", <DisplayNameModel>{
            "key": "npc:Coastiolyte",
            "namespace": "npc",
            "internalName": "Coastiolyte",
            "displayName": "Coastiolyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Walupiggy", <DisplayNameModel>{
            "key": "npc:Walupiggy",
            "namespace": "npc",
            "internalName": "Walupiggy",
            "displayName": "Walupiggy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Toadstall", <DisplayNameModel>{
            "key": "npc:Toadstall",
            "namespace": "npc",
            "internalName": "Toadstall",
            "displayName": "Toadstall",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Gangster_Gus", <DisplayNameModel>{
            "key": "npc:Gangster_Gus",
            "namespace": "npc",
            "internalName": "Gangster_Gus",
            "displayName": "Gangster Gus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Falloween_Pumpkin", <DisplayNameModel>{
            "key": "npc:Falloween_Pumpkin",
            "namespace": "npc",
            "internalName": "Falloween_Pumpkin",
            "displayName": "Falloween Pumpkin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Capital_P", <DisplayNameModel>{
            "key": "npc:Capital_P",
            "namespace": "npc",
            "internalName": "Capital_P",
            "displayName": "Capital P",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Oinkin", <DisplayNameModel>{
            "key": "npc:Oinkin",
            "namespace": "npc",
            "internalName": "Oinkin",
            "displayName": "Oinkin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Gobo", <DisplayNameModel>{
            "key": "npc:Gobo",
            "namespace": "npc",
            "internalName": "Gobo",
            "displayName": "Gobo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Blobbo", <DisplayNameModel>{
            "key": "npc:Blobbo",
            "namespace": "npc",
            "internalName": "Blobbo",
            "displayName": "Blobbo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Nebula_Neddy", <DisplayNameModel>{
            "key": "npc:Nebula_Neddy",
            "namespace": "npc",
            "internalName": "Nebula_Neddy",
            "displayName": "Nebula Neddy",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Eliteus", <DisplayNameModel>{
            "key": "npc:Eliteus",
            "namespace": "npc",
            "internalName": "Eliteus",
            "displayName": "Eliteus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Masterius", <DisplayNameModel>{
            "key": "npc:Masterius",
            "namespace": "npc",
            "internalName": "Masterius",
            "displayName": "Masterius",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Slargon", <DisplayNameModel>{
            "key": "npc:Slargon",
            "namespace": "npc",
            "internalName": "Slargon",
            "displayName": "Slargon",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Pirate_Porkchop", <DisplayNameModel>{
            "key": "npc:Pirate_Porkchop",
            "namespace": "npc",
            "internalName": "Pirate_Porkchop",
            "displayName": "Pirate Porkchop",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Poigu", <DisplayNameModel>{
            "key": "npc:Poigu",
            "namespace": "npc",
            "internalName": "Poigu",
            "displayName": "Poigu",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Muhmuguh", <DisplayNameModel>{
            "key": "npc:Muhmuguh",
            "namespace": "npc",
            "internalName": "Muhmuguh",
            "displayName": "Muhmuguh",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Lava_Larry", <DisplayNameModel>{
            "key": "npc:Lava_Larry",
            "namespace": "npc",
            "internalName": "Lava_Larry",
            "displayName": "Lava Larry",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Spirit_Sungmin", <DisplayNameModel>{
            "key": "npc:Spirit_Sungmin",
            "namespace": "npc",
            "internalName": "Spirit_Sungmin",
            "displayName": "Spirit Sungmin",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Wavey_Wayne", <DisplayNameModel>{
            "key": "npc:Wavey_Wayne",
            "namespace": "npc",
            "internalName": "Wavey_Wayne",
            "displayName": "Wavey Wayne",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Rift_Ripper", <DisplayNameModel>{
            "key": "npc:Rift_Ripper",
            "namespace": "npc",
            "internalName": "Rift_Ripper",
            "displayName": "Rift Ripper",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Nebulyte", <DisplayNameModel>{
            "key": "npc:Nebulyte",
            "namespace": "npc",
            "internalName": "Nebulyte",
            "displayName": "Nebulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Bubbulyte", <DisplayNameModel>{
            "key": "npc:Bubbulyte",
            "namespace": "npc",
            "internalName": "Bubbulyte",
            "displayName": "Bubbulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Tired_Mole", <DisplayNameModel>{
            "key": "npc:Tired_Mole",
            "namespace": "npc",
            "internalName": "Tired_Mole",
            "displayName": "Tired Mole",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Monolith", <DisplayNameModel>{
            "key": "npc:Monolith",
            "namespace": "npc",
            "internalName": "Monolith",
            "displayName": "Monolith",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Royal_Worm", <DisplayNameModel>{
            "key": "npc:Royal_Worm",
            "namespace": "npc",
            "internalName": "Royal_Worm",
            "displayName": "Royal Worm",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Lafu_Shi", <DisplayNameModel>{
            "key": "npc:Lafu_Shi",
            "namespace": "npc",
            "internalName": "Lafu_Shi",
            "displayName": "Lafu Shi",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Hoov", <DisplayNameModel>{
            "key": "npc:Hoov",
            "namespace": "npc",
            "internalName": "Hoov",
            "displayName": "Hoov",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Woodlin_Elder", <DisplayNameModel>{
            "key": "npc:Woodlin_Elder",
            "namespace": "npc",
            "internalName": "Woodlin_Elder",
            "displayName": "Woodlin Elder",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Tribal_Shaman", <DisplayNameModel>{
            "key": "npc:Tribal_Shaman",
            "namespace": "npc",
            "internalName": "Tribal_Shaman",
            "displayName": "Tribal Shaman",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Sussy_Gene", <DisplayNameModel>{
            "key": "npc:Sussy_Gene",
            "namespace": "npc",
            "internalName": "Sussy_Gene",
            "displayName": "Sussy Gene",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Legumulyte", <DisplayNameModel>{
            "key": "npc:Legumulyte",
            "namespace": "npc",
            "internalName": "Legumulyte",
            "displayName": "Legumulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Potti", <DisplayNameModel>{
            "key": "npc:Potti",
            "namespace": "npc",
            "internalName": "Potti",
            "displayName": "Potti",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Humble_Hugh", <DisplayNameModel>{
            "key": "npc:Humble_Hugh",
            "namespace": "npc",
            "internalName": "Humble_Hugh",
            "displayName": "Humble Hugh",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Coralcave_Prince", <DisplayNameModel>{
            "key": "npc:Coralcave_Prince",
            "namespace": "npc",
            "internalName": "Coralcave_Prince",
            "displayName": "Coralcave Prince",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Sad_Urie", <DisplayNameModel>{
            "key": "npc:Sad_Urie",
            "namespace": "npc",
            "internalName": "Sad_Urie",
            "displayName": "Sad Urie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Snootie", <DisplayNameModel>{
            "key": "npc:Snootie",
            "namespace": "npc",
            "internalName": "Snootie",
            "displayName": "Snootie",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Bloo_Radley", <DisplayNameModel>{
            "key": "npc:Bloo_Radley",
            "namespace": "npc",
            "internalName": "Bloo_Radley",
            "displayName": "Bloo Radley",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Toobus_Goobus", <DisplayNameModel>{
            "key": "npc:Toobus_Goobus",
            "namespace": "npc",
            "internalName": "Toobus_Goobus",
            "displayName": "Toobus Goobus",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Bort", <DisplayNameModel>{
            "key": "npc:Bort",
            "namespace": "npc",
            "internalName": "Bort",
            "displayName": "Bort",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Luckulyte", <DisplayNameModel>{
            "key": "npc:Luckulyte",
            "namespace": "npc",
            "internalName": "Luckulyte",
            "displayName": "Luckulyte",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Zenelith", <DisplayNameModel>{
            "key": "npc:Zenelith",
            "namespace": "npc",
            "internalName": "Zenelith",
            "displayName": "Zenelith",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Coral_Kid", <DisplayNameModel>{
            "key": "npc:Coral_Kid",
            "namespace": "npc",
            "internalName": "Coral_Kid",
            "displayName": "Coral Kid",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Musselini", <DisplayNameModel>{
            "key": "npc:Musselini",
            "namespace": "npc",
            "internalName": "Musselini",
            "displayName": "Musselini",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Forest_Soul", <DisplayNameModel>{
            "key": "npc:Forest_Soul",
            "namespace": "npc",
            "internalName": "Forest_Soul",
            "displayName": "Forest Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Dune_Soul", <DisplayNameModel>{
            "key": "npc:Dune_Soul",
            "namespace": "npc",
            "internalName": "Dune_Soul",
            "displayName": "Dune Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Root_Soul", <DisplayNameModel>{
            "key": "npc:Root_Soul",
            "namespace": "npc",
            "internalName": "Root_Soul",
            "displayName": "Root Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Frigid_Soul", <DisplayNameModel>{
            "key": "npc:Frigid_Soul",
            "namespace": "npc",
            "internalName": "Frigid_Soul",
            "displayName": "Frigid Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Squish_Soul", <DisplayNameModel>{
            "key": "npc:Squish_Soul",
            "namespace": "npc",
            "internalName": "Squish_Soul",
            "displayName": "Squish Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Oozie_Soul", <DisplayNameModel>{
            "key": "npc:Oozie_Soul",
            "namespace": "npc",
            "internalName": "Oozie_Soul",
            "displayName": "Oozie Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Brezy_Soul", <DisplayNameModel>{
            "key": "npc:Brezy_Soul",
            "namespace": "npc",
            "internalName": "Brezy_Soul",
            "displayName": "Brezy Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Deeps_Soul", <DisplayNameModel>{
            "key": "npc:Deeps_Soul",
            "namespace": "npc",
            "internalName": "Deeps_Soul",
            "displayName": "Deeps Soul",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Keymaster", <DisplayNameModel>{
            "key": "npc:Keymaster",
            "namespace": "npc",
            "internalName": "Keymaster",
            "displayName": "Keymaster",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Pet_Dog", <DisplayNameModel>{
            "key": "npc:Pet_Dog",
            "namespace": "npc",
            "internalName": "Pet_Dog",
            "displayName": "Pet Dog",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Minehead", <DisplayNameModel>{
            "key": "npc:Minehead",
            "namespace": "npc",
            "internalName": "Minehead",
            "displayName": "Minehead",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:D._Coral", <DisplayNameModel>{
            "key": "npc:D._Coral",
            "namespace": "npc",
            "internalName": "D._Coral",
            "displayName": "D. Coral",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Glimbo", <DisplayNameModel>{
            "key": "npc:Glimbo",
            "namespace": "npc",
            "internalName": "Glimbo",
            "displayName": "Glimbo",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Sushi_Station", <DisplayNameModel>{
            "key": "npc:Sushi_Station",
            "namespace": "npc",
            "internalName": "Sushi_Station",
            "displayName": "Sushi Station",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:The_Button", <DisplayNameModel>{
            "key": "npc:The_Button",
            "namespace": "npc",
            "internalName": "The_Button",
            "displayName": "The Button",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("npc:Jelly", <DisplayNameModel>{
            "key": "npc:Jelly",
            "namespace": "npc",
            "internalName": "Jelly",
            "displayName": "Jelly",
            "decidedBy": DecidedByEnum.GAME
        }),
        new DisplayNameBase("card:A0", <DisplayNameModel>{
            "key": "card:A0",
            "namespace": "card",
            "internalName": "A0",
            "displayName": "Green Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA0", <DisplayNameModel>{
            "key": "item:CardsA0",
            "namespace": "item",
            "internalName": "CardsA0",
            "displayName": "Green Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A1", <DisplayNameModel>{
            "key": "card:A1",
            "namespace": "card",
            "internalName": "A1",
            "displayName": "Red Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA1", <DisplayNameModel>{
            "key": "item:CardsA1",
            "namespace": "item",
            "internalName": "CardsA1",
            "displayName": "Red Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A2", <DisplayNameModel>{
            "key": "card:A2",
            "namespace": "card",
            "internalName": "A2",
            "displayName": "Frog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA2", <DisplayNameModel>{
            "key": "item:CardsA2",
            "namespace": "item",
            "internalName": "CardsA2",
            "displayName": "Frog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A3", <DisplayNameModel>{
            "key": "card:A3",
            "namespace": "card",
            "internalName": "A3",
            "displayName": "Bored Bean Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA3", <DisplayNameModel>{
            "key": "item:CardsA3",
            "namespace": "item",
            "internalName": "CardsA3",
            "displayName": "Bored Bean Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A4", <DisplayNameModel>{
            "key": "card:A4",
            "namespace": "card",
            "internalName": "A4",
            "displayName": "Slime Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA4", <DisplayNameModel>{
            "key": "item:CardsA4",
            "namespace": "item",
            "internalName": "CardsA4",
            "displayName": "Slime Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A5", <DisplayNameModel>{
            "key": "card:A5",
            "namespace": "card",
            "internalName": "A5",
            "displayName": "Baby Boa Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA5", <DisplayNameModel>{
            "key": "item:CardsA5",
            "namespace": "item",
            "internalName": "CardsA5",
            "displayName": "Baby Boa Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A6", <DisplayNameModel>{
            "key": "card:A6",
            "namespace": "card",
            "internalName": "A6",
            "displayName": "Carrotman Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA6", <DisplayNameModel>{
            "key": "item:CardsA6",
            "namespace": "item",
            "internalName": "CardsA6",
            "displayName": "Carrotman Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A7", <DisplayNameModel>{
            "key": "card:A7",
            "namespace": "card",
            "internalName": "A7",
            "displayName": "Glublin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA7", <DisplayNameModel>{
            "key": "item:CardsA7",
            "namespace": "item",
            "internalName": "CardsA7",
            "displayName": "Glublin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A8", <DisplayNameModel>{
            "key": "card:A8",
            "namespace": "card",
            "internalName": "A8",
            "displayName": "Wode Board Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA8", <DisplayNameModel>{
            "key": "item:CardsA8",
            "namespace": "item",
            "internalName": "CardsA8",
            "displayName": "Wode Board Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A9", <DisplayNameModel>{
            "key": "card:A9",
            "namespace": "card",
            "internalName": "A9",
            "displayName": "Gigafrog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA9", <DisplayNameModel>{
            "key": "item:CardsA9",
            "namespace": "item",
            "internalName": "CardsA9",
            "displayName": "Gigafrog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A10", <DisplayNameModel>{
            "key": "card:A10",
            "namespace": "card",
            "internalName": "A10",
            "displayName": "Poop Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA10", <DisplayNameModel>{
            "key": "item:CardsA10",
            "namespace": "item",
            "internalName": "CardsA10",
            "displayName": "Poop Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A11", <DisplayNameModel>{
            "key": "card:A11",
            "namespace": "card",
            "internalName": "A11",
            "displayName": "Rat Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA11", <DisplayNameModel>{
            "key": "item:CardsA11",
            "namespace": "item",
            "internalName": "CardsA11",
            "displayName": "Rat Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A12", <DisplayNameModel>{
            "key": "card:A12",
            "namespace": "card",
            "internalName": "A12",
            "displayName": "Walking Stick Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA12", <DisplayNameModel>{
            "key": "item:CardsA12",
            "namespace": "item",
            "internalName": "CardsA12",
            "displayName": "Walking Stick Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A13", <DisplayNameModel>{
            "key": "card:A13",
            "namespace": "card",
            "internalName": "A13",
            "displayName": "Nutto Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA13", <DisplayNameModel>{
            "key": "item:CardsA13",
            "namespace": "item",
            "internalName": "CardsA13",
            "displayName": "Nutto Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A14", <DisplayNameModel>{
            "key": "card:A14",
            "namespace": "card",
            "internalName": "A14",
            "displayName": "Crystal Carrot Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA14", <DisplayNameModel>{
            "key": "item:CardsA14",
            "namespace": "item",
            "internalName": "CardsA14",
            "displayName": "Crystal Carrot Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A16", <DisplayNameModel>{
            "key": "card:A16",
            "namespace": "card",
            "internalName": "A16",
            "displayName": "Wood Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA16", <DisplayNameModel>{
            "key": "item:CardsA16",
            "namespace": "item",
            "internalName": "CardsA16",
            "displayName": "Wood Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B1", <DisplayNameModel>{
            "key": "card:B1",
            "namespace": "card",
            "internalName": "B1",
            "displayName": "Sandy Pot Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB1", <DisplayNameModel>{
            "key": "item:CardsB1",
            "namespace": "item",
            "internalName": "CardsB1",
            "displayName": "Sandy Pot Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B2", <DisplayNameModel>{
            "key": "card:B2",
            "namespace": "card",
            "internalName": "B2",
            "displayName": "Mimic Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB2", <DisplayNameModel>{
            "key": "item:CardsB2",
            "namespace": "item",
            "internalName": "CardsB2",
            "displayName": "Mimic Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B3", <DisplayNameModel>{
            "key": "card:B3",
            "namespace": "card",
            "internalName": "B3",
            "displayName": "Crabcake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB3", <DisplayNameModel>{
            "key": "item:CardsB3",
            "namespace": "item",
            "internalName": "CardsB3",
            "displayName": "Crabcake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B4", <DisplayNameModel>{
            "key": "card:B4",
            "namespace": "card",
            "internalName": "B4",
            "displayName": "Mafioso Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB4", <DisplayNameModel>{
            "key": "item:CardsB4",
            "namespace": "item",
            "internalName": "CardsB4",
            "displayName": "Mafioso Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B5", <DisplayNameModel>{
            "key": "card:B5",
            "namespace": "card",
            "internalName": "B5",
            "displayName": "Sand Castle Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB5", <DisplayNameModel>{
            "key": "item:CardsB5",
            "namespace": "item",
            "internalName": "CardsB5",
            "displayName": "Sand Castle Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B6", <DisplayNameModel>{
            "key": "card:B6",
            "namespace": "card",
            "internalName": "B6",
            "displayName": "Pincermin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB6", <DisplayNameModel>{
            "key": "item:CardsB6",
            "namespace": "item",
            "internalName": "CardsB6",
            "displayName": "Pincermin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B7", <DisplayNameModel>{
            "key": "card:B7",
            "namespace": "card",
            "internalName": "B7",
            "displayName": "Mashed Potato Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB7", <DisplayNameModel>{
            "key": "item:CardsB7",
            "namespace": "item",
            "internalName": "CardsB7",
            "displayName": "Mashed Potato Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B8", <DisplayNameModel>{
            "key": "card:B8",
            "namespace": "card",
            "internalName": "B8",
            "displayName": "Tyson Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB8", <DisplayNameModel>{
            "key": "item:CardsB8",
            "namespace": "item",
            "internalName": "CardsB8",
            "displayName": "Tyson Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B9", <DisplayNameModel>{
            "key": "card:B9",
            "namespace": "card",
            "internalName": "B9",
            "displayName": "Moonmoon Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB9", <DisplayNameModel>{
            "key": "item:CardsB9",
            "namespace": "item",
            "internalName": "CardsB9",
            "displayName": "Moonmoon Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B10", <DisplayNameModel>{
            "key": "card:B10",
            "namespace": "card",
            "internalName": "B10",
            "displayName": "Sand Giant Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB10", <DisplayNameModel>{
            "key": "item:CardsB10",
            "namespace": "item",
            "internalName": "CardsB10",
            "displayName": "Sand Giant Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B11", <DisplayNameModel>{
            "key": "card:B11",
            "namespace": "card",
            "internalName": "B11",
            "displayName": "Snelbie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB11", <DisplayNameModel>{
            "key": "item:CardsB11",
            "namespace": "item",
            "internalName": "CardsB11",
            "displayName": "Snelbie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B12", <DisplayNameModel>{
            "key": "card:B12",
            "namespace": "card",
            "internalName": "B12",
            "displayName": "Dig Doug Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB12", <DisplayNameModel>{
            "key": "item:CardsB12",
            "namespace": "item",
            "internalName": "CardsB12",
            "displayName": "Dig Doug Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B13", <DisplayNameModel>{
            "key": "card:B13",
            "namespace": "card",
            "internalName": "B13",
            "displayName": "Crystal Crabal Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB13", <DisplayNameModel>{
            "key": "item:CardsB13",
            "namespace": "item",
            "internalName": "CardsB13",
            "displayName": "Crystal Crabal Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:B14", <DisplayNameModel>{
            "key": "card:B14",
            "namespace": "card",
            "internalName": "B14",
            "displayName": "Bandit Bob Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsB14", <DisplayNameModel>{
            "key": "item:CardsB14",
            "namespace": "item",
            "internalName": "CardsB14",
            "displayName": "Bandit Bob Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C1", <DisplayNameModel>{
            "key": "card:C1",
            "namespace": "card",
            "internalName": "C1",
            "displayName": "Copper Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC1", <DisplayNameModel>{
            "key": "item:CardsC1",
            "namespace": "item",
            "internalName": "CardsC1",
            "displayName": "Copper Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C2", <DisplayNameModel>{
            "key": "card:C2",
            "namespace": "card",
            "internalName": "C2",
            "displayName": "Iron Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC2", <DisplayNameModel>{
            "key": "item:CardsC2",
            "namespace": "item",
            "internalName": "CardsC2",
            "displayName": "Iron Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C3", <DisplayNameModel>{
            "key": "card:C3",
            "namespace": "card",
            "internalName": "C3",
            "displayName": "Gold Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC3", <DisplayNameModel>{
            "key": "item:CardsC3",
            "namespace": "item",
            "internalName": "CardsC3",
            "displayName": "Gold Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C16", <DisplayNameModel>{
            "key": "card:C16",
            "namespace": "card",
            "internalName": "C16",
            "displayName": "Fire Forge Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC16", <DisplayNameModel>{
            "key": "item:CardsC16",
            "namespace": "item",
            "internalName": "CardsC16",
            "displayName": "Fire Forge Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C4", <DisplayNameModel>{
            "key": "card:C4",
            "namespace": "card",
            "internalName": "C4",
            "displayName": "Oak Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC4", <DisplayNameModel>{
            "key": "item:CardsC4",
            "namespace": "item",
            "internalName": "CardsC4",
            "displayName": "Oak Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C5", <DisplayNameModel>{
            "key": "card:C5",
            "namespace": "card",
            "internalName": "C5",
            "displayName": "Bleach Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC5", <DisplayNameModel>{
            "key": "item:CardsC5",
            "namespace": "item",
            "internalName": "CardsC5",
            "displayName": "Bleach Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C6", <DisplayNameModel>{
            "key": "card:C6",
            "namespace": "card",
            "internalName": "C6",
            "displayName": "Jungle Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC6", <DisplayNameModel>{
            "key": "item:CardsC6",
            "namespace": "item",
            "internalName": "CardsC6",
            "displayName": "Jungle Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C7", <DisplayNameModel>{
            "key": "card:C7",
            "namespace": "card",
            "internalName": "C7",
            "displayName": "Forest Fibres Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC7", <DisplayNameModel>{
            "key": "item:CardsC7",
            "namespace": "item",
            "internalName": "CardsC7",
            "displayName": "Forest Fibres Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C8", <DisplayNameModel>{
            "key": "card:C8",
            "namespace": "card",
            "internalName": "C8",
            "displayName": "Goldfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC8", <DisplayNameModel>{
            "key": "item:CardsC8",
            "namespace": "item",
            "internalName": "CardsC8",
            "displayName": "Goldfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C9", <DisplayNameModel>{
            "key": "card:C9",
            "namespace": "card",
            "internalName": "C9",
            "displayName": "Hermit Can Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC9", <DisplayNameModel>{
            "key": "item:CardsC9",
            "namespace": "item",
            "internalName": "CardsC9",
            "displayName": "Hermit Can Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C10", <DisplayNameModel>{
            "key": "card:C10",
            "namespace": "card",
            "internalName": "C10",
            "displayName": "Jellyfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC10", <DisplayNameModel>{
            "key": "item:CardsC10",
            "namespace": "item",
            "internalName": "CardsC10",
            "displayName": "Jellyfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C11", <DisplayNameModel>{
            "key": "card:C11",
            "namespace": "card",
            "internalName": "C11",
            "displayName": "Fly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC11", <DisplayNameModel>{
            "key": "item:CardsC11",
            "namespace": "item",
            "internalName": "CardsC11",
            "displayName": "Fly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:C12", <DisplayNameModel>{
            "key": "card:C12",
            "namespace": "card",
            "internalName": "C12",
            "displayName": "Butterfly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsC12", <DisplayNameModel>{
            "key": "item:CardsC12",
            "namespace": "item",
            "internalName": "CardsC12",
            "displayName": "Butterfly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D2", <DisplayNameModel>{
            "key": "card:D2",
            "namespace": "card",
            "internalName": "D2",
            "displayName": "Platinum Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD2", <DisplayNameModel>{
            "key": "item:CardsD2",
            "namespace": "item",
            "internalName": "CardsD2",
            "displayName": "Platinum Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D1", <DisplayNameModel>{
            "key": "card:D1",
            "namespace": "card",
            "internalName": "D1",
            "displayName": "Dementia Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD1", <DisplayNameModel>{
            "key": "item:CardsD1",
            "namespace": "item",
            "internalName": "CardsD1",
            "displayName": "Dementia Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D3", <DisplayNameModel>{
            "key": "card:D3",
            "namespace": "card",
            "internalName": "D3",
            "displayName": "Void Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD3", <DisplayNameModel>{
            "key": "item:CardsD3",
            "namespace": "item",
            "internalName": "CardsD3",
            "displayName": "Void Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D4", <DisplayNameModel>{
            "key": "card:D4",
            "namespace": "card",
            "internalName": "D4",
            "displayName": "Lustre Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD4", <DisplayNameModel>{
            "key": "item:CardsD4",
            "namespace": "item",
            "internalName": "CardsD4",
            "displayName": "Lustre Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D16", <DisplayNameModel>{
            "key": "card:D16",
            "namespace": "card",
            "internalName": "D16",
            "displayName": "Cinder Forge Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD16", <DisplayNameModel>{
            "key": "item:CardsD16",
            "namespace": "item",
            "internalName": "CardsD16",
            "displayName": "Cinder Forge Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D7", <DisplayNameModel>{
            "key": "card:D7",
            "namespace": "card",
            "internalName": "D7",
            "displayName": "Tropilogs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD7", <DisplayNameModel>{
            "key": "item:CardsD7",
            "namespace": "item",
            "internalName": "CardsD7",
            "displayName": "Tropilogs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D5", <DisplayNameModel>{
            "key": "card:D5",
            "namespace": "card",
            "internalName": "D5",
            "displayName": "Potty Rolls Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD5", <DisplayNameModel>{
            "key": "item:CardsD5",
            "namespace": "item",
            "internalName": "CardsD5",
            "displayName": "Potty Rolls Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D6", <DisplayNameModel>{
            "key": "card:D6",
            "namespace": "card",
            "internalName": "D6",
            "displayName": "Veiny Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD6", <DisplayNameModel>{
            "key": "item:CardsD6",
            "namespace": "item",
            "internalName": "CardsD6",
            "displayName": "Veiny Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D8", <DisplayNameModel>{
            "key": "card:D8",
            "namespace": "card",
            "internalName": "D8",
            "displayName": "Tundra Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD8", <DisplayNameModel>{
            "key": "item:CardsD8",
            "namespace": "item",
            "internalName": "CardsD8",
            "displayName": "Tundra Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F2", <DisplayNameModel>{
            "key": "card:F2",
            "namespace": "card",
            "internalName": "F2",
            "displayName": "Wispy Lumber Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF2", <DisplayNameModel>{
            "key": "item:CardsF2",
            "namespace": "item",
            "internalName": "CardsF2",
            "displayName": "Wispy Lumber Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F13", <DisplayNameModel>{
            "key": "card:F13",
            "namespace": "card",
            "internalName": "F13",
            "displayName": "Alien Hive Chunk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF13", <DisplayNameModel>{
            "key": "item:CardsF13",
            "namespace": "item",
            "internalName": "CardsF13",
            "displayName": "Alien Hive Chunk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F12", <DisplayNameModel>{
            "key": "card:F12",
            "namespace": "card",
            "internalName": "F12",
            "displayName": "Cubed Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF12", <DisplayNameModel>{
            "key": "item:CardsF12",
            "namespace": "item",
            "internalName": "CardsF12",
            "displayName": "Cubed Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D11", <DisplayNameModel>{
            "key": "card:D11",
            "namespace": "card",
            "internalName": "D11",
            "displayName": "Bloach Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD11", <DisplayNameModel>{
            "key": "item:CardsD11",
            "namespace": "item",
            "internalName": "CardsD11",
            "displayName": "Bloach Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F20", <DisplayNameModel>{
            "key": "card:F20",
            "namespace": "card",
            "internalName": "F20",
            "displayName": "Skelefish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF20", <DisplayNameModel>{
            "key": "item:CardsF20",
            "namespace": "item",
            "internalName": "CardsF20",
            "displayName": "Skelefish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F21", <DisplayNameModel>{
            "key": "card:F21",
            "namespace": "card",
            "internalName": "F21",
            "displayName": "Sand Shark Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF21", <DisplayNameModel>{
            "key": "item:CardsF21",
            "namespace": "item",
            "internalName": "CardsF21",
            "displayName": "Sand Shark Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F22", <DisplayNameModel>{
            "key": "card:F22",
            "namespace": "card",
            "internalName": "F22",
            "displayName": "Manta Ray Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF22", <DisplayNameModel>{
            "key": "item:CardsF22",
            "namespace": "item",
            "internalName": "CardsF22",
            "displayName": "Manta Ray Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F23", <DisplayNameModel>{
            "key": "card:F23",
            "namespace": "card",
            "internalName": "F23",
            "displayName": "Kraken Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF23", <DisplayNameModel>{
            "key": "item:CardsF23",
            "namespace": "item",
            "internalName": "CardsF23",
            "displayName": "Kraken Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D10", <DisplayNameModel>{
            "key": "card:D10",
            "namespace": "card",
            "internalName": "D10",
            "displayName": "Sentient Cereal Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD10", <DisplayNameModel>{
            "key": "item:CardsD10",
            "namespace": "item",
            "internalName": "CardsD10",
            "displayName": "Sentient Cereal Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D9", <DisplayNameModel>{
            "key": "card:D9",
            "namespace": "card",
            "internalName": "D9",
            "displayName": "Fruitfly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD9", <DisplayNameModel>{
            "key": "item:CardsD9",
            "namespace": "item",
            "internalName": "CardsD9",
            "displayName": "Fruitfly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F8", <DisplayNameModel>{
            "key": "card:F8",
            "namespace": "card",
            "internalName": "F8",
            "displayName": "Mosquisnow Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF8", <DisplayNameModel>{
            "key": "item:CardsF8",
            "namespace": "item",
            "internalName": "CardsF8",
            "displayName": "Mosquisnow Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F9", <DisplayNameModel>{
            "key": "card:F9",
            "namespace": "card",
            "internalName": "F9",
            "displayName": "Flycicle Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF9", <DisplayNameModel>{
            "key": "item:CardsF9",
            "namespace": "item",
            "internalName": "CardsF9",
            "displayName": "Flycicle Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F14", <DisplayNameModel>{
            "key": "card:F14",
            "namespace": "card",
            "internalName": "F14",
            "displayName": "Worker Bee Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF14", <DisplayNameModel>{
            "key": "item:CardsF14",
            "namespace": "item",
            "internalName": "CardsF14",
            "displayName": "Worker Bee Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D17", <DisplayNameModel>{
            "key": "card:D17",
            "namespace": "card",
            "internalName": "D17",
            "displayName": "Forest Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD17", <DisplayNameModel>{
            "key": "item:CardsD17",
            "namespace": "item",
            "internalName": "CardsD17",
            "displayName": "Forest Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D18", <DisplayNameModel>{
            "key": "card:D18",
            "namespace": "card",
            "internalName": "D18",
            "displayName": "Dune Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD18", <DisplayNameModel>{
            "key": "item:CardsD18",
            "namespace": "item",
            "internalName": "CardsD18",
            "displayName": "Dune Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F3", <DisplayNameModel>{
            "key": "card:F3",
            "namespace": "card",
            "internalName": "F3",
            "displayName": "Rooted Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF3", <DisplayNameModel>{
            "key": "item:CardsF3",
            "namespace": "item",
            "internalName": "CardsF3",
            "displayName": "Rooted Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F10", <DisplayNameModel>{
            "key": "card:F10",
            "namespace": "card",
            "internalName": "F10",
            "displayName": "Frigid Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF10", <DisplayNameModel>{
            "key": "item:CardsF10",
            "namespace": "item",
            "internalName": "CardsF10",
            "displayName": "Frigid Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D19", <DisplayNameModel>{
            "key": "card:D19",
            "namespace": "card",
            "internalName": "D19",
            "displayName": "Froge Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD19", <DisplayNameModel>{
            "key": "item:CardsD19",
            "namespace": "item",
            "internalName": "CardsD19",
            "displayName": "Froge Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D20", <DisplayNameModel>{
            "key": "card:D20",
            "namespace": "card",
            "internalName": "D20",
            "displayName": "Crabbo Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD20", <DisplayNameModel>{
            "key": "item:CardsD20",
            "namespace": "item",
            "internalName": "CardsD20",
            "displayName": "Crabbo Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:D21", <DisplayNameModel>{
            "key": "card:D21",
            "namespace": "card",
            "internalName": "D21",
            "displayName": "Scorpie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsD21", <DisplayNameModel>{
            "key": "item:CardsD21",
            "namespace": "item",
            "internalName": "CardsD21",
            "displayName": "Scorpie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F4", <DisplayNameModel>{
            "key": "card:F4",
            "namespace": "card",
            "internalName": "F4",
            "displayName": "Mousey Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF4", <DisplayNameModel>{
            "key": "item:CardsF4",
            "namespace": "item",
            "internalName": "CardsF4",
            "displayName": "Mousey Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F5", <DisplayNameModel>{
            "key": "card:F5",
            "namespace": "card",
            "internalName": "F5",
            "displayName": "Owlio Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF5", <DisplayNameModel>{
            "key": "item:CardsF5",
            "namespace": "item",
            "internalName": "CardsF5",
            "displayName": "Owlio Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E0", <DisplayNameModel>{
            "key": "card:E0",
            "namespace": "card",
            "internalName": "E0",
            "displayName": "Sheepie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE0", <DisplayNameModel>{
            "key": "item:CardsE0",
            "namespace": "item",
            "internalName": "CardsE0",
            "displayName": "Sheepie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E1", <DisplayNameModel>{
            "key": "card:E1",
            "namespace": "card",
            "internalName": "E1",
            "displayName": "Frost Flake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE1", <DisplayNameModel>{
            "key": "item:CardsE1",
            "namespace": "item",
            "internalName": "CardsE1",
            "displayName": "Frost Flake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E2", <DisplayNameModel>{
            "key": "card:E2",
            "namespace": "card",
            "internalName": "E2",
            "displayName": "Sir Stache Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE2", <DisplayNameModel>{
            "key": "item:CardsE2",
            "namespace": "item",
            "internalName": "CardsE2",
            "displayName": "Sir Stache Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E3", <DisplayNameModel>{
            "key": "card:E3",
            "namespace": "card",
            "internalName": "E3",
            "displayName": "Bloque Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE3", <DisplayNameModel>{
            "key": "item:CardsE3",
            "namespace": "item",
            "internalName": "CardsE3",
            "displayName": "Bloque Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E4", <DisplayNameModel>{
            "key": "card:E4",
            "namespace": "card",
            "internalName": "E4",
            "displayName": "Mamooth Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE4", <DisplayNameModel>{
            "key": "item:CardsE4",
            "namespace": "item",
            "internalName": "CardsE4",
            "displayName": "Mamooth Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E5", <DisplayNameModel>{
            "key": "card:E5",
            "namespace": "card",
            "internalName": "E5",
            "displayName": "Snowman Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE5", <DisplayNameModel>{
            "key": "item:CardsE5",
            "namespace": "item",
            "internalName": "CardsE5",
            "displayName": "Snowman Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E6", <DisplayNameModel>{
            "key": "card:E6",
            "namespace": "card",
            "internalName": "E6",
            "displayName": "Penguin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE6", <DisplayNameModel>{
            "key": "item:CardsE6",
            "namespace": "item",
            "internalName": "CardsE6",
            "displayName": "Penguin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E7", <DisplayNameModel>{
            "key": "card:E7",
            "namespace": "card",
            "internalName": "E7",
            "displayName": "Thermister Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE7", <DisplayNameModel>{
            "key": "item:CardsE7",
            "namespace": "item",
            "internalName": "CardsE7",
            "displayName": "Thermister Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E8", <DisplayNameModel>{
            "key": "card:E8",
            "namespace": "card",
            "internalName": "E8",
            "displayName": "Quenchie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE8", <DisplayNameModel>{
            "key": "item:CardsE8",
            "namespace": "item",
            "internalName": "CardsE8",
            "displayName": "Quenchie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E9", <DisplayNameModel>{
            "key": "card:E9",
            "namespace": "card",
            "internalName": "E9",
            "displayName": "Cryosnake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE9", <DisplayNameModel>{
            "key": "item:CardsE9",
            "namespace": "item",
            "internalName": "CardsE9",
            "displayName": "Cryosnake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E10", <DisplayNameModel>{
            "key": "card:E10",
            "namespace": "card",
            "internalName": "E10",
            "displayName": "Bop Box Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE10", <DisplayNameModel>{
            "key": "item:CardsE10",
            "namespace": "item",
            "internalName": "CardsE10",
            "displayName": "Bop Box Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E11", <DisplayNameModel>{
            "key": "card:E11",
            "namespace": "card",
            "internalName": "E11",
            "displayName": "Neyeptune Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE11", <DisplayNameModel>{
            "key": "item:CardsE11",
            "namespace": "item",
            "internalName": "CardsE11",
            "displayName": "Neyeptune Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E14", <DisplayNameModel>{
            "key": "card:E14",
            "namespace": "card",
            "internalName": "E14",
            "displayName": "Dedotated Ram Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE14", <DisplayNameModel>{
            "key": "item:CardsE14",
            "namespace": "item",
            "internalName": "CardsE14",
            "displayName": "Dedotated Ram Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E12", <DisplayNameModel>{
            "key": "card:E12",
            "namespace": "card",
            "internalName": "E12",
            "displayName": "Xylobone Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE12", <DisplayNameModel>{
            "key": "item:CardsE12",
            "namespace": "item",
            "internalName": "CardsE12",
            "displayName": "Xylobone Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E13", <DisplayNameModel>{
            "key": "card:E13",
            "namespace": "card",
            "internalName": "E13",
            "displayName": "Bloodbone Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE13", <DisplayNameModel>{
            "key": "item:CardsE13",
            "namespace": "item",
            "internalName": "CardsE13",
            "displayName": "Bloodbone Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:E15", <DisplayNameModel>{
            "key": "card:E15",
            "namespace": "card",
            "internalName": "E15",
            "displayName": "Crystal Cattle Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsE15", <DisplayNameModel>{
            "key": "item:CardsE15",
            "namespace": "item",
            "internalName": "CardsE15",
            "displayName": "Crystal Cattle Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F16", <DisplayNameModel>{
            "key": "card:F16",
            "namespace": "card",
            "internalName": "F16",
            "displayName": "Starfire Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF16", <DisplayNameModel>{
            "key": "item:CardsF16",
            "namespace": "item",
            "internalName": "CardsF16",
            "displayName": "Starfire Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F29", <DisplayNameModel>{
            "key": "card:F29",
            "namespace": "card",
            "internalName": "F29",
            "displayName": "Dreadlo Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF29", <DisplayNameModel>{
            "key": "item:CardsF29",
            "namespace": "item",
            "internalName": "CardsF29",
            "displayName": "Dreadlo Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F39", <DisplayNameModel>{
            "key": "card:F39",
            "namespace": "card",
            "internalName": "F39",
            "displayName": "Godshard Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF39", <DisplayNameModel>{
            "key": "item:CardsF39",
            "namespace": "item",
            "internalName": "CardsF39",
            "displayName": "Godshard Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F44", <DisplayNameModel>{
            "key": "card:F44",
            "namespace": "card",
            "internalName": "F44",
            "displayName": "Prehistrium Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF44", <DisplayNameModel>{
            "key": "item:CardsF44",
            "namespace": "item",
            "internalName": "CardsF44",
            "displayName": "Prehistrium Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F24", <DisplayNameModel>{
            "key": "card:F24",
            "namespace": "card",
            "internalName": "F24",
            "displayName": "Maple Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF24", <DisplayNameModel>{
            "key": "item:CardsF24",
            "namespace": "item",
            "internalName": "CardsF24",
            "displayName": "Maple Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F25", <DisplayNameModel>{
            "key": "card:F25",
            "namespace": "card",
            "internalName": "F25",
            "displayName": "Dandielogs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF25", <DisplayNameModel>{
            "key": "item:CardsF25",
            "namespace": "item",
            "internalName": "CardsF25",
            "displayName": "Dandielogs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F34", <DisplayNameModel>{
            "key": "card:F34",
            "namespace": "card",
            "internalName": "F34",
            "displayName": "Bamboo Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF34", <DisplayNameModel>{
            "key": "item:CardsF34",
            "namespace": "item",
            "internalName": "CardsF34",
            "displayName": "Bamboo Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F35", <DisplayNameModel>{
            "key": "card:F35",
            "namespace": "card",
            "internalName": "F35",
            "displayName": "Effervescent Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF35", <DisplayNameModel>{
            "key": "item:CardsF35",
            "namespace": "item",
            "internalName": "CardsF35",
            "displayName": "Effervescent Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F40", <DisplayNameModel>{
            "key": "card:F40",
            "namespace": "card",
            "internalName": "F40",
            "displayName": "Seaweed Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF40", <DisplayNameModel>{
            "key": "item:CardsF40",
            "namespace": "item",
            "internalName": "CardsF40",
            "displayName": "Seaweed Logs Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F30", <DisplayNameModel>{
            "key": "card:F30",
            "namespace": "card",
            "internalName": "F30",
            "displayName": "Icefish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF30", <DisplayNameModel>{
            "key": "item:CardsF30",
            "namespace": "item",
            "internalName": "CardsF30",
            "displayName": "Icefish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F31", <DisplayNameModel>{
            "key": "card:F31",
            "namespace": "card",
            "internalName": "F31",
            "displayName": "Shellfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF31", <DisplayNameModel>{
            "key": "item:CardsF31",
            "namespace": "item",
            "internalName": "CardsF31",
            "displayName": "Shellfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F32", <DisplayNameModel>{
            "key": "card:F32",
            "namespace": "card",
            "internalName": "F32",
            "displayName": "Jumbo Shrimp Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF32", <DisplayNameModel>{
            "key": "item:CardsF32",
            "namespace": "item",
            "internalName": "CardsF32",
            "displayName": "Jumbo Shrimp Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F33", <DisplayNameModel>{
            "key": "card:F33",
            "namespace": "card",
            "internalName": "F33",
            "displayName": "Caulifish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF33", <DisplayNameModel>{
            "key": "item:CardsF33",
            "namespace": "item",
            "internalName": "CardsF33",
            "displayName": "Caulifish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F15", <DisplayNameModel>{
            "key": "card:F15",
            "namespace": "card",
            "internalName": "F15",
            "displayName": "Fairy Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF15", <DisplayNameModel>{
            "key": "item:CardsF15",
            "namespace": "item",
            "internalName": "CardsF15",
            "displayName": "Fairy Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F26", <DisplayNameModel>{
            "key": "card:F26",
            "namespace": "card",
            "internalName": "F26",
            "displayName": "Scarab Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF26", <DisplayNameModel>{
            "key": "item:CardsF26",
            "namespace": "item",
            "internalName": "CardsF26",
            "displayName": "Scarab Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F27", <DisplayNameModel>{
            "key": "card:F27",
            "namespace": "card",
            "internalName": "F27",
            "displayName": "Dust Mote Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF27", <DisplayNameModel>{
            "key": "item:CardsF27",
            "namespace": "item",
            "internalName": "CardsF27",
            "displayName": "Dust Mote Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F37", <DisplayNameModel>{
            "key": "card:F37",
            "namespace": "card",
            "internalName": "F37",
            "displayName": "Ladybug Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF37", <DisplayNameModel>{
            "key": "item:CardsF37",
            "namespace": "item",
            "internalName": "CardsF37",
            "displayName": "Ladybug Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F38", <DisplayNameModel>{
            "key": "card:F38",
            "namespace": "card",
            "internalName": "F38",
            "displayName": "Firefly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF38", <DisplayNameModel>{
            "key": "item:CardsF38",
            "namespace": "item",
            "internalName": "CardsF38",
            "displayName": "Firefly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F46", <DisplayNameModel>{
            "key": "card:F46",
            "namespace": "card",
            "internalName": "F46",
            "displayName": "Fractal Fly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF46", <DisplayNameModel>{
            "key": "item:CardsF46",
            "namespace": "item",
            "internalName": "CardsF46",
            "displayName": "Fractal Fly Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F6", <DisplayNameModel>{
            "key": "card:F6",
            "namespace": "card",
            "internalName": "F6",
            "displayName": "Pingy Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF6", <DisplayNameModel>{
            "key": "item:CardsF6",
            "namespace": "item",
            "internalName": "CardsF6",
            "displayName": "Pingy Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F7", <DisplayNameModel>{
            "key": "card:F7",
            "namespace": "card",
            "internalName": "F7",
            "displayName": "Bunny Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF7", <DisplayNameModel>{
            "key": "item:CardsF7",
            "namespace": "item",
            "internalName": "CardsF7",
            "displayName": "Bunny Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F17", <DisplayNameModel>{
            "key": "card:F17",
            "namespace": "card",
            "internalName": "F17",
            "displayName": "Dung Beat Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF17", <DisplayNameModel>{
            "key": "item:CardsF17",
            "namespace": "item",
            "internalName": "CardsF17",
            "displayName": "Dung Beat Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F18", <DisplayNameModel>{
            "key": "card:F18",
            "namespace": "card",
            "internalName": "F18",
            "displayName": "Honker Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF18", <DisplayNameModel>{
            "key": "item:CardsF18",
            "namespace": "item",
            "internalName": "CardsF18",
            "displayName": "Honker Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F19", <DisplayNameModel>{
            "key": "card:F19",
            "namespace": "card",
            "internalName": "F19",
            "displayName": "Blobfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF19", <DisplayNameModel>{
            "key": "item:CardsF19",
            "namespace": "item",
            "internalName": "CardsF19",
            "displayName": "Blobfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F47", <DisplayNameModel>{
            "key": "card:F47",
            "namespace": "card",
            "internalName": "F47",
            "displayName": "Tuttle Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF47", <DisplayNameModel>{
            "key": "item:CardsF47",
            "namespace": "item",
            "internalName": "CardsF47",
            "displayName": "Tuttle Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F11", <DisplayNameModel>{
            "key": "card:F11",
            "namespace": "card",
            "internalName": "F11",
            "displayName": "Squishy Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF11", <DisplayNameModel>{
            "key": "item:CardsF11",
            "namespace": "item",
            "internalName": "CardsF11",
            "displayName": "Squishy Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F28", <DisplayNameModel>{
            "key": "card:F28",
            "namespace": "card",
            "internalName": "F28",
            "displayName": "Oozie Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF28", <DisplayNameModel>{
            "key": "item:CardsF28",
            "namespace": "item",
            "internalName": "CardsF28",
            "displayName": "Oozie Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F36", <DisplayNameModel>{
            "key": "card:F36",
            "namespace": "card",
            "internalName": "F36",
            "displayName": "Breezy Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF36", <DisplayNameModel>{
            "key": "item:CardsF36",
            "namespace": "item",
            "internalName": "CardsF36",
            "displayName": "Breezy Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F45", <DisplayNameModel>{
            "key": "card:F45",
            "namespace": "card",
            "internalName": "F45",
            "displayName": "Deepsea Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF45", <DisplayNameModel>{
            "key": "item:CardsF45",
            "namespace": "item",
            "internalName": "CardsF45",
            "displayName": "Deepsea Soul Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F41", <DisplayNameModel>{
            "key": "card:F41",
            "namespace": "card",
            "internalName": "F41",
            "displayName": "Fearful Tunnel Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF41", <DisplayNameModel>{
            "key": "item:CardsF41",
            "namespace": "item",
            "internalName": "CardsF41",
            "displayName": "Fearful Tunnel Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F42", <DisplayNameModel>{
            "key": "card:F42",
            "namespace": "card",
            "internalName": "F42",
            "displayName": "Decaying Crevasse Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF42", <DisplayNameModel>{
            "key": "item:CardsF42",
            "namespace": "item",
            "internalName": "CardsF42",
            "displayName": "Decaying Crevasse Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F43", <DisplayNameModel>{
            "key": "card:F43",
            "namespace": "card",
            "internalName": "F43",
            "displayName": "Buried Church Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF43", <DisplayNameModel>{
            "key": "item:CardsF43",
            "namespace": "item",
            "internalName": "CardsF43",
            "displayName": "Buried Church Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F48", <DisplayNameModel>{
            "key": "card:F48",
            "namespace": "card",
            "internalName": "F48",
            "displayName": "One Way Opening Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF48", <DisplayNameModel>{
            "key": "item:CardsF48",
            "namespace": "item",
            "internalName": "CardsF48",
            "displayName": "One Way Opening Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F49", <DisplayNameModel>{
            "key": "card:F49",
            "namespace": "card",
            "internalName": "F49",
            "displayName": "Plunder Cranny Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF49", <DisplayNameModel>{
            "key": "item:CardsF49",
            "namespace": "item",
            "internalName": "CardsF49",
            "displayName": "Plunder Cranny Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F50", <DisplayNameModel>{
            "key": "card:F50",
            "namespace": "card",
            "internalName": "F50",
            "displayName": "Kelp Forest Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF50", <DisplayNameModel>{
            "key": "item:CardsF50",
            "namespace": "item",
            "internalName": "CardsF50",
            "displayName": "Kelp Forest Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:F51", <DisplayNameModel>{
            "key": "card:F51",
            "namespace": "card",
            "internalName": "F51",
            "displayName": "Burned Tunnel Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsF51", <DisplayNameModel>{
            "key": "item:CardsF51",
            "namespace": "item",
            "internalName": "CardsF51",
            "displayName": "Burned Tunnel Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G1", <DisplayNameModel>{
            "key": "card:G1",
            "namespace": "card",
            "internalName": "G1",
            "displayName": "Purp Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG1", <DisplayNameModel>{
            "key": "item:CardsG1",
            "namespace": "item",
            "internalName": "CardsG1",
            "displayName": "Purp Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G2", <DisplayNameModel>{
            "key": "card:G2",
            "namespace": "card",
            "internalName": "G2",
            "displayName": "TV Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG2", <DisplayNameModel>{
            "key": "item:CardsG2",
            "namespace": "item",
            "internalName": "CardsG2",
            "displayName": "TV Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G3", <DisplayNameModel>{
            "key": "card:G3",
            "namespace": "card",
            "internalName": "G3",
            "displayName": "Donut Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG3", <DisplayNameModel>{
            "key": "item:CardsG3",
            "namespace": "item",
            "internalName": "CardsG3",
            "displayName": "Donut Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G4", <DisplayNameModel>{
            "key": "card:G4",
            "namespace": "card",
            "internalName": "G4",
            "displayName": "Demon Genie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG4", <DisplayNameModel>{
            "key": "item:CardsG4",
            "namespace": "item",
            "internalName": "CardsG4",
            "displayName": "Demon Genie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G6", <DisplayNameModel>{
            "key": "card:G6",
            "namespace": "card",
            "internalName": "G6",
            "displayName": "Soda Can Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG6", <DisplayNameModel>{
            "key": "item:CardsG6",
            "namespace": "item",
            "internalName": "CardsG6",
            "displayName": "Soda Can Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G5", <DisplayNameModel>{
            "key": "card:G5",
            "namespace": "card",
            "internalName": "G5",
            "displayName": "Flying Worm Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG5", <DisplayNameModel>{
            "key": "item:CardsG5",
            "namespace": "item",
            "internalName": "CardsG5",
            "displayName": "Flying Worm Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G7", <DisplayNameModel>{
            "key": "card:G7",
            "namespace": "card",
            "internalName": "G7",
            "displayName": "Gelatinous Cuboid Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG7", <DisplayNameModel>{
            "key": "item:CardsG7",
            "namespace": "item",
            "internalName": "CardsG7",
            "displayName": "Gelatinous Cuboid Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G8", <DisplayNameModel>{
            "key": "card:G8",
            "namespace": "card",
            "internalName": "G8",
            "displayName": "Choccie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG8", <DisplayNameModel>{
            "key": "item:CardsG8",
            "namespace": "item",
            "internalName": "CardsG8",
            "displayName": "Choccie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G9", <DisplayNameModel>{
            "key": "card:G9",
            "namespace": "card",
            "internalName": "G9",
            "displayName": "Biggole Wurm Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG9", <DisplayNameModel>{
            "key": "item:CardsG9",
            "namespace": "item",
            "internalName": "CardsG9",
            "displayName": "Biggole Wurm Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G10", <DisplayNameModel>{
            "key": "card:G10",
            "namespace": "card",
            "internalName": "G10",
            "displayName": "Clammie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG10", <DisplayNameModel>{
            "key": "item:CardsG10",
            "namespace": "item",
            "internalName": "CardsG10",
            "displayName": "Clammie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G11", <DisplayNameModel>{
            "key": "card:G11",
            "namespace": "card",
            "internalName": "G11",
            "displayName": "Octodar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG11", <DisplayNameModel>{
            "key": "item:CardsG11",
            "namespace": "item",
            "internalName": "CardsG11",
            "displayName": "Octodar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G12", <DisplayNameModel>{
            "key": "card:G12",
            "namespace": "card",
            "internalName": "G12",
            "displayName": "Flombeige Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG12", <DisplayNameModel>{
            "key": "item:CardsG12",
            "namespace": "item",
            "internalName": "CardsG12",
            "displayName": "Flombeige Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G13", <DisplayNameModel>{
            "key": "card:G13",
            "namespace": "card",
            "internalName": "G13",
            "displayName": "Stilted Seeker Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG13", <DisplayNameModel>{
            "key": "item:CardsG13",
            "namespace": "item",
            "internalName": "CardsG13",
            "displayName": "Stilted Seeker Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:G14", <DisplayNameModel>{
            "key": "card:G14",
            "namespace": "card",
            "internalName": "G14",
            "displayName": "Crystal Custard Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsG14", <DisplayNameModel>{
            "key": "item:CardsG14",
            "namespace": "item",
            "internalName": "CardsG14",
            "displayName": "Crystal Custard Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H1", <DisplayNameModel>{
            "key": "card:H1",
            "namespace": "card",
            "internalName": "H1",
            "displayName": "Suggma Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH1", <DisplayNameModel>{
            "key": "item:CardsH1",
            "namespace": "item",
            "internalName": "CardsH1",
            "displayName": "Suggma Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H2", <DisplayNameModel>{
            "key": "card:H2",
            "namespace": "card",
            "internalName": "H2",
            "displayName": "Maccie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH2", <DisplayNameModel>{
            "key": "item:CardsH2",
            "namespace": "item",
            "internalName": "CardsH2",
            "displayName": "Maccie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H3", <DisplayNameModel>{
            "key": "card:H3",
            "namespace": "card",
            "internalName": "H3",
            "displayName": "Mister Brightside Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH3", <DisplayNameModel>{
            "key": "item:CardsH3",
            "namespace": "item",
            "internalName": "CardsH3",
            "displayName": "Mister Brightside Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H4", <DisplayNameModel>{
            "key": "card:H4",
            "namespace": "card",
            "internalName": "H4",
            "displayName": "Cheese Nub Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH4", <DisplayNameModel>{
            "key": "item:CardsH4",
            "namespace": "item",
            "internalName": "CardsH4",
            "displayName": "Cheese Nub Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H5", <DisplayNameModel>{
            "key": "card:H5",
            "namespace": "card",
            "internalName": "H5",
            "displayName": "Stiltmole Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH5", <DisplayNameModel>{
            "key": "item:CardsH5",
            "namespace": "item",
            "internalName": "CardsH5",
            "displayName": "Stiltmole Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H6", <DisplayNameModel>{
            "key": "card:H6",
            "namespace": "card",
            "internalName": "H6",
            "displayName": "Molti Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH6", <DisplayNameModel>{
            "key": "item:CardsH6",
            "namespace": "item",
            "internalName": "CardsH6",
            "displayName": "Molti Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H7", <DisplayNameModel>{
            "key": "card:H7",
            "namespace": "card",
            "internalName": "H7",
            "displayName": "Purgatory Stalker Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH7", <DisplayNameModel>{
            "key": "item:CardsH7",
            "namespace": "item",
            "internalName": "CardsH7",
            "displayName": "Purgatory Stalker Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H8", <DisplayNameModel>{
            "key": "card:H8",
            "namespace": "card",
            "internalName": "H8",
            "displayName": "Citringe Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH8", <DisplayNameModel>{
            "key": "item:CardsH8",
            "namespace": "item",
            "internalName": "CardsH8",
            "displayName": "Citringe Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H9", <DisplayNameModel>{
            "key": "card:H9",
            "namespace": "card",
            "internalName": "H9",
            "displayName": "Lampar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH9", <DisplayNameModel>{
            "key": "item:CardsH9",
            "namespace": "item",
            "internalName": "CardsH9",
            "displayName": "Lampar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H10", <DisplayNameModel>{
            "key": "card:H10",
            "namespace": "card",
            "internalName": "H10",
            "displayName": "Fire Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH10", <DisplayNameModel>{
            "key": "item:CardsH10",
            "namespace": "item",
            "internalName": "CardsH10",
            "displayName": "Fire Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H11", <DisplayNameModel>{
            "key": "card:H11",
            "namespace": "card",
            "internalName": "H11",
            "displayName": "Biggole Mole Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH11", <DisplayNameModel>{
            "key": "item:CardsH11",
            "namespace": "item",
            "internalName": "CardsH11",
            "displayName": "Biggole Mole Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H12", <DisplayNameModel>{
            "key": "card:H12",
            "namespace": "card",
            "internalName": "H12",
            "displayName": "Crawler Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH12", <DisplayNameModel>{
            "key": "item:CardsH12",
            "namespace": "item",
            "internalName": "CardsH12",
            "displayName": "Crawler Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H13", <DisplayNameModel>{
            "key": "card:H13",
            "namespace": "card",
            "internalName": "H13",
            "displayName": "Tremor Wurm Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH13", <DisplayNameModel>{
            "key": "item:CardsH13",
            "namespace": "item",
            "internalName": "CardsH13",
            "displayName": "Tremor Wurm Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H15", <DisplayNameModel>{
            "key": "card:H15",
            "namespace": "card",
            "internalName": "H15",
            "displayName": "Gloomie Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH15", <DisplayNameModel>{
            "key": "item:CardsH15",
            "namespace": "item",
            "internalName": "CardsH15",
            "displayName": "Gloomie Mushroom Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H16", <DisplayNameModel>{
            "key": "card:H16",
            "namespace": "card",
            "internalName": "H16",
            "displayName": "Ancient Golem Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH16", <DisplayNameModel>{
            "key": "item:CardsH16",
            "namespace": "item",
            "internalName": "CardsH16",
            "displayName": "Ancient Golem Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H17", <DisplayNameModel>{
            "key": "card:H17",
            "namespace": "card",
            "internalName": "H17",
            "displayName": "Crystal Glunko Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH17", <DisplayNameModel>{
            "key": "item:CardsH17",
            "namespace": "item",
            "internalName": "CardsH17",
            "displayName": "Crystal Glunko Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:H14", <DisplayNameModel>{
            "key": "card:H14",
            "namespace": "card",
            "internalName": "H14",
            "displayName": "Crystal Capybara Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsH14", <DisplayNameModel>{
            "key": "item:CardsH14",
            "namespace": "item",
            "internalName": "CardsH14",
            "displayName": "Crystal Capybara Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I1", <DisplayNameModel>{
            "key": "card:I1",
            "namespace": "card",
            "internalName": "I1",
            "displayName": "Sprout Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI1", <DisplayNameModel>{
            "key": "item:CardsI1",
            "namespace": "item",
            "internalName": "CardsI1",
            "displayName": "Sprout Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I2", <DisplayNameModel>{
            "key": "card:I2",
            "namespace": "card",
            "internalName": "I2",
            "displayName": "Ricecake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI2", <DisplayNameModel>{
            "key": "item:CardsI2",
            "namespace": "item",
            "internalName": "CardsI2",
            "displayName": "Ricecake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I3", <DisplayNameModel>{
            "key": "card:I3",
            "namespace": "card",
            "internalName": "I3",
            "displayName": "River Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI3", <DisplayNameModel>{
            "key": "item:CardsI3",
            "namespace": "item",
            "internalName": "CardsI3",
            "displayName": "River Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I4", <DisplayNameModel>{
            "key": "card:I4",
            "namespace": "card",
            "internalName": "I4",
            "displayName": "Baby Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI4", <DisplayNameModel>{
            "key": "item:CardsI4",
            "namespace": "item",
            "internalName": "CardsI4",
            "displayName": "Baby Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I5", <DisplayNameModel>{
            "key": "card:I5",
            "namespace": "card",
            "internalName": "I5",
            "displayName": "Woodlin Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI5", <DisplayNameModel>{
            "key": "item:CardsI5",
            "namespace": "item",
            "internalName": "CardsI5",
            "displayName": "Woodlin Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I6", <DisplayNameModel>{
            "key": "card:I6",
            "namespace": "card",
            "internalName": "I6",
            "displayName": "Bamboo Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI6", <DisplayNameModel>{
            "key": "item:CardsI6",
            "namespace": "item",
            "internalName": "CardsI6",
            "displayName": "Bamboo Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I7", <DisplayNameModel>{
            "key": "card:I7",
            "namespace": "card",
            "internalName": "I7",
            "displayName": "Lantern Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI7", <DisplayNameModel>{
            "key": "item:CardsI7",
            "namespace": "item",
            "internalName": "CardsI7",
            "displayName": "Lantern Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I8", <DisplayNameModel>{
            "key": "card:I8",
            "namespace": "card",
            "internalName": "I8",
            "displayName": "Mama Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI8", <DisplayNameModel>{
            "key": "item:CardsI8",
            "namespace": "item",
            "internalName": "CardsI8",
            "displayName": "Mama Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I9", <DisplayNameModel>{
            "key": "card:I9",
            "namespace": "card",
            "internalName": "I9",
            "displayName": "Leek Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI9", <DisplayNameModel>{
            "key": "item:CardsI9",
            "namespace": "item",
            "internalName": "CardsI9",
            "displayName": "Leek Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I10", <DisplayNameModel>{
            "key": "card:I10",
            "namespace": "card",
            "internalName": "I10",
            "displayName": "Ceramic Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI10", <DisplayNameModel>{
            "key": "item:CardsI10",
            "namespace": "item",
            "internalName": "CardsI10",
            "displayName": "Ceramic Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I11", <DisplayNameModel>{
            "key": "card:I11",
            "namespace": "card",
            "internalName": "I11",
            "displayName": "Skydoggie Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI11", <DisplayNameModel>{
            "key": "item:CardsI11",
            "namespace": "item",
            "internalName": "CardsI11",
            "displayName": "Skydoggie Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I12", <DisplayNameModel>{
            "key": "card:I12",
            "namespace": "card",
            "internalName": "I12",
            "displayName": "Royal Egg Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI12", <DisplayNameModel>{
            "key": "item:CardsI12",
            "namespace": "item",
            "internalName": "CardsI12",
            "displayName": "Royal Egg Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I13", <DisplayNameModel>{
            "key": "card:I13",
            "namespace": "card",
            "internalName": "I13",
            "displayName": "Minichief Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI13", <DisplayNameModel>{
            "key": "item:CardsI13",
            "namespace": "item",
            "internalName": "CardsI13",
            "displayName": "Minichief Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I14", <DisplayNameModel>{
            "key": "card:I14",
            "namespace": "card",
            "internalName": "I14",
            "displayName": "Samurai Guardian Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI14", <DisplayNameModel>{
            "key": "item:CardsI14",
            "namespace": "item",
            "internalName": "CardsI14",
            "displayName": "Samurai Guardian Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:I15", <DisplayNameModel>{
            "key": "card:I15",
            "namespace": "card",
            "internalName": "I15",
            "displayName": "Crystal Candalight Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsI15", <DisplayNameModel>{
            "key": "item:CardsI15",
            "namespace": "item",
            "internalName": "CardsI15",
            "displayName": "Crystal Candalight Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J1", <DisplayNameModel>{
            "key": "card:J1",
            "namespace": "card",
            "internalName": "J1",
            "displayName": "Equinox Broadbass Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ1", <DisplayNameModel>{
            "key": "item:CardsJ1",
            "namespace": "item",
            "internalName": "CardsJ1",
            "displayName": "Equinox Broadbass Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J2", <DisplayNameModel>{
            "key": "card:J2",
            "namespace": "card",
            "internalName": "J2",
            "displayName": "Doodlefish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ2", <DisplayNameModel>{
            "key": "item:CardsJ2",
            "namespace": "item",
            "internalName": "CardsJ2",
            "displayName": "Doodlefish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J3", <DisplayNameModel>{
            "key": "card:J3",
            "namespace": "card",
            "internalName": "J3",
            "displayName": "Eamsy Earl Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ3", <DisplayNameModel>{
            "key": "item:CardsJ3",
            "namespace": "item",
            "internalName": "CardsJ3",
            "displayName": "Eamsy Earl Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J4", <DisplayNameModel>{
            "key": "card:J4",
            "namespace": "card",
            "internalName": "J4",
            "displayName": "Shellslug Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ4", <DisplayNameModel>{
            "key": "item:CardsJ4",
            "namespace": "item",
            "internalName": "CardsJ4",
            "displayName": "Shellslug Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J5", <DisplayNameModel>{
            "key": "card:J5",
            "namespace": "card",
            "internalName": "J5",
            "displayName": "Balloonfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ5", <DisplayNameModel>{
            "key": "item:CardsJ5",
            "namespace": "item",
            "internalName": "CardsJ5",
            "displayName": "Balloonfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J6", <DisplayNameModel>{
            "key": "card:J6",
            "namespace": "card",
            "internalName": "J6",
            "displayName": "Noble Clam Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ6", <DisplayNameModel>{
            "key": "item:CardsJ6",
            "namespace": "item",
            "internalName": "CardsJ6",
            "displayName": "Noble Clam Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J7", <DisplayNameModel>{
            "key": "card:J7",
            "namespace": "card",
            "internalName": "J7",
            "displayName": "Litterfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ7", <DisplayNameModel>{
            "key": "item:CardsJ7",
            "namespace": "item",
            "internalName": "CardsJ7",
            "displayName": "Litterfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J8", <DisplayNameModel>{
            "key": "card:J8",
            "namespace": "card",
            "internalName": "J8",
            "displayName": "Pufferblob Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ8", <DisplayNameModel>{
            "key": "item:CardsJ8",
            "namespace": "item",
            "internalName": "CardsJ8",
            "displayName": "Pufferblob Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J9", <DisplayNameModel>{
            "key": "card:J9",
            "namespace": "card",
            "internalName": "J9",
            "displayName": "Demonblub Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ9", <DisplayNameModel>{
            "key": "item:CardsJ9",
            "namespace": "item",
            "internalName": "CardsJ9",
            "displayName": "Demonblub Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J10", <DisplayNameModel>{
            "key": "card:J10",
            "namespace": "card",
            "internalName": "J10",
            "displayName": "Spearfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ10", <DisplayNameModel>{
            "key": "item:CardsJ10",
            "namespace": "item",
            "internalName": "CardsJ10",
            "displayName": "Spearfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J11", <DisplayNameModel>{
            "key": "card:J11",
            "namespace": "card",
            "internalName": "J11",
            "displayName": "Coralcave Crab Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ11", <DisplayNameModel>{
            "key": "item:CardsJ11",
            "namespace": "item",
            "internalName": "CardsJ11",
            "displayName": "Coralcave Crab Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J12", <DisplayNameModel>{
            "key": "card:J12",
            "namespace": "card",
            "internalName": "J12",
            "displayName": "Coralcave Guardian Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ12", <DisplayNameModel>{
            "key": "item:CardsJ12",
            "namespace": "item",
            "internalName": "CardsJ12",
            "displayName": "Coralcave Guardian Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J13", <DisplayNameModel>{
            "key": "card:J13",
            "namespace": "card",
            "internalName": "J13",
            "displayName": "Trench Fish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ13", <DisplayNameModel>{
            "key": "item:CardsJ13",
            "namespace": "item",
            "internalName": "CardsJ13",
            "displayName": "Trench Fish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J14", <DisplayNameModel>{
            "key": "card:J14",
            "namespace": "card",
            "internalName": "J14",
            "displayName": "Boomy Mine Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ14", <DisplayNameModel>{
            "key": "item:CardsJ14",
            "namespace": "item",
            "internalName": "CardsJ14",
            "displayName": "Boomy Mine Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J15", <DisplayNameModel>{
            "key": "card:J15",
            "namespace": "card",
            "internalName": "J15",
            "displayName": "Pirate Underling Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ15", <DisplayNameModel>{
            "key": "item:CardsJ15",
            "namespace": "item",
            "internalName": "CardsJ15",
            "displayName": "Pirate Underling Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J16", <DisplayNameModel>{
            "key": "card:J16",
            "namespace": "card",
            "internalName": "J16",
            "displayName": "Eggroll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ16", <DisplayNameModel>{
            "key": "item:CardsJ16",
            "namespace": "item",
            "internalName": "CardsJ16",
            "displayName": "Eggroll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J17", <DisplayNameModel>{
            "key": "card:J17",
            "namespace": "card",
            "internalName": "J17",
            "displayName": "Jellofish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ17", <DisplayNameModel>{
            "key": "item:CardsJ17",
            "namespace": "item",
            "internalName": "CardsJ17",
            "displayName": "Jellofish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J18", <DisplayNameModel>{
            "key": "card:J18",
            "namespace": "card",
            "internalName": "J18",
            "displayName": "Kelpfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ18", <DisplayNameModel>{
            "key": "item:CardsJ18",
            "namespace": "item",
            "internalName": "CardsJ18",
            "displayName": "Kelpfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J19", <DisplayNameModel>{
            "key": "card:J19",
            "namespace": "card",
            "internalName": "J19",
            "displayName": "Mantaray Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ19", <DisplayNameModel>{
            "key": "item:CardsJ19",
            "namespace": "item",
            "internalName": "CardsJ19",
            "displayName": "Mantaray Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J20", <DisplayNameModel>{
            "key": "card:J20",
            "namespace": "card",
            "internalName": "J20",
            "displayName": "Glowfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ20", <DisplayNameModel>{
            "key": "item:CardsJ20",
            "namespace": "item",
            "internalName": "CardsJ20",
            "displayName": "Glowfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J21", <DisplayNameModel>{
            "key": "card:J21",
            "namespace": "card",
            "internalName": "J21",
            "displayName": "Ancientfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ21", <DisplayNameModel>{
            "key": "item:CardsJ21",
            "namespace": "item",
            "internalName": "CardsJ21",
            "displayName": "Ancientfish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J22", <DisplayNameModel>{
            "key": "card:J22",
            "namespace": "card",
            "internalName": "J22",
            "displayName": "Magni Pufferfin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ22", <DisplayNameModel>{
            "key": "item:CardsJ22",
            "namespace": "item",
            "internalName": "CardsJ22",
            "displayName": "Magni Pufferfin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J23", <DisplayNameModel>{
            "key": "card:J23",
            "namespace": "card",
            "internalName": "J23",
            "displayName": "Pirate Deckhand Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ23", <DisplayNameModel>{
            "key": "item:CardsJ23",
            "namespace": "item",
            "internalName": "CardsJ23",
            "displayName": "Pirate Deckhand Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J24", <DisplayNameModel>{
            "key": "card:J24",
            "namespace": "card",
            "internalName": "J24",
            "displayName": "Dreadnaught Captain Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ24", <DisplayNameModel>{
            "key": "item:CardsJ24",
            "namespace": "item",
            "internalName": "CardsJ24",
            "displayName": "Dreadnaught Captain Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:J99", <DisplayNameModel>{
            "key": "card:J99",
            "namespace": "card",
            "internalName": "J99",
            "displayName": "Crystal Cuttlefish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsJ99", <DisplayNameModel>{
            "key": "item:CardsJ99",
            "namespace": "item",
            "internalName": "CardsJ99",
            "displayName": "Crystal Cuttlefish Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K1", <DisplayNameModel>{
            "key": "card:K1",
            "namespace": "card",
            "internalName": "K1",
            "displayName": "Sparkie Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK1", <DisplayNameModel>{
            "key": "item:CardsK1",
            "namespace": "item",
            "internalName": "CardsK1",
            "displayName": "Sparkie Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K2", <DisplayNameModel>{
            "key": "card:K2",
            "namespace": "card",
            "internalName": "K2",
            "displayName": "Flintil Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK2", <DisplayNameModel>{
            "key": "item:CardsK2",
            "namespace": "item",
            "internalName": "CardsK2",
            "displayName": "Flintil Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K3", <DisplayNameModel>{
            "key": "card:K3",
            "namespace": "card",
            "internalName": "K3",
            "displayName": "Lunarite Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK3", <DisplayNameModel>{
            "key": "item:CardsK3",
            "namespace": "item",
            "internalName": "CardsK3",
            "displayName": "Lunarite Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K4", <DisplayNameModel>{
            "key": "card:K4",
            "namespace": "card",
            "internalName": "K4",
            "displayName": "Celestium Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK4", <DisplayNameModel>{
            "key": "item:CardsK4",
            "namespace": "item",
            "internalName": "CardsK4",
            "displayName": "Celestium Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K5", <DisplayNameModel>{
            "key": "card:K5",
            "namespace": "card",
            "internalName": "K5",
            "displayName": "Faberge Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK5", <DisplayNameModel>{
            "key": "item:CardsK5",
            "namespace": "item",
            "internalName": "CardsK5",
            "displayName": "Faberge Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K6", <DisplayNameModel>{
            "key": "card:K6",
            "namespace": "card",
            "internalName": "K6",
            "displayName": "Vampirium Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK6", <DisplayNameModel>{
            "key": "item:CardsK6",
            "namespace": "item",
            "internalName": "CardsK6",
            "displayName": "Vampirium Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K7", <DisplayNameModel>{
            "key": "card:K7",
            "namespace": "card",
            "internalName": "K7",
            "displayName": "Glausse Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK7", <DisplayNameModel>{
            "key": "item:CardsK7",
            "namespace": "item",
            "internalName": "CardsK7",
            "displayName": "Glausse Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K8", <DisplayNameModel>{
            "key": "card:K8",
            "namespace": "card",
            "internalName": "K8",
            "displayName": "Evermere Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK8", <DisplayNameModel>{
            "key": "item:CardsK8",
            "namespace": "item",
            "internalName": "CardsK8",
            "displayName": "Evermere Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K9", <DisplayNameModel>{
            "key": "card:K9",
            "namespace": "card",
            "internalName": "K9",
            "displayName": "Molt Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK9", <DisplayNameModel>{
            "key": "item:CardsK9",
            "namespace": "item",
            "internalName": "CardsK9",
            "displayName": "Molt Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K10", <DisplayNameModel>{
            "key": "card:K10",
            "namespace": "card",
            "internalName": "K10",
            "displayName": "Bauble Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK10", <DisplayNameModel>{
            "key": "item:CardsK10",
            "namespace": "item",
            "internalName": "CardsK10",
            "displayName": "Bauble Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K11", <DisplayNameModel>{
            "key": "card:K11",
            "namespace": "card",
            "internalName": "K11",
            "displayName": "Gemerald Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK11", <DisplayNameModel>{
            "key": "item:CardsK11",
            "namespace": "item",
            "internalName": "CardsK11",
            "displayName": "Gemerald Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K12", <DisplayNameModel>{
            "key": "card:K12",
            "namespace": "card",
            "internalName": "K12",
            "displayName": "Topazium Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK12", <DisplayNameModel>{
            "key": "item:CardsK12",
            "namespace": "item",
            "internalName": "CardsK12",
            "displayName": "Topazium Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K13", <DisplayNameModel>{
            "key": "card:K13",
            "namespace": "card",
            "internalName": "K13",
            "displayName": "Quartz Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK13", <DisplayNameModel>{
            "key": "item:CardsK13",
            "namespace": "item",
            "internalName": "CardsK13",
            "displayName": "Quartz Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:K14", <DisplayNameModel>{
            "key": "card:K14",
            "namespace": "card",
            "internalName": "K14",
            "displayName": "Behemoure Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsK14", <DisplayNameModel>{
            "key": "item:CardsK14",
            "namespace": "item",
            "internalName": "CardsK14",
            "displayName": "Behemoure Ore Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X0", <DisplayNameModel>{
            "key": "card:X0",
            "namespace": "card",
            "internalName": "X0",
            "displayName": "Poisonic Frog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX0", <DisplayNameModel>{
            "key": "item:CardsX0",
            "namespace": "item",
            "internalName": "CardsX0",
            "displayName": "Poisonic Frog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X1", <DisplayNameModel>{
            "key": "card:X1",
            "namespace": "card",
            "internalName": "X1",
            "displayName": "Globohopper Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX1", <DisplayNameModel>{
            "key": "item:CardsX1",
            "namespace": "item",
            "internalName": "CardsX1",
            "displayName": "Globohopper Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X2", <DisplayNameModel>{
            "key": "card:X2",
            "namespace": "card",
            "internalName": "X2",
            "displayName": "King Frog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX2", <DisplayNameModel>{
            "key": "item:CardsX2",
            "namespace": "item",
            "internalName": "CardsX2",
            "displayName": "King Frog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X14", <DisplayNameModel>{
            "key": "card:X14",
            "namespace": "card",
            "internalName": "X14",
            "displayName": "Lava Slimer Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX14", <DisplayNameModel>{
            "key": "item:CardsX14",
            "namespace": "item",
            "internalName": "CardsX14",
            "displayName": "Lava Slimer Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X15", <DisplayNameModel>{
            "key": "card:X15",
            "namespace": "card",
            "internalName": "X15",
            "displayName": "Chromatium Frog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX15", <DisplayNameModel>{
            "key": "item:CardsX15",
            "namespace": "item",
            "internalName": "CardsX15",
            "displayName": "Chromatium Frog Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X22", <DisplayNameModel>{
            "key": "card:X22",
            "namespace": "card",
            "internalName": "X22",
            "displayName": "Eldritch Croaker Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX22", <DisplayNameModel>{
            "key": "item:CardsX22",
            "namespace": "item",
            "internalName": "CardsX22",
            "displayName": "Eldritch Croaker Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X3", <DisplayNameModel>{
            "key": "card:X3",
            "namespace": "card",
            "internalName": "X3",
            "displayName": "Grandfrogger Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX3", <DisplayNameModel>{
            "key": "item:CardsX3",
            "namespace": "item",
            "internalName": "CardsX3",
            "displayName": "Grandfrogger Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X4", <DisplayNameModel>{
            "key": "card:X4",
            "namespace": "card",
            "internalName": "X4",
            "displayName": "Rotting Grandfrogger Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX4", <DisplayNameModel>{
            "key": "item:CardsX4",
            "namespace": "item",
            "internalName": "CardsX4",
            "displayName": "Rotting Grandfrogger Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X5", <DisplayNameModel>{
            "key": "card:X5",
            "namespace": "card",
            "internalName": "X5",
            "displayName": "Forlorn Grandfrogger Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX5", <DisplayNameModel>{
            "key": "item:CardsX5",
            "namespace": "item",
            "internalName": "CardsX5",
            "displayName": "Forlorn Grandfrogger Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X21", <DisplayNameModel>{
            "key": "card:X21",
            "namespace": "card",
            "internalName": "X21",
            "displayName": "Vengeful Grandfrogger Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX21", <DisplayNameModel>{
            "key": "item:CardsX21",
            "namespace": "item",
            "internalName": "CardsX21",
            "displayName": "Vengeful Grandfrogger Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X6", <DisplayNameModel>{
            "key": "card:X6",
            "namespace": "card",
            "internalName": "X6",
            "displayName": "Target Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX6", <DisplayNameModel>{
            "key": "item:CardsX6",
            "namespace": "item",
            "internalName": "CardsX6",
            "displayName": "Target Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X7", <DisplayNameModel>{
            "key": "card:X7",
            "namespace": "card",
            "internalName": "X7",
            "displayName": "Grumblo Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX7", <DisplayNameModel>{
            "key": "item:CardsX7",
            "namespace": "item",
            "internalName": "CardsX7",
            "displayName": "Grumblo Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X9", <DisplayNameModel>{
            "key": "card:X9",
            "namespace": "card",
            "internalName": "X9",
            "displayName": "Beefie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX9", <DisplayNameModel>{
            "key": "item:CardsX9",
            "namespace": "item",
            "internalName": "CardsX9",
            "displayName": "Beefie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X16", <DisplayNameModel>{
            "key": "card:X16",
            "namespace": "card",
            "internalName": "X16",
            "displayName": "Lazlo Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX16", <DisplayNameModel>{
            "key": "item:CardsX16",
            "namespace": "item",
            "internalName": "CardsX16",
            "displayName": "Lazlo Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X8", <DisplayNameModel>{
            "key": "card:X8",
            "namespace": "card",
            "internalName": "X8",
            "displayName": "Cactopunk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX8", <DisplayNameModel>{
            "key": "item:CardsX8",
            "namespace": "item",
            "internalName": "CardsX8",
            "displayName": "Cactopunk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X10", <DisplayNameModel>{
            "key": "card:X10",
            "namespace": "card",
            "internalName": "X10",
            "displayName": "Crescent Spud Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX10", <DisplayNameModel>{
            "key": "item:CardsX10",
            "namespace": "item",
            "internalName": "CardsX10",
            "displayName": "Crescent Spud Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X11", <DisplayNameModel>{
            "key": "card:X11",
            "namespace": "card",
            "internalName": "X11",
            "displayName": "Snakenhotep Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX11", <DisplayNameModel>{
            "key": "item:CardsX11",
            "namespace": "item",
            "internalName": "CardsX11",
            "displayName": "Snakenhotep Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X12", <DisplayNameModel>{
            "key": "card:X12",
            "namespace": "card",
            "internalName": "X12",
            "displayName": "Enraged Snakenhotep Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX12", <DisplayNameModel>{
            "key": "item:CardsX12",
            "namespace": "item",
            "internalName": "CardsX12",
            "displayName": "Enraged Snakenhotep Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X13", <DisplayNameModel>{
            "key": "card:X13",
            "namespace": "card",
            "internalName": "X13",
            "displayName": "Inevitable Snakenhotep Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX13", <DisplayNameModel>{
            "key": "item:CardsX13",
            "namespace": "item",
            "internalName": "CardsX13",
            "displayName": "Inevitable Snakenhotep Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X17", <DisplayNameModel>{
            "key": "card:X17",
            "namespace": "card",
            "internalName": "X17",
            "displayName": "Ice Guard Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX17", <DisplayNameModel>{
            "key": "item:CardsX17",
            "namespace": "item",
            "internalName": "CardsX17",
            "displayName": "Ice Guard Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X18", <DisplayNameModel>{
            "key": "card:X18",
            "namespace": "card",
            "internalName": "X18",
            "displayName": "Glaciaxus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX18", <DisplayNameModel>{
            "key": "item:CardsX18",
            "namespace": "item",
            "internalName": "CardsX18",
            "displayName": "Glaciaxus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X19", <DisplayNameModel>{
            "key": "card:X19",
            "namespace": "card",
            "internalName": "X19",
            "displayName": "Golden Glaciaxus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX19", <DisplayNameModel>{
            "key": "item:CardsX19",
            "namespace": "item",
            "internalName": "CardsX19",
            "displayName": "Golden Glaciaxus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:X20", <DisplayNameModel>{
            "key": "card:X20",
            "namespace": "card",
            "internalName": "X20",
            "displayName": "Caustic Glaciaxus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsX20", <DisplayNameModel>{
            "key": "item:CardsX20",
            "namespace": "item",
            "internalName": "CardsX20",
            "displayName": "Caustic Glaciaxus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z26", <DisplayNameModel>{
            "key": "card:Z26",
            "namespace": "card",
            "internalName": "Z26",
            "displayName": "Glunko The Massive Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ26", <DisplayNameModel>{
            "key": "item:CardsZ26",
            "namespace": "item",
            "internalName": "CardsZ26",
            "displayName": "Glunko The Massive Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z0", <DisplayNameModel>{
            "key": "card:Z0",
            "namespace": "card",
            "internalName": "Z0",
            "displayName": "Baba Yaga Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ0", <DisplayNameModel>{
            "key": "item:CardsZ0",
            "namespace": "item",
            "internalName": "CardsZ0",
            "displayName": "Baba Yaga Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z1", <DisplayNameModel>{
            "key": "card:Z1",
            "namespace": "card",
            "internalName": "Z1",
            "displayName": "Dr Defecaus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ1", <DisplayNameModel>{
            "key": "item:CardsZ1",
            "namespace": "item",
            "internalName": "CardsZ1",
            "displayName": "Dr Defecaus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:A15", <DisplayNameModel>{
            "key": "card:A15",
            "namespace": "card",
            "internalName": "A15",
            "displayName": "Boop Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsA15", <DisplayNameModel>{
            "key": "item:CardsA15",
            "namespace": "item",
            "internalName": "CardsA15",
            "displayName": "Boop Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z2", <DisplayNameModel>{
            "key": "card:Z2",
            "namespace": "card",
            "internalName": "Z2",
            "displayName": "Amarok Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ2", <DisplayNameModel>{
            "key": "item:CardsZ2",
            "namespace": "item",
            "internalName": "CardsZ2",
            "displayName": "Amarok Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z4", <DisplayNameModel>{
            "key": "card:Z4",
            "namespace": "card",
            "internalName": "Z4",
            "displayName": "Chaotic Amarok Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ4", <DisplayNameModel>{
            "key": "item:CardsZ4",
            "namespace": "item",
            "internalName": "CardsZ4",
            "displayName": "Chaotic Amarok Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z14", <DisplayNameModel>{
            "key": "card:Z14",
            "namespace": "card",
            "internalName": "Z14",
            "displayName": "Radiant Amarok Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ14", <DisplayNameModel>{
            "key": "item:CardsZ14",
            "namespace": "item",
            "internalName": "CardsZ14",
            "displayName": "Radiant Amarok Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z5", <DisplayNameModel>{
            "key": "card:Z5",
            "namespace": "card",
            "internalName": "Z5",
            "displayName": "Biggie Hours Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ5", <DisplayNameModel>{
            "key": "item:CardsZ5",
            "namespace": "item",
            "internalName": "CardsZ5",
            "displayName": "Biggie Hours Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z6", <DisplayNameModel>{
            "key": "card:Z6",
            "namespace": "card",
            "internalName": "Z6",
            "displayName": "King Doot Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ6", <DisplayNameModel>{
            "key": "item:CardsZ6",
            "namespace": "item",
            "internalName": "CardsZ6",
            "displayName": "King Doot Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z3", <DisplayNameModel>{
            "key": "card:Z3",
            "namespace": "card",
            "internalName": "Z3",
            "displayName": "Efaunt Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ3", <DisplayNameModel>{
            "key": "item:CardsZ3",
            "namespace": "item",
            "internalName": "CardsZ3",
            "displayName": "Efaunt Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z7", <DisplayNameModel>{
            "key": "card:Z7",
            "namespace": "card",
            "internalName": "Z7",
            "displayName": "Chaotic Efaunt Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ7", <DisplayNameModel>{
            "key": "item:CardsZ7",
            "namespace": "item",
            "internalName": "CardsZ7",
            "displayName": "Chaotic Efaunt Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z15", <DisplayNameModel>{
            "key": "card:Z15",
            "namespace": "card",
            "internalName": "Z15",
            "displayName": "Gilded Efaunt Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ15", <DisplayNameModel>{
            "key": "item:CardsZ15",
            "namespace": "item",
            "internalName": "CardsZ15",
            "displayName": "Gilded Efaunt Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z12", <DisplayNameModel>{
            "key": "card:Z12",
            "namespace": "card",
            "internalName": "Z12",
            "displayName": "Dilapidated Slush Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ12", <DisplayNameModel>{
            "key": "item:CardsZ12",
            "namespace": "item",
            "internalName": "CardsZ12",
            "displayName": "Dilapidated Slush Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z8", <DisplayNameModel>{
            "key": "card:Z8",
            "namespace": "card",
            "internalName": "Z8",
            "displayName": "Chizoar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ8", <DisplayNameModel>{
            "key": "item:CardsZ8",
            "namespace": "item",
            "internalName": "CardsZ8",
            "displayName": "Chizoar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z9", <DisplayNameModel>{
            "key": "card:Z9",
            "namespace": "card",
            "internalName": "Z9",
            "displayName": "Chaotic Chizoar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ9", <DisplayNameModel>{
            "key": "item:CardsZ9",
            "namespace": "item",
            "internalName": "CardsZ9",
            "displayName": "Chaotic Chizoar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z16", <DisplayNameModel>{
            "key": "card:Z16",
            "namespace": "card",
            "internalName": "Z16",
            "displayName": "Blighted Chizoar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ16", <DisplayNameModel>{
            "key": "item:CardsZ16",
            "namespace": "item",
            "internalName": "CardsZ16",
            "displayName": "Blighted Chizoar Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z13", <DisplayNameModel>{
            "key": "card:Z13",
            "namespace": "card",
            "internalName": "Z13",
            "displayName": "Mutated Mush Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ13", <DisplayNameModel>{
            "key": "item:CardsZ13",
            "namespace": "item",
            "internalName": "CardsZ13",
            "displayName": "Mutated Mush Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z10", <DisplayNameModel>{
            "key": "card:Z10",
            "namespace": "card",
            "internalName": "Z10",
            "displayName": "Massive Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ10", <DisplayNameModel>{
            "key": "item:CardsZ10",
            "namespace": "item",
            "internalName": "CardsZ10",
            "displayName": "Massive Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z11", <DisplayNameModel>{
            "key": "card:Z11",
            "namespace": "card",
            "internalName": "Z11",
            "displayName": "Chaotic Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ11", <DisplayNameModel>{
            "key": "item:CardsZ11",
            "namespace": "item",
            "internalName": "CardsZ11",
            "displayName": "Chaotic Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z17", <DisplayNameModel>{
            "key": "card:Z17",
            "namespace": "card",
            "internalName": "Z17",
            "displayName": "Blitzkrieg Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ17", <DisplayNameModel>{
            "key": "item:CardsZ17",
            "namespace": "item",
            "internalName": "CardsZ17",
            "displayName": "Blitzkrieg Troll Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z24", <DisplayNameModel>{
            "key": "card:Z24",
            "namespace": "card",
            "internalName": "Z24",
            "displayName": "Domeo Magmus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ24", <DisplayNameModel>{
            "key": "item:CardsZ24",
            "namespace": "item",
            "internalName": "CardsZ24",
            "displayName": "Domeo Magmus Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z18", <DisplayNameModel>{
            "key": "card:Z18",
            "namespace": "card",
            "internalName": "Z18",
            "displayName": "Kattlekruk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ18", <DisplayNameModel>{
            "key": "item:CardsZ18",
            "namespace": "item",
            "internalName": "CardsZ18",
            "displayName": "Kattlekruk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z19", <DisplayNameModel>{
            "key": "card:Z19",
            "namespace": "card",
            "internalName": "Z19",
            "displayName": "Chaotic Kattlekruk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ19", <DisplayNameModel>{
            "key": "item:CardsZ19",
            "namespace": "item",
            "internalName": "CardsZ19",
            "displayName": "Chaotic Kattlekruk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z20", <DisplayNameModel>{
            "key": "card:Z20",
            "namespace": "card",
            "internalName": "Z20",
            "displayName": "Sacrilegious Kattlekruk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ20", <DisplayNameModel>{
            "key": "item:CardsZ20",
            "namespace": "item",
            "internalName": "CardsZ20",
            "displayName": "Sacrilegious Kattlekruk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z25", <DisplayNameModel>{
            "key": "card:Z25",
            "namespace": "card",
            "internalName": "Z25",
            "displayName": "Demented Spiritlord Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ25", <DisplayNameModel>{
            "key": "item:CardsZ25",
            "namespace": "item",
            "internalName": "CardsZ25",
            "displayName": "Demented Spiritlord Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z21", <DisplayNameModel>{
            "key": "card:Z21",
            "namespace": "card",
            "internalName": "Z21",
            "displayName": "Emperor Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ21", <DisplayNameModel>{
            "key": "item:CardsZ21",
            "namespace": "item",
            "internalName": "CardsZ21",
            "displayName": "Emperor Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z22", <DisplayNameModel>{
            "key": "card:Z22",
            "namespace": "card",
            "internalName": "Z22",
            "displayName": "Chaotic Emperor Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ22", <DisplayNameModel>{
            "key": "item:CardsZ22",
            "namespace": "item",
            "internalName": "CardsZ22",
            "displayName": "Chaotic Emperor Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z23", <DisplayNameModel>{
            "key": "card:Z23",
            "namespace": "card",
            "internalName": "Z23",
            "displayName": "Sovereign Emperor Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ23", <DisplayNameModel>{
            "key": "item:CardsZ23",
            "namespace": "item",
            "internalName": "CardsZ23",
            "displayName": "Sovereign Emperor Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Z27", <DisplayNameModel>{
            "key": "card:Z27",
            "namespace": "card",
            "internalName": "Z27",
            "displayName": "Verminous Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsZ27", <DisplayNameModel>{
            "key": "item:CardsZ27",
            "namespace": "item",
            "internalName": "CardsZ27",
            "displayName": "Verminous Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y0", <DisplayNameModel>{
            "key": "card:Y0",
            "namespace": "card",
            "internalName": "Y0",
            "displayName": "Ghost Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY0", <DisplayNameModel>{
            "key": "item:CardsY0",
            "namespace": "item",
            "internalName": "CardsY0",
            "displayName": "Ghost Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y1", <DisplayNameModel>{
            "key": "card:Y1",
            "namespace": "card",
            "internalName": "Y1",
            "displayName": "Giftmas Blobulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY1", <DisplayNameModel>{
            "key": "item:CardsY1",
            "namespace": "item",
            "internalName": "CardsY1",
            "displayName": "Giftmas Blobulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y2", <DisplayNameModel>{
            "key": "card:Y2",
            "namespace": "card",
            "internalName": "Y2",
            "displayName": "Meaning of Giftmas Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY2", <DisplayNameModel>{
            "key": "item:CardsY2",
            "namespace": "item",
            "internalName": "CardsY2",
            "displayName": "Meaning of Giftmas Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y3", <DisplayNameModel>{
            "key": "card:Y3",
            "namespace": "card",
            "internalName": "Y3",
            "displayName": "Valenslime Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY3", <DisplayNameModel>{
            "key": "item:CardsY3",
            "namespace": "item",
            "internalName": "CardsY3",
            "displayName": "Valenslime Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y4", <DisplayNameModel>{
            "key": "card:Y4",
            "namespace": "card",
            "internalName": "Y4",
            "displayName": "Loveulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY4", <DisplayNameModel>{
            "key": "item:CardsY4",
            "namespace": "item",
            "internalName": "CardsY4",
            "displayName": "Loveulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y5", <DisplayNameModel>{
            "key": "card:Y5",
            "namespace": "card",
            "internalName": "Y5",
            "displayName": "Chocco Box Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY5", <DisplayNameModel>{
            "key": "item:CardsY5",
            "namespace": "item",
            "internalName": "CardsY5",
            "displayName": "Chocco Box Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y15", <DisplayNameModel>{
            "key": "card:Y15",
            "namespace": "card",
            "internalName": "Y15",
            "displayName": "Giant Rose Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY15", <DisplayNameModel>{
            "key": "item:CardsY15",
            "namespace": "item",
            "internalName": "CardsY15",
            "displayName": "Giant Rose Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y6", <DisplayNameModel>{
            "key": "card:Y6",
            "namespace": "card",
            "internalName": "Y6",
            "displayName": "Floofie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY6", <DisplayNameModel>{
            "key": "item:CardsY6",
            "namespace": "item",
            "internalName": "CardsY6",
            "displayName": "Floofie Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y7", <DisplayNameModel>{
            "key": "card:Y7",
            "namespace": "card",
            "internalName": "Y7",
            "displayName": "Shell Snake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY7", <DisplayNameModel>{
            "key": "item:CardsY7",
            "namespace": "item",
            "internalName": "CardsY7",
            "displayName": "Shell Snake Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y8", <DisplayNameModel>{
            "key": "card:Y8",
            "namespace": "card",
            "internalName": "Y8",
            "displayName": "Egggulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY8", <DisplayNameModel>{
            "key": "item:CardsY8",
            "namespace": "item",
            "internalName": "CardsY8",
            "displayName": "Egggulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y9", <DisplayNameModel>{
            "key": "card:Y9",
            "namespace": "card",
            "internalName": "Y9",
            "displayName": "Egg Capsule Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY9", <DisplayNameModel>{
            "key": "item:CardsY9",
            "namespace": "item",
            "internalName": "CardsY9",
            "displayName": "Egg Capsule Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y13", <DisplayNameModel>{
            "key": "card:Y13",
            "namespace": "card",
            "internalName": "Y13",
            "displayName": "Plasti Doug Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY13", <DisplayNameModel>{
            "key": "item:CardsY13",
            "namespace": "item",
            "internalName": "CardsY13",
            "displayName": "Plasti Doug Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y10", <DisplayNameModel>{
            "key": "card:Y10",
            "namespace": "card",
            "internalName": "Y10",
            "displayName": "Mr Blueberry Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY10", <DisplayNameModel>{
            "key": "item:CardsY10",
            "namespace": "item",
            "internalName": "CardsY10",
            "displayName": "Mr Blueberry Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y11", <DisplayNameModel>{
            "key": "card:Y11",
            "namespace": "card",
            "internalName": "Y11",
            "displayName": "Coastiolyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY11", <DisplayNameModel>{
            "key": "item:CardsY11",
            "namespace": "item",
            "internalName": "CardsY11",
            "displayName": "Coastiolyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y12", <DisplayNameModel>{
            "key": "card:Y12",
            "namespace": "card",
            "internalName": "Y12",
            "displayName": "Summer Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY12", <DisplayNameModel>{
            "key": "item:CardsY12",
            "namespace": "item",
            "internalName": "CardsY12",
            "displayName": "Summer Spirit Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y14", <DisplayNameModel>{
            "key": "card:Y14",
            "namespace": "card",
            "internalName": "Y14",
            "displayName": "Golden Giftmas Box Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY14", <DisplayNameModel>{
            "key": "item:CardsY14",
            "namespace": "item",
            "internalName": "CardsY14",
            "displayName": "Golden Giftmas Box Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y16", <DisplayNameModel>{
            "key": "card:Y16",
            "namespace": "card",
            "internalName": "Y16",
            "displayName": "Bubbulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY16", <DisplayNameModel>{
            "key": "item:CardsY16",
            "namespace": "item",
            "internalName": "CardsY16",
            "displayName": "Bubbulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y17", <DisplayNameModel>{
            "key": "card:Y17",
            "namespace": "card",
            "internalName": "Y17",
            "displayName": "Spring Splendor Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY17", <DisplayNameModel>{
            "key": "item:CardsY17",
            "namespace": "item",
            "internalName": "CardsY17",
            "displayName": "Spring Splendor Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y18", <DisplayNameModel>{
            "key": "card:Y18",
            "namespace": "card",
            "internalName": "Y18",
            "displayName": "Halloween Pumpkin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY18", <DisplayNameModel>{
            "key": "item:CardsY18",
            "namespace": "item",
            "internalName": "CardsY18",
            "displayName": "Halloween Pumpkin Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y19", <DisplayNameModel>{
            "key": "card:Y19",
            "namespace": "card",
            "internalName": "Y19",
            "displayName": "IdleOn 4th Anniversary Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY19", <DisplayNameModel>{
            "key": "item:CardsY19",
            "namespace": "item",
            "internalName": "CardsY19",
            "displayName": "IdleOn 4th Anniversary Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y20", <DisplayNameModel>{
            "key": "card:Y20",
            "namespace": "card",
            "internalName": "Y20",
            "displayName": "Bort The Cornhusk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY20", <DisplayNameModel>{
            "key": "item:CardsY20",
            "namespace": "item",
            "internalName": "CardsY20",
            "displayName": "Bort The Cornhusk Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y21", <DisplayNameModel>{
            "key": "card:Y21",
            "namespace": "card",
            "internalName": "Y21",
            "displayName": "Big Ol Giftmas Box Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY21", <DisplayNameModel>{
            "key": "item:CardsY21",
            "namespace": "item",
            "internalName": "CardsY21",
            "displayName": "Big Ol Giftmas Box Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y22", <DisplayNameModel>{
            "key": "card:Y22",
            "namespace": "card",
            "internalName": "Y22",
            "displayName": "Luckulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY22", <DisplayNameModel>{
            "key": "item:CardsY22",
            "namespace": "item",
            "internalName": "CardsY22",
            "displayName": "Luckulyte Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y23", <DisplayNameModel>{
            "key": "card:Y23",
            "namespace": "card",
            "internalName": "Y23",
            "displayName": "Potluck Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY23", <DisplayNameModel>{
            "key": "item:CardsY23",
            "namespace": "item",
            "internalName": "CardsY23",
            "displayName": "Potluck Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y24", <DisplayNameModel>{
            "key": "card:Y24",
            "namespace": "card",
            "internalName": "Y24",
            "displayName": "IdleOn 5th Anniversary Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY24", <DisplayNameModel>{
            "key": "item:CardsY24",
            "namespace": "item",
            "internalName": "CardsY24",
            "displayName": "IdleOn 5th Anniversary Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y25", <DisplayNameModel>{
            "key": "card:Y25",
            "namespace": "card",
            "internalName": "Y25",
            "displayName": "Halloween Grave Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY25", <DisplayNameModel>{
            "key": "item:CardsY25",
            "namespace": "item",
            "internalName": "CardsY25",
            "displayName": "Halloween Grave Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("card:Y26", <DisplayNameModel>{
            "key": "card:Y26",
            "namespace": "card",
            "internalName": "Y26",
            "displayName": "Giftmas Snowman Friend Card",
            "decidedBy": DecidedByEnum.CARD
        }),
        new DisplayNameBase("item:CardsY26", <DisplayNameModel>{
            "key": "item:CardsY26",
            "namespace": "item",
            "internalName": "CardsY26",
            "displayName": "Giftmas Snowman Friend Card",
            "decidedBy": DecidedByEnum.CARD
        })    
]
}
