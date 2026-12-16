import { GuildGiftboxListingModel } from '../model/guildGiftboxListingModel';

export class GuildGiftboxListingBase { constructor(public index: number, public data: GuildGiftboxListingModel) { } }



export const initGuildGiftboxListingRepo = () => {
    return [    
        new GuildGiftboxListingBase(0, <GuildGiftboxListingModel>{
            "position": 1,
            "item": "Trophy9",
            "type": "Trophy",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.002,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(1, <GuildGiftboxListingModel>{
            "position": 2,
            "item": "FoodPotYe3",
            "type": "Boost Food",
            "quantity": 400,
            "low": undefined,
            "high": undefined,
            "chance": 0.0028,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(2, <GuildGiftboxListingModel>{
            "position": 3,
            "item": "FoodPotYe2",
            "type": "Boost Food",
            "quantity": 400,
            "low": undefined,
            "high": undefined,
            "chance": 0.1772,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(3, <GuildGiftboxListingModel>{
            "position": 4,
            "item": "PremiumGem",
            "type": "Gem",
            "quantity": 25,
            "low": undefined,
            "high": undefined,
            "chance": 0.128,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(4, <GuildGiftboxListingModel>{
            "position": 5,
            "item": "PremiumGem",
            "type": "Gem",
            "quantity": 69,
            "low": undefined,
            "high": undefined,
            "chance": 0.012,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(5, <GuildGiftboxListingModel>{
            "position": 6,
            "item": "StoneA3b",
            "type": "Upgrade",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.088,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(6, <GuildGiftboxListingModel>{
            "position": 7,
            "item": "StoneW2",
            "type": "Upgrade",
            "quantity": 3,
            "low": undefined,
            "high": undefined,
            "chance": 0.07,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(7, <GuildGiftboxListingModel>{
            "position": 8,
            "item": "StoneA2",
            "type": "Upgrade",
            "quantity": 4,
            "low": undefined,
            "high": undefined,
            "chance": 0.07,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(8, <GuildGiftboxListingModel>{
            "position": 9,
            "item": "StonePremLUK",
            "type": "Upgrade",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.003,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(9, <GuildGiftboxListingModel>{
            "position": 10,
            "item": "StoneHelm6",
            "type": "Upgrade",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.022,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(10, <GuildGiftboxListingModel>{
            "position": 11,
            "item": "StoneW6",
            "type": "Upgrade",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.025,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(11, <GuildGiftboxListingModel>{
            "position": 12,
            "item": "ExpBalloon1",
            "type": "Exp Balloon",
            "quantity": undefined,
            "low": 1,
            "high": 4,
            "chance": 0.08,
            "quantityKind": "range"
        }),
        new GuildGiftboxListingBase(12, <GuildGiftboxListingModel>{
            "position": 13,
            "item": "ExpBalloon2",
            "type": "Exp Balloon",
            "quantity": undefined,
            "low": 1,
            "high": 3,
            "chance": 0.05,
            "quantityKind": "range"
        }),
        new GuildGiftboxListingBase(13, <GuildGiftboxListingModel>{
            "position": 14,
            "item": "ExpBalloon3",
            "type": "Exp Balloon",
            "quantity": undefined,
            "low": 1,
            "high": 2,
            "chance": 0.02,
            "quantityKind": "range"
        }),
        new GuildGiftboxListingBase(14, <GuildGiftboxListingModel>{
            "position": 15,
            "item": "ResetFrag",
            "type": "Fragment",
            "quantity": 3,
            "low": undefined,
            "high": undefined,
            "chance": 0.05,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(15, <GuildGiftboxListingModel>{
            "position": 16,
            "item": "Timecandy4",
            "type": "Time Candy",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.015,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(16, <GuildGiftboxListingModel>{
            "position": 17,
            "item": "Timecandy3",
            "type": "Time Candy",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.025,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(17, <GuildGiftboxListingModel>{
            "position": 18,
            "item": "Timecandy2",
            "type": "Time Candy",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.05,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(18, <GuildGiftboxListingModel>{
            "position": 19,
            "item": "Timecandy1",
            "type": "Time Candy",
            "quantity": 1,
            "low": undefined,
            "high": undefined,
            "chance": 0.084,
            "quantityKind": "one"
        }),
        new GuildGiftboxListingBase(19, <GuildGiftboxListingModel>{
            "position": 20,
            "item": "PremiumGem",
            "type": "Gem",
            "quantity": 25,
            "low": undefined,
            "high": undefined,
            "chance": 0.026,
            "quantityKind": "one"
        })    
]
}
