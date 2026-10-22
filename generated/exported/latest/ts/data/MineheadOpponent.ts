import { GameText } from '../model/gameText';
import { MineheadOpponentRowModel } from '../model/mineheadOpponentRowModel';

export class MineheadOpponentRowBase { constructor(public index: number, public data: MineheadOpponentRowModel) { } }



export const initMineheadOpponent = () => {
    return [    
        new MineheadOpponentRowBase(0, <MineheadOpponentRowModel>{
            "position": 0,
            "opponentId": 20,
            "name": new GameText("Bronzehead"),
            "ordinal": new GameText("first"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("}x Total Damage and }x Drop Rate! @ (NOTE:All Bonuses earned from beating Opponents affect the rest of the game)"),
            "bonusAmount": 10,
            "hitPoints": 5,
            "depthCharges": 1
        }),
        new MineheadOpponentRowBase(1, <MineheadOpponentRowModel>{
            "position": 1,
            "opponentId": 3,
            "name": new GameText("Gemhead"),
            "ordinal": new GameText("second"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{% AFK gains for Research! This affects offline Research, you get 100% gains if you're online! Current Research AFK rate: $%."),
            "bonusAmount": 2,
            "hitPoints": 14.4,
            "depthCharges": 1
        }),
        new MineheadOpponentRowBase(2, <MineheadOpponentRowModel>{
            "position": 2,
            "opponentId": 19,
            "name": new GameText("Yarnhead"),
            "ordinal": new GameText("third"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{ new Research Magnifier to study your Observations!"),
            "bonusAmount": 1,
            "hitPoints": 42.120000000000005,
            "depthCharges": 1
        }),
        new MineheadOpponentRowBase(3, <MineheadOpponentRowModel>{
            "position": 3,
            "opponentId": 16,
            "name": new GameText("Sashimihead"),
            "ordinal": new GameText("fourth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Increases the Max LV of 'Blooming Axe' upgrade in Breeding by +{ LVs"),
            "bonusAmount": 40,
            "hitPoints": 116.64000000000001,
            "depthCharges": 2
        }),
        new MineheadOpponentRowBase(4, <MineheadOpponentRowModel>{
            "position": 4,
            "opponentId": 21,
            "name": new GameText("Bleckhead"),
            "ordinal": new GameText("fifth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{% Damage per Weapon POW. Based on your current weapon, you're getting $x Damage"),
            "bonusAmount": 1,
            "hitPoints": 304.4304,
            "depthCharges": 2
        }),
        new MineheadOpponentRowBase(5, <MineheadOpponentRowModel>{
            "position": 5,
            "opponentId": 17,
            "name": new GameText("Saturnhead"),
            "ordinal": new GameText("sixth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("All of Bubba the Seal's upgrades are }x cheaper than normal"),
            "bonusAmount": 100,
            "hitPoints": 755.8272000000001,
            "depthCharges": 2
        }),
        new MineheadOpponentRowBase(6, <MineheadOpponentRowModel>{
            "position": 6,
            "opponentId": 1,
            "name": new GameText("Basshead"),
            "ordinal": new GameText("seventh"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Multiplies Minehead Currency gain by }x"),
            "bonusAmount": 50,
            "hitPoints": 1802.6478720000002,
            "depthCharges": 3
        }),
        new MineheadOpponentRowBase(7, <MineheadOpponentRowModel>{
            "position": 7,
            "opponentId": 12,
            "name": new GameText("Kelphead"),
            "ordinal": new GameText("eighth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Unlock another Atom for your Atom Collider, which boosts minehead currency gain when upgraded"),
            "bonusAmount": 1,
            "hitPoints": 7701.728002560001,
            "depthCharges": 4
        }),
        new MineheadOpponentRowBase(8, <MineheadOpponentRowModel>{
            "position": 8,
            "opponentId": 14,
            "name": new GameText("Snouthead"),
            "ordinal": new GameText("ninth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{ more weekly Exotic Market purchases for Farming, and first few purchases cost no crops"),
            "bonusAmount": 2,
            "hitPoints": 17328.888005760004,
            "depthCharges": 4
        }),
        new MineheadOpponentRowBase(9, <MineheadOpponentRowModel>{
            "position": 9,
            "opponentId": 26,
            "name": new GameText("Threadhead"),
            "ordinal": new GameText("tenth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{ Max LVs for blessing upgrades, for all Divinities"),
            "bonusAmount": 80,
            "hitPoints": 38164.32746680321,
            "depthCharges": 5
        }),
        new MineheadOpponentRowBase(10, <MineheadOpponentRowModel>{
            "position": 10,
            "opponentId": 8,
            "name": new GameText("Clownhead"),
            "ordinal": new GameText("eleventh"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{% extra AFK gains for research"),
            "bonusAmount": 3,
            "hitPoints": 154276.54154939813,
            "depthCharges": 5
        }),
        new MineheadOpponentRowBase(11, <MineheadOpponentRowModel>{
            "position": 11,
            "opponentId": 2,
            "name": new GameText("Goldhead"),
            "ordinal": new GameText("twelfth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("}x multiplier to Bucks gained in the Sushi Station"),
            "bonusAmount": 25,
            "hitPoints": 332082.10700357804,
            "depthCharges": 5
        }),
        new MineheadOpponentRowBase(12, <MineheadOpponentRowModel>{
            "position": 12,
            "opponentId": 13,
            "name": new GameText("Maizehead"),
            "ordinal": new GameText("thirteenth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{ new Magnifier, with which you can more carefully observe your Observations!"),
            "bonusAmount": 1,
            "hitPoints": 2822823.5622195513,
            "depthCharges": 6
        }),
        new MineheadOpponentRowBase(13, <MineheadOpponentRowModel>{
            "position": 13,
            "opponentId": 9,
            "name": new GameText("Ironhead"),
            "ordinal": new GameText("fourteenth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{ LVs for your Grind Time bubble every day"),
            "bonusAmount": 30,
            "hitPoints": 10975725.41828094,
            "depthCharges": 7
        }),
        new MineheadOpponentRowBase(14, <MineheadOpponentRowModel>{
            "position": 14,
            "opponentId": 28,
            "name": new GameText("Purrhead"),
            "ordinal": new GameText("fifteenth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{% grand discovery chance per Spelunking LV"),
            "bonusAmount": 2,
            "hitPoints": 22847179.787947796,
            "depthCharges": 8
        }),
        new MineheadOpponentRowBase(15, <MineheadOpponentRowModel>{
            "position": 15,
            "opponentId": 5,
            "name": new GameText("Screamhead"),
            "ordinal": new GameText("sixteenth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{ daily bubble LVs from Kattlekruk divinity"),
            "bonusAmount": 10,
            "hitPoints": 47158973.5465815,
            "depthCharges": 10
        }),
        new MineheadOpponentRowBase(16, <MineheadOpponentRowModel>{
            "position": 16,
            "opponentId": 15,
            "name": new GameText("Ballhead"),
            "ordinal": new GameText("seventeenth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("The trapping bonus from your Magnesium Atom keeps increasing for +{ extra days"),
            "bonusAmount": 20,
            "hitPoints": 178741016.494849,
            "depthCharges": 10
        }),
        new MineheadOpponentRowBase(17, <MineheadOpponentRowModel>{
            "position": 17,
            "opponentId": 10,
            "name": new GameText("Grosshead"),
            "ordinal": new GameText("eighteenth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("}x higher chance to grow Chemical Plants in Gaming"),
            "bonusAmount": 5,
            "hitPoints": 363767860.4093668,
            "depthCharges": 11
        }),
        new MineheadOpponentRowBase(18, <MineheadOpponentRowModel>{
            "position": 18,
            "opponentId": 7,
            "name": new GameText("Blindhead"),
            "ordinal": new GameText("nineteenth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{ more Trimmed Construction Slot, which build things $x faster"),
            "bonusAmount": 1,
            "hitPoints": 735931216.8653764,
            "depthCharges": 12
        }),
        new MineheadOpponentRowBase(19, <MineheadOpponentRowModel>{
            "position": 19,
            "opponentId": 24,
            "name": new GameText("Detahead"),
            "ordinal": new GameText("twentieth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("}x extra Monument AFK Hours gained from all sources for all monuments"),
            "bonusAmount": 25,
            "hitPoints": 10958505364.603415,
            "depthCharges": 12
        }),
        new MineheadOpponentRowBase(20, <MineheadOpponentRowModel>{
            "position": 20,
            "opponentId": 0,
            "name": new GameText("Brainhead"),
            "ordinal": new GameText("twenty first"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{ new Magnifier, further expanding your capacity to scrutinize and systematically examine your Observations"),
            "bonusAmount": 1,
            "hitPoints": 21944406992.61834,
            "depthCharges": 12
        }),
        new MineheadOpponentRowBase(21, <MineheadOpponentRowModel>{
            "position": 21,
            "opponentId": 6,
            "name": new GameText("Raspberryhead"),
            "ordinal": new GameText("twenty second"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("+{% Hat Rack bonus multi"),
            "bonusAmount": 2,
            "hitPoints": 43749947805.25642,
            "depthCharges": 14
        }),
        new MineheadOpponentRowBase(22, <MineheadOpponentRowModel>{
            "position": 22,
            "opponentId": 18,
            "name": new GameText("Leopahead"),
            "ordinal": new GameText("twenty third"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("}x daily amber gains from your Biggest Hauls in Spelunking"),
            "bonusAmount": 50,
            "hitPoints": 160712824403.017,
            "depthCharges": 14
        }),
        new MineheadOpponentRowBase(23, <MineheadOpponentRowModel>{
            "position": 23,
            "opponentId": 4,
            "name": new GameText("Baldhead"),
            "ordinal": new GameText("twenty fourth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 23,
            "hitPoints": 317940019818.98175,
            "depthCharges": 14
        }),
        new MineheadOpponentRowBase(24, <MineheadOpponentRowModel>{
            "position": 24,
            "opponentId": 22,
            "name": new GameText("Royalhead"),
            "ordinal": new GameText("twenty fifth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 24,
            "hitPoints": 626847254040.4166,
            "depthCharges": 15
        }),
        new MineheadOpponentRowBase(25, <MineheadOpponentRowModel>{
            "position": 25,
            "opponentId": 11,
            "name": new GameText("Stouthead"),
            "ordinal": new GameText("twenty sixth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 25,
            "hitPoints": 2279216615690.955,
            "depthCharges": 15
        }),
        new MineheadOpponentRowBase(26, <MineheadOpponentRowModel>{
            "position": 26,
            "opponentId": 23,
            "name": new GameText("Chillhead"),
            "ordinal": new GameText("twenty seventh"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 26,
            "hitPoints": 17866296392765.133,
            "depthCharges": 16
        }),
        new MineheadOpponentRowBase(27, <MineheadOpponentRowModel>{
            "position": 27,
            "opponentId": 25,
            "name": new GameText("Summerhead"),
            "ordinal": new GameText("twenty eighth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 27,
            "hitPoints": 34918104163073.73,
            "depthCharges": 17
        }),
        new MineheadOpponentRowBase(28, <MineheadOpponentRowModel>{
            "position": 28,
            "opponentId": 27,
            "name": new GameText("Tentahead"),
            "ordinal": new GameText("twenty ninth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 28,
            "hitPoints": 125935089433068.12,
            "depthCharges": 18
        }),
        new MineheadOpponentRowBase(29, <MineheadOpponentRowModel>{
            "position": 29,
            "opponentId": 29,
            "name": new GameText("Humungohead"),
            "ordinal": new GameText("thirtieth"),
            "title": new GameText("the honorable"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 29,
            "hitPoints": 244935850060051.3,
            "depthCharges": 18
        }),
        new MineheadOpponentRowBase(30, <MineheadOpponentRowModel>{
            "position": 30,
            "opponentId": 30,
            "name": new GameText("Mr Minehead"),
            "ordinal": new GameText("final"),
            "title": new GameText("the big man himself"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 30,
            "hitPoints": 475340826625942.75,
            "depthCharges": 19
        }),
        new MineheadOpponentRowBase(31, <MineheadOpponentRowModel>{
            "position": 31,
            "opponentId": 31,
            "name": new GameText("Boghead"),
            "ordinal": new GameText("permanent"),
            "title": new GameText("the never ending"),
            "bonus": new GameText("Nothing... yet..."),
            "bonusAmount": 31,
            "hitPoints": 1703085791349619,
            "depthCharges": 19
        })    
]
}
