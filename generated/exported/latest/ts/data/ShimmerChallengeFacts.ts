import { GameText } from '../model/gameText';
import { ShimmerChallengeModel } from '../model/shimmerChallengeModel';

export class ShimmerChallengeBase { constructor(public index: number, public data: ShimmerChallengeModel) { } }



export const initShimmerChallengeFacts = () => {
    return [    
        new ShimmerChallengeBase(0, <ShimmerChallengeModel>{
            "index": 0,
            "challenge": new GameText("Get_as_much_total_stats_as_possible,_STR_AGI_WIS_and_LUK_combined."),
            "threshold": 50000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 760501
        }),
        new ShimmerChallengeBase(1, <ShimmerChallengeModel>{
            "index": 1,
            "challenge": new GameText("Get_as_much_STR_stat_as_you_can."),
            "threshold": 15000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 228151
        }),
        new ShimmerChallengeBase(2, <ShimmerChallengeModel>{
            "index": 2,
            "challenge": new GameText("Get_as_much_AGI_stat_as_you_can."),
            "threshold": 15000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 228151
        }),
        new ShimmerChallengeBase(3, <ShimmerChallengeModel>{
            "index": 3,
            "challenge": new GameText("Get_as_much_WIS_stat_as_you_can."),
            "threshold": 15000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 228151
        }),
        new ShimmerChallengeBase(4, <ShimmerChallengeModel>{
            "index": 4,
            "challenge": new GameText("Get_as_much_LUK_stat_as_you_can."),
            "threshold": 15000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 228151
        }),
        new ShimmerChallengeBase(5, <ShimmerChallengeModel>{
            "index": 5,
            "challenge": new GameText("Get_the_highest_DPS_(number_of_digits)_you_can,_but_on_a_beginner"),
            "threshold": 14,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 213
        }),
        new ShimmerChallengeBase(6, <ShimmerChallengeModel>{
            "index": 6,
            "challenge": new GameText("Get_the_highest_DPS_(number_of_digits)_you_can,_but_on_a_warrior."),
            "threshold": 18,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 274
        }),
        new ShimmerChallengeBase(7, <ShimmerChallengeModel>{
            "index": 7,
            "challenge": new GameText("Get_the_highest_DPS_(number_of_digits)_you_can,_but_on_a_archer."),
            "threshold": 18,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 274
        }),
        new ShimmerChallengeBase(8, <ShimmerChallengeModel>{
            "index": 8,
            "challenge": new GameText("Get_the_highest_DPS_(number_of_digits)_you_can,_but_on_a_mage."),
            "threshold": 20,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 305
        }),
        new ShimmerChallengeBase(9, <ShimmerChallengeModel>{
            "index": 9,
            "challenge": new GameText("Get_the_highest_Accuracy_stat_you_can."),
            "threshold": 5000000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 76050001
        }),
        new ShimmerChallengeBase(10, <ShimmerChallengeModel>{
            "index": 10,
            "challenge": new GameText("Get_the_highest_Defence_stat._Tank_mains,_it's_your_moment!"),
            "threshold": 20000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 304201
        }),
        new ShimmerChallengeBase(11, <ShimmerChallengeModel>{
            "index": 11,
            "challenge": new GameText("Get_the_highest_Movement_Speed_you_can."),
            "threshold": 500,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 7606
        }),
        new ShimmerChallengeBase(12, <ShimmerChallengeModel>{
            "index": 12,
            "challenge": new GameText("Get_the_highest_Critical_Chance_%_you_can."),
            "threshold": 250,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 3803
        }),
        new ShimmerChallengeBase(13, <ShimmerChallengeModel>{
            "index": 13,
            "challenge": new GameText("Spawn_as_many_Giant_Mobs_this_week_as_you_can."),
            "threshold": 25,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 381
        }),
        new ShimmerChallengeBase(14, <ShimmerChallengeModel>{
            "index": 14,
            "challenge": new GameText("Get_the_highest_Max_HP_as_possible."),
            "threshold": 1500000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 22815001
        }),
        new ShimmerChallengeBase(15, <ShimmerChallengeModel>{
            "index": 15,
            "challenge": new GameText("Get_the_highest_Max_MP_as_possible."),
            "threshold": 1500000,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 22815001
        }),
        new ShimmerChallengeBase(16, <ShimmerChallengeModel>{
            "index": 16,
            "challenge": new GameText("Get_as_many_individual_hits_on_the_DPS_Dummy_as_you_can_within_the_timer."),
            "threshold": 240,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 3651
        }),
        new ShimmerChallengeBase(17, <ShimmerChallengeModel>{
            "index": 17,
            "challenge": new GameText("Get_as_much_Mining_Efficiency_(number_of_digits)_as_you_can."),
            "threshold": 12,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 183
        }),
        new ShimmerChallengeBase(18, <ShimmerChallengeModel>{
            "index": 18,
            "challenge": new GameText("Get_as_much_Choppin_Efficiency_(number_of_digits)_as_you_can."),
            "threshold": 11,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 168
        }),
        new ShimmerChallengeBase(19, <ShimmerChallengeModel>{
            "index": 19,
            "challenge": new GameText("Get_as_much_Fishing_Efficiency_(number_of_digits)_as_you_can."),
            "threshold": 9,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 137
        }),
        new ShimmerChallengeBase(20, <ShimmerChallengeModel>{
            "index": 20,
            "challenge": new GameText("Get_as_much_Catching_Efficiency_(number_of_digits)_as_you_can."),
            "threshold": 10,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 153
        }),
        new ShimmerChallengeBase(21, <ShimmerChallengeModel>{
            "index": 21,
            "challenge": new GameText("Claim_as_much_Guild_GP_this_week_as_you_can."),
            "threshold": 600,
            "shimmersAtThreshold": 10,
            "mostShimmers": 40,
            "scoreForMost": 9127
        })    
]
}
