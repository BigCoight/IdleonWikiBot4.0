import { CookingMasteryFlavourModel } from '../model/cookingMasteryFlavourModel';

export class CookingMasteryFlavourBase { constructor(public index: number, public data: CookingMasteryFlavourModel) { } }



export const initCookingMasteryRepo = () => {
    return [    
        new CookingMasteryFlavourBase(0, <CookingMasteryFlavourModel>{
            "index": 0,
            "name": "SALTY",
            "perLevel": 200,
            "rank": 0,
            "text": "Boosts your Cooking Mastery EXP gains by +{% per POW 10 Ladles you've ever used, which is currently $ ladles used. @   @ Total Bonus:+^% EXP gains @   @ Based on all your upgrades, your total Cooking Mastery EXP rate is &/hr. It's also shown there on the right, see it?"
        }),
        new CookingMasteryFlavourBase(1, <CookingMasteryFlavourModel>{
            "index": 1,
            "name": "SPICY",
            "perLevel": 1,
            "rank": 1,
            "text": "Boosts your Cooking Mastery EXP gains by +{% per Cooking LV of your entire Account above 1000, which is currently LV $. @   @ Keep in mind each of these upgrades is multiplicative. @   @ Total Bonus:+^% EXP gains"
        }),
        new CookingMasteryFlavourBase(2, <CookingMasteryFlavourModel>{
            "index": 2,
            "name": "SWEET",
            "perLevel": 30,
            "rank": 5,
            "text": "Boosts your Cooking Mastery EXP gains by +{% per level of your Divorce Cake meal above Lv.75. @ So yea, you need at least Lv 76 Divorce Cake... yours is Lv $ @  @   @ Total Bonus:+^% EXP gains"
        }),
        new CookingMasteryFlavourBase(3, <CookingMasteryFlavourModel>{
            "index": 3,
            "name": "SMOKY",
            "perLevel": 10,
            "rank": 10,
            "text": "When gaining daily ribbons, there's an extra +$% chance they are +1 rank higher than they otherwise would've been. @   @ As normal in IdleOn, 150% here would mean you're guaranteed +1 Rank and have a 50% chance at +2 Ranks."
        }),
        new CookingMasteryFlavourBase(4, <CookingMasteryFlavourModel>{
            "index": 4,
            "name": "SOUR",
            "perLevel": 2,
            "rank": 25,
            "text": "Boosts your Cooking Mastery EXP gains by +{% per total Rank of all your Ribbons across all meals, which is currently $. @   @ Total Bonus:+^% EXP gains"
        }),
        new CookingMasteryFlavourBase(5, <CookingMasteryFlavourModel>{
            "index": 5,
            "name": "SAVORY",
            "perLevel": 20,
            "rank": 100,
            "text": "Boosts your Cooking Mastery EXP gains by +{% per Cooking Mastery Rank you are. @   @ You're currently Rank $ @   @ Total Bonus:+^% Exp gains"
        })    
]
}
