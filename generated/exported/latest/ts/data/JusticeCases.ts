import { GameText } from '../model/gameText';
import { JusticeAppearanceModel } from '../model/justiceAppearanceModel';
import { JusticeCasesRowModel } from '../model/justiceCasesRowModel';
import { JusticeChangeModel } from '../model/justiceChangeModel';
import { JusticeTestModel } from '../model/justiceTestModel';

export class JusticeCasesRowBase { constructor(public index: number, public data: JusticeCasesRowModel) { } }



export const initJusticeCases = () => {
    return [    
        new JusticeCasesRowBase(0, <JusticeCasesRowModel>{
            "index": 0,
            "npcIndex": 0,
            "text": new GameText("Can_I_has_{_coins_pwease?"),
            "approveEffects": "c-1.h2",
            "rejectEffects": "h-1",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(1, <JusticeCasesRowModel>{
            "index": 1,
            "npcIndex": 1,
            "text": new GameText("I_got_fined_{_coins_by_YOUR_LAWS_for_using_the_5_finger_discount!_Can_you_waive_this_fine?_I_really_don't_want_to_pay_it!"),
            "approveEffects": "h1",
            "rejectEffects": "c2.h-1",
            "scaledCurrencies": "ch",
            "approveCheck": "no",
            "npc": new GameText("Reainmated_Hand"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(2, <JusticeCasesRowModel>{
            "index": 2,
            "npcIndex": 2,
            "text": new GameText("Your_honor,_I_seek_an_investment_of_{_coins_in_order_to_grow_my_Student_Loans_company_and_acquire_new_victims._I_promise_your_money_will_double_by_next_time_you_see_me."),
            "approveEffects": "c-3.h-1",
            "rejectEffects": "h2",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Head_Honcho_of_Big_Biz_LLC"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "StudentLoanInvest",
                    "value": "Math.abs(approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(3, <JusticeCasesRowModel>{
            "index": 3,
            "npcIndex": 2,
            "text": new GameText("Good_afternoon,_I_represent_a_third_party_who_would_like_to_buy_your_popularity,_yes_ALL_of_it,_for_2_coins_per_pop._Would_you_be_interested_in_this?"),
            "approveEffects": "_",
            "rejectEffects": "h1",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Head_Honcho_of_Big_Biz_LLC"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.round(c+2*h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "0",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(4, <JusticeCasesRowModel>{
            "index": 4,
            "npcIndex": 0,
            "text": new GameText("Hewwo_OwO_can_u_tell_everyone_they_are_stinky_heads?_Also_ummmmmmmm..._are_you_skibbidy?"),
            "approveEffects": "h-1",
            "rejectEffects": "h1",
            "scaledCurrencies": "h",
            "approveCheck": "no",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(5, <JusticeCasesRowModel>{
            "index": 5,
            "npcIndex": 4,
            "text": new GameText("It's_a_heart_attack._You're_currently_in_the_hospital,_you'll_make_a_full_recovery_if_you_pay_{_coins_for_the_best_cardiologist."),
            "approveEffects": "c-5",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(6, <JusticeCasesRowModel>{
            "index": 6,
            "npcIndex": 4,
            "text": new GameText("You're_in_a_coma._Yea,_car_crash_on_your_way_to_the_next_court_case._You'll_recover,_but_only_if_you_pay_{_coins_to_cover_the_doctor_fees."),
            "approveEffects": "c-4",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(7, <JusticeCasesRowModel>{
            "index": 7,
            "npcIndex": 4,
            "text": new GameText("Snake_attack_during_a_weekend_hike._You_really_are_quite_the_extravert!_But,_the_venom_will_cause_quite_a_lot_of_stress_if_you_don't_buy_the_cure..._last_I_checked,_it_currently_goes_for_{_coins."),
            "approveEffects": "c-4",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(8, <JusticeCasesRowModel>{
            "index": 8,
            "npcIndex": 4,
            "text": new GameText("Shark_attack_during_a_weekend_hike_in_the_ocean._You_REALLY_are_quite_the_extravert._But,_without_proper_care_that_wound_is_going_to_get_a_lot_worse!_It's_gonna_be_{_coins_for_full_medicare."),
            "approveEffects": "c-3",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(9, <JusticeCasesRowModel>{
            "index": 9,
            "npcIndex": 4,
            "text": new GameText("Well_that_Stream_could_have_gone_better..._you're_a_Millennial_judge,_of_course_you_stream_in_your_free_time._Look,_unless_you_give_me_{_coins_to_wipe_your_memory,_you're_going_to_feel_REALLY_bad_for_a_long_time._Like,_really_bad."),
            "approveEffects": "c-4",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(10, <JusticeCasesRowModel>{
            "index": 10,
            "npcIndex": 4,
            "text": new GameText("Uhhh..._hey...?_Why_am_I_here?_You_seem_fine._But,_since_I_AM_here,_I'm_a_bit_short_on_rent._Soooo_give_me_{_coins,_or_I'll_be_taking_1_mental_health_of_yours!"),
            "approveEffects": "c-3",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(11, <JusticeCasesRowModel>{
            "index": 11,
            "npcIndex": 4,
            "text": new GameText("Blocked_artery._Your_spouse_rushed_you_to_the_hospital_at_quite_the_pace,_you_should_say_thanks_if_you_ever_see_them_again!_The_bill_is_looking_to_be_about_{_coins,_are_you_ready_to_pay_up?"),
            "approveEffects": "c-4",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(12, <JusticeCasesRowModel>{
            "index": 12,
            "npcIndex": 4,
            "text": new GameText("Someone_you_rejected_is_putting_their_plot_into_action..._yea,_like,_right_now._Don't_be_too_surprised,_you're_really_not_that_popular._You_won't_come_out_unscathed_unless_you_pay_{_coins_to_hire_a_better_Bailiff."),
            "approveEffects": "c-6",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "h",
                            "op": "==",
                            "value": 0,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(13, <JusticeCasesRowModel>{
            "index": 13,
            "npcIndex": 4,
            "text": new GameText("No_no,_I'm_not_here_for_you._It's..._well,_it's_Little_Timmy._After_that_3rd_rejection,_he_ran_home_crying_and_won't_come_out_of_his_room._It's_gonna_cost_you_{_coins_to_make_him_feel_better,_or_you_can_just_live_with_the_guilt."),
            "approveEffects": "c-8",
            "rejectEffects": "m-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": "c",
                                    "op": "==",
                                    "value": 0,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": ">=",
                            "value": 3,
                            "chance": undefined,
                            "mark": "TimmyRejections",
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(14, <JusticeCasesRowModel>{
            "index": 14,
            "npcIndex": 4,
            "text": new GameText("Uh_oh,_looks_like_your_bills_finally_got_the_better_of_you!_I_guess_managing_money_ain't_so_easy_after_all._Look,_if_you_give_me_}_popularity,_I'll_save_you_the_embarassment_of_an_empty_coffer."),
            "approveEffects": "h-1.c1",
            "rejectEffects": "m-1",
            "scaledCurrencies": "h",
            "approveCheck": "popcheck",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "c",
                            "op": "==",
                            "value": 0,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": "==",
                                    "value": 1,
                                    "chance": undefined,
                                    "mark": "BrokeDeath",
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(15, <JusticeCasesRowModel>{
            "index": 15,
            "npcIndex": 4,
            "text": new GameText("You're_broke...?_AGAIN???_I_even_gave_you_a_coin_myself_last_time!_Nope,_you're_not_weaseling_your_way_out_of_this_one_you_sneaky_beaky._Approve,_reject,_dismiss,_I_don't_care,_I'm_taking_some_of_your_mental_with_me."),
            "approveEffects": "m-1",
            "rejectEffects": "m-1",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("The_Harbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": [
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": undefined,
                                            "op": undefined,
                                            "value": undefined,
                                            "chance": ".4*h/(h+20)",
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        },
                                        {
                                            "every": undefined,
                                            "at": undefined,
                                            "stat": "h",
                                            "op": ">",
                                            "value": 2,
                                            "chance": undefined,
                                            "mark": undefined,
                                            "held": undefined,
                                            "heard": undefined,
                                            "case": undefined,
                                            "plus": undefined,
                                            "verdict": undefined,
                                            "npc": undefined,
                                            "all": undefined,
                                            "not": undefined
                                        }
                                    ],
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "c",
                            "op": "==",
                            "value": 0,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": "==",
                            "value": 1,
                            "chance": undefined,
                            "mark": "BrokeDeath",
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": [
                {
                    "stat": "m",
                    "mark": undefined,
                    "value": "Math.round(m+-1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": 0,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": 1,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 2,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(16, <JusticeCasesRowModel>{
            "index": 16,
            "npcIndex": 1,
            "text": new GameText("Good_going_judge,_your_STUPID_laws_just_got_me_arrested!_You_HAVE_to_pay_my_bail_of_{_coins,_you_OWE_me_for_enforcing_such_dumb_rules!!!"),
            "approveEffects": "c-3.h1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Reainmated_Hand"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(17, <JusticeCasesRowModel>{
            "index": 17,
            "npcIndex": 1,
            "text": new GameText("Here_judge,_I_brought_the_{_coins_I_owe_for_my_previous_misdemeanors._Just_shake_my_hand_first,_I_promise_I_wont_do_anything_to_damage_your_mental_health!_Hehehe..."),
            "approveEffects": "c5.m-1",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Reainmated_Hand"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(18, <JusticeCasesRowModel>{
            "index": 18,
            "npcIndex": 3,
            "text": new GameText("Hey_pal,_how_we_doin'?_You_lookin'_for_some_extra_cash?_I_got_{_coins_on_me,_take_em!_Don't_ask_questions,_'specially_'bout_where_I_got_'em_from."),
            "approveEffects": "c3.h-1",
            "rejectEffects": "h1",
            "scaledCurrencies": "ch",
            "approveCheck": "no",
            "npc": new GameText("Mister_Bribe"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(19, <JusticeCasesRowModel>{
            "index": 19,
            "npcIndex": 3,
            "text": new GameText("Hey_friendo._Is_me_again,_what's_good?_I_got_a_huge_score,_and_wanted_to_share_some_of_it!_Here,_have_{_coins,_but_your_mental_health_will_take_a_hit_when_you_hear_the_news_tonight..."),
            "approveEffects": "c7.m-1",
            "rejectEffects": "h1",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Mister_Bribe"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(20, <JusticeCasesRowModel>{
            "index": 20,
            "npcIndex": 3,
            "text": new GameText("Aight,_check_it._I_ain't_done_no_dirty_tricks_this_time,_I_got_a_shiny_clean_coin_right_'ere,_just_for_you!_Seriously,_take_it!"),
            "approveEffects": "c1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Mister_Bribe"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(21, <JusticeCasesRowModel>{
            "index": 21,
            "npcIndex": 5,
            "text": new GameText("Retirement_is_important,_trust_me_I'd_know!_I'll_give_you_1_retirement_chest,_but_it'll_cost_you_{_coins."),
            "approveEffects": "r1.c-2",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Retirement_Chester"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": 5,
                            "at": 1,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": 3,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": ">",
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".4",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(22, <JusticeCasesRowModel>{
            "index": 22,
            "npcIndex": 5,
            "text": new GameText("Retirement_is_the_key_to_happiness,_trust_me_I'd_know!_I'll_give_you_1_retirement_chest,_but_it'll_cost_you_}_popularity."),
            "approveEffects": "r1.h-1",
            "rejectEffects": "_",
            "scaledCurrencies": "h",
            "approveCheck": "popcheck",
            "npc": new GameText("Retirement_Chester"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": 5,
                            "at": 1,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": 3,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": ">",
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".4",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(23, <JusticeCasesRowModel>{
            "index": 23,
            "npcIndex": 6,
            "text": new GameText("Oh_boy,_I'm_in_the_Justice_Monument_minigame_again!_Wanna_trade_some_of_your_coins_for_my_popularity?_Also_it's_ok_if_you_don't_have_enough_coins,_I_have_plenty_of_popularity_to_go_around!"),
            "approveEffects": "c-2.h1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "ch",
            "approveCheck": "no",
            "npc": new GameText("Scripticus"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(24, <JusticeCasesRowModel>{
            "index": 24,
            "npcIndex": 6,
            "text": new GameText("Hey_it's_me,_everyone's_favorite_wiggly_piece_of_paper!_I_really_want_to_help_the_next_guy,_can_you_PROMISE_me_you'll_Approve_the_next_case?_I'll_give_you_{_coins._Please?"),
            "approveEffects": "c3",
            "rejectEffects": "h-1",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Scripticus"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "ScripticusApprovePromise",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(25, <JusticeCasesRowModel>{
            "index": 25,
            "npcIndex": 8,
            "text": new GameText("I've_been_watching_you_closely,_and_I_wanted_to_thank_you_for_everything_you've_done_for_the_community_with_a_gift_of_{_coins,_and_1_Retirement_Chest!"),
            "approveEffects": "c5.r1",
            "rejectEffects": "m-999",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("The_Gratefulbinger"),
            "appears": [
                {
                    "when": [
                        {
                            "every": 5,
                            "at": 0,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "h",
                            "op": ">",
                            "value": 2,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".4*h/(h+20)",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(26, <JusticeCasesRowModel>{
            "index": 26,
            "npcIndex": 7,
            "text": new GameText("Mmmm_yeeees,_charmed_your_honor._Perchance_could_I_get_a_loan_of_all_your_money?_I_will_give_it_all_back_next_you_see_me,_and_you_would_make_me_one_very_happy_bean_oh_hohoho_yeeees!"),
            "approveEffects": "h12",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Esquire_Bored_Bean"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "BeanLoan",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "BeanLoan",
                    "value": "c",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "0",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(27, <JusticeCasesRowModel>{
            "index": 27,
            "npcIndex": 7,
            "text": new GameText("Huzzah,_it_is_I!_Would_you_like_to_buy_a_mental_health,_perchance?_I_doooo_have_the_greatest_mind_ever_to_grace_this_court!_All_it_will_cost_you_is..._HALF_of_all_your_coins!"),
            "approveEffects": "m1",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Esquire_Bored_Bean"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".15",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "BeanLoan",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.floor(c/2)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(28, <JusticeCasesRowModel>{
            "index": 28,
            "npcIndex": 7,
            "text": new GameText("Hark,_I_have_returned_bearing_the_gift_of_a_Retirement_Chest,_albeit_only_if_you_can_solve_my_riddle._Tell_me_magistrate..._as_I_am_royalty,_what_action_to_me_speaks_loudest,_yet_not_at_all?"),
            "approveEffects": "h-1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Esquire_Bored_Bean"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".15",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "BeanLoan",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": [
                {
                    "stat": "r",
                    "mark": undefined,
                    "value": "Math.round(r+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": 0,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": 1,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 2,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(29, <JusticeCasesRowModel>{
            "index": 29,
            "npcIndex": 7,
            "text": new GameText("I_have_a_deeeelightful_proposition_for_you!_Every_time_you_Approve_a_case,_I_will_give_4_coins._However,_two_rejections_and_I_will_make_you_infinitely_unpopular._Any_Case_Dismissal_will_void_this_deal."),
            "approveEffects": "_",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Esquire_Bored_Bean"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": ".15",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "BeanLoan",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "BeanDeal",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "BeanDeal",
                    "value": "2",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(30, <JusticeCasesRowModel>{
            "index": 30,
            "npcIndex": 0,
            "text": new GameText("Can_u_subskwibe_to_my_yootoob_channel_pwease??_Is_free!!!"),
            "approveEffects": "h1",
            "rejectEffects": "h-2",
            "scaledCurrencies": "h",
            "approveCheck": "no",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(31, <JusticeCasesRowModel>{
            "index": 31,
            "npcIndex": 3,
            "text": new GameText("Eyo_was_up_my_guy,_I_got_a_bit_of_a_deal_for_ya._{_coins,_but_you_can't_Approve_that_Little_Timmy_fella_next_you_see_him._Whatchu_think?"),
            "approveEffects": "c3",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Mister_Bribe"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RejectTimmyDeal",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(32, <JusticeCasesRowModel>{
            "index": 32,
            "npcIndex": 0,
            "text": new GameText("I_stole_my_fwends_toy,_and_he_said_I_am_under_arrest._Can_I_be_free_pwease?_I_will_give_u_{_coins..._did_I_do_bribe_right?_Daddy_teached_it_to_me_today!"),
            "approveEffects": "c1.h-1",
            "rejectEffects": "h1",
            "scaledCurrencies": "ch",
            "approveCheck": "no",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(33, <JusticeCasesRowModel>{
            "index": 33,
            "npcIndex": 5,
            "text": new GameText("Retirement_is_everything,_trust_me_I'd_know!_I'll_give_you_1_retirement_chest,_but_I_want_1_mental_health..._unless_you're_down_to_your_last_one,_then_you_can_have_the_chest_free."),
            "approveEffects": "r1",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Retirement_Chester"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": [
                {
                    "stat": "m",
                    "mark": undefined,
                    "value": "Math.round(m+-1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": "m",
                            "op": ">=",
                            "value": 2,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(34, <JusticeCasesRowModel>{
            "index": 34,
            "npcIndex": 6,
            "text": new GameText("Can_I_get_a_{_coin_loan_to_buy_my_next_kitchen_in_World_4?_I_play_the_game_too_you_know!_I'll_give_you_back_the_coins_plus_interest_next_time_you_see_me,_AND_you'll_have_my_gratitude!"),
            "approveEffects": "c-2.h1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Scripticus"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "ScripticusLoan",
                    "value": "Math.abs(approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(35, <JusticeCasesRowModel>{
            "index": 35,
            "npcIndex": 2,
            "text": new GameText("Greetings,_I_come_to_you_today_seeking_a_}_popularity_investment_since_my_last_company_spilled_some,_well,_accidentally_spilled..._look,_I_am_willing_to_offer_a_LOT_of_coins!"),
            "approveEffects": "h-1.c3",
            "rejectEffects": "h1",
            "scaledCurrencies": "hc",
            "approveCheck": "popcheck",
            "npc": new GameText("Head_Honcho_of_Big_Biz_LLC"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(36, <JusticeCasesRowModel>{
            "index": 36,
            "npcIndex": 2,
            "text": new GameText("Greetings,_I_come_to_you_today_seeking_a_{_coin_investment_in_my_time_management_company._I_guarantee_you_a_250%_return,_but_it_will_take_15_court_cases_to_mature."),
            "approveEffects": "c-5",
            "rejectEffects": "h1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Head_Honcho_of_Big_Biz_LLC"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "TimeBizInvestT",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimeBizInvestQ",
                    "value": "Math.abs(approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": undefined,
                    "mark": "TimeBizInvestT",
                    "value": "15",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(37, <JusticeCasesRowModel>{
            "index": 37,
            "npcIndex": 5,
            "text": new GameText("Retirement_is_the_top_priority,_trust_me!_I'll_give_you_1_retirement_chest_to_get_you_going,_but_I'll_be_taking_{_coins_and_}_popularity_whether_you_have_them_or_not!"),
            "approveEffects": "r1.c-2.h-1",
            "rejectEffects": "_",
            "scaledCurrencies": "ch",
            "approveCheck": "no",
            "npc": new GameText("Retirement_Chester"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(38, <JusticeCasesRowModel>{
            "index": 38,
            "npcIndex": 3,
            "text": new GameText("Ok_dog_hear_me_out,_I_had_this_dope_idea_while_I_was_drying_out_yesterday..._a_reverse_bribe!_You_give_me_{_coins,_and_I'll_boost_your_popularity"),
            "approveEffects": "c-1.h1",
            "rejectEffects": "_",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Mister_Bribe"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(39, <JusticeCasesRowModel>{
            "index": 39,
            "npcIndex": 5,
            "text": new GameText("Retirement_is_the_number_one_source_of_all_things_good,_trust_me!_I'll_give_you_1_retirement_chest_completely_free_just_to_show_you_how_right_I_am!"),
            "approveEffects": "r1",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Retirement_Chester"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(40, <JusticeCasesRowModel>{
            "index": 40,
            "npcIndex": 9,
            "text": new GameText("Sup._Heads_you_win_a_bunch_of_coins,_Tails_you_lose_some_coins._You_wanna_flip_for_it?"),
            "approveEffects": "c3",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Cool_Bird"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.round(c-1.65*approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(41, <JusticeCasesRowModel>{
            "index": 41,
            "npcIndex": 9,
            "text": new GameText("Sup._Heads_you_dope_as_heck,_Tails_you_fail_the_vibe_check._You_wanna_flip_for_it?"),
            "approveEffects": "h2",
            "rejectEffects": "_",
            "scaledCurrencies": "h",
            "approveCheck": "no",
            "npc": new GameText("Cool_Bird"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "Math.round(h-1.65*approve_h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(42, <JusticeCasesRowModel>{
            "index": 42,
            "npcIndex": 9,
            "text": new GameText("Sup._Heads_you_win_2_Retirement_Chests,_Tails_you_lose_1_Retirement_Chest._You_wanna_flip_for_it?"),
            "approveEffects": "r2",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Cool_Bird"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "r",
                    "mark": undefined,
                    "value": "Math.max(-2,Math.round(r-3))",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(43, <JusticeCasesRowModel>{
            "index": 43,
            "npcIndex": 2,
            "text": new GameText("Greetings,_I_have_a_fantastic_opportunity_for_you!_For_just_{_coins,_I_will_invest_in_a_crypto_coin_and_will_share_the_profits!_1_coin_returned_every_day_for_15_days!"),
            "approveEffects": "c-6.h-1",
            "rejectEffects": "h1",
            "scaledCurrencies": "_",
            "approveCheck": "coincheck",
            "npc": new GameText("Head_Honcho_of_Big_Biz_LLC"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "CryptoInvest",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "CryptoInvest",
                    "value": "15",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(44, <JusticeCasesRowModel>{
            "index": 44,
            "npcIndex": 12,
            "text": new GameText("Me_like_coin._Me_collect_coin!_You_give_me_{_coin,_I_give_you_random_gift!"),
            "approveEffects": "c-1.r1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Grumblo"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(45, <JusticeCasesRowModel>{
            "index": 45,
            "npcIndex": 12,
            "text": new GameText("Me_like_coin._Me_collect_coin!_You_give_me_{_coin,_I_give_you_random_gift!"),
            "approveEffects": "c-1.h3",
            "rejectEffects": "_",
            "scaledCurrencies": "hc",
            "approveCheck": "coincheck",
            "npc": new GameText("Grumblo"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(46, <JusticeCasesRowModel>{
            "index": 46,
            "npcIndex": 12,
            "text": new GameText("Me_like_coin._Me_collect_coin!_You_give_me_{_coin,_I_give_you_random_gift!"),
            "approveEffects": "c-1.m1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Grumblo"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(47, <JusticeCasesRowModel>{
            "index": 47,
            "npcIndex": 12,
            "text": new GameText("Me_like_coin._Me_collect_coin!_You_give_me_{_coin,_I_give_you_random_gift!"),
            "approveEffects": "c-1.h2",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Grumblo"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(48, <JusticeCasesRowModel>{
            "index": 48,
            "npcIndex": 0,
            "text": new GameText("Can_u_make_today_a_holiday_so_school_is_no?"),
            "approveEffects": "c-3.h2",
            "rejectEffects": "_",
            "scaledCurrencies": "ch",
            "approveCheck": "no",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(49, <JusticeCasesRowModel>{
            "index": 49,
            "npcIndex": 10,
            "text": new GameText("Eat_me_eat_me_eat_me!"),
            "approveEffects": "h1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "h",
            "approveCheck": "no",
            "npc": new GameText("Chippy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(50, <JusticeCasesRowModel>{
            "index": 50,
            "npcIndex": 11,
            "text": new GameText("Can_you_make_it_legal_for_me_to_scare_people?_I'll_pay_you_handsomely,_but_I'll_keep_scaring_1_person_every_day,_FOooOooOREVER..."),
            "approveEffects": "c6",
            "rejectEffects": "h1",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Ghost"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "ScareLegal",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "ScareLegal",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(51, <JusticeCasesRowModel>{
            "index": 51,
            "npcIndex": 1,
            "text": new GameText("You_look_richer_than_the_guy_I_just_stole_from._Give_me_one_of_your_retirement_chests,_and_I'll_tell_all_the_other_Reanimated_Limbs_back_home_what_a_legend_you_are!"),
            "approveEffects": "r-1.h4",
            "rejectEffects": "h-1",
            "scaledCurrencies": "h",
            "approveCheck": "chestcheck",
            "npc": new GameText("Reainmated_Hand"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(52, <JusticeCasesRowModel>{
            "index": 52,
            "npcIndex": 5,
            "text": new GameText("Retirement_is_worth_considering,_trust_me_I'd_know!_I'll_give_you_1_retirement_chest,_but_it'll_cost_you_{_coins."),
            "approveEffects": "r1.c-3",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Retirement_Chester"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(53, <JusticeCasesRowModel>{
            "index": 53,
            "npcIndex": 2,
            "text": new GameText("Good_afternoon,_I_am_seeking_invesetment_in_my_new_Retirement_Hedgefund!_For_just_1_Retirement_Chest,_you_will_receive_royalties_of_2_coins_per_day_for_10_days!"),
            "approveEffects": "r-1",
            "rejectEffects": "h1",
            "scaledCurrencies": "_",
            "approveCheck": "chestcheck",
            "npc": new GameText("Head_Honcho_of_Big_Biz_LLC"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "RetireInvest",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RetireInvest",
                    "value": "10",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(54, <JusticeCasesRowModel>{
            "index": 54,
            "npcIndex": 9,
            "text": new GameText("Sup._Heads_you_the_man_and_get_2_mental_health,_Tails_you_crazy_and_lose_1_mental_health._You_wanna_flip_for_it?"),
            "approveEffects": "m2",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Cool_Bird"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "m",
                    "mark": undefined,
                    "value": "Math.max(-1,Math.round(m-3))",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(55, <JusticeCasesRowModel>{
            "index": 55,
            "npcIndex": 13,
            "text": new GameText("I'm_not_a_free_drink,_{_coin_please!_My_effects?_Well,_this_time_around_I_grant_the_consumer_some_sort_of_Chest_Magnetizer_effect,_lasts_for_3_days_I_reckon..."),
            "approveEffects": "c-1",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Fizarre_Drink"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "ChestMag",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "ChestMag",
                    "value": "3",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(56, <JusticeCasesRowModel>{
            "index": 56,
            "npcIndex": 13,
            "text": new GameText("I'm_not_a_free_drink,_{_coin_please!_My_effects?_Well,_this_time_'round_I_grant_the_consumer_a_LOT_of_pop!"),
            "approveEffects": "c-1.h1",
            "rejectEffects": "_",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Fizarre_Drink"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(57, <JusticeCasesRowModel>{
            "index": 57,
            "npcIndex": 13,
            "text": new GameText("I'm_not_a_free_drink,_{_coin_please!_My_effects?_Well,_this_time_'round_I_grant_the_consumer_2_dismissals,_but_I_am_known_in_the_state_of_Blunder_Hills_to_cause_mental_fatigue!"),
            "approveEffects": "c-1.d2.m-1",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Fizarre_Drink"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(58, <JusticeCasesRowModel>{
            "index": 58,
            "npcIndex": 13,
            "text": new GameText("I'm_not_a_free_drink,_{_coin_please!_My_effects?_Well,_this_time_'round_I_grant_the_consumer_a_strange_ability_to_never_ever_become_unpopular!_Like,_ever!"),
            "approveEffects": "c-1",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Fizarre_Drink"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "PermaPop",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(59, <JusticeCasesRowModel>{
            "index": 59,
            "npcIndex": 11,
            "text": new GameText("I'm_done_scaring_people..._I_thought_it_was_funny_for_a_while,_but_now_I_just_feel_bad._Can_you_reinstate_the_ban,_make_it_illegal_again?_I'll_pay_you!"),
            "approveEffects": "c4.h1",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Ghost"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "ScareLegal",
                        "held": false,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(60, <JusticeCasesRowModel>{
            "index": 60,
            "npcIndex": 13,
            "text": new GameText("I'm_not_a_free_drink,_{_coin_please!_My_effects?_Well,_this_time_I'm_just_a_normal_drink,_but_there's_a_1_in_4_chance_I'm_the_limited_edition_glass_all_the_internet_nerds_want_to_buy!"),
            "approveEffects": "c-1",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Fizarre_Drink"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.round(c+Math.abs(6*approve_c))",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "1/3",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(61, <JusticeCasesRowModel>{
            "index": 61,
            "npcIndex": 7,
            "text": new GameText("Ohohoho_I_have_heard_the_stories_about_you_judge!_Oh_yes_indeed!_Gulp_gulp_gulp,_say_no_more!_Shall_we_keep_this_a_secret_between_us?_Oh_how_I_do_LOVE_secrets!"),
            "approveEffects": "h2",
            "rejectEffects": "h-4",
            "scaledCurrencies": "h",
            "approveCheck": "no",
            "npc": new GameText("Esquire_Bored_Bean"),
            "appears": [
                {
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": 5,
                                    "at": 0,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": undefined,
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "ChestMag",
                            "held": false,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": ">=",
                            "value": 3,
                            "chance": undefined,
                            "mark": "DrinksHad",
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": "DrinksHad",
                            "held": true,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ],
            "redrawn": [
                []
            ],
            "changes": []
        }),
        new JusticeCasesRowBase(62, <JusticeCasesRowModel>{
            "index": 62,
            "npcIndex": 1,
            "text": new GameText("You_are_SO_dumb,_forcing_me_here_whenever_I_break_your_dumb_rules._Can_you_just_make_me_above_the_law?_I'll_share_part_what_I_steal_every_time_you_see_me,_I'll_even_share_the_blame!"),
            "approveEffects": "h-1",
            "rejectEffects": "h2",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Reainmated_Hand"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "HandLaw",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "HandLaw",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(63, <JusticeCasesRowModel>{
            "index": 63,
            "npcIndex": 3,
            "text": new GameText("Hey_buddy,_how's_the_grind_going?_Look,_I_got_{_coins_on_me,_and_you_can_have_them_all!!!_Only_thing_is,_for_3_days_you_won't_be_able_to_Approve_anything..."),
            "approveEffects": "c7",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Mister_Bribe"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "NoApprove",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "NoApprove",
                    "value": "3",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(64, <JusticeCasesRowModel>{
            "index": 64,
            "npcIndex": 5,
            "text": new GameText("Hey_buddy,_life_sure_is_a_gamble_sometimes!_I'll_give_you_2_retirement_chests,_but_if_you_have_less_coins_the_next_time_I_see_you_than_you_do_now,_you're_losing_a_mental_health!"),
            "approveEffects": "r2",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Retirement_Chester"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "HaveMoreCoinsOrLoseHP",
                    "value": "c",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(65, <JusticeCasesRowModel>{
            "index": 65,
            "npcIndex": 14,
            "text": new GameText("Hai!!!_You're_really_popular,_can_I_have_some_of_your_popularness?_I_give_coins_in_return_of_how_popular_you_make_me!"),
            "approveEffects": "_",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Rupie_Slug"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.ceil(c+.3*h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "Math.ceil(h-.2*h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(66, <JusticeCasesRowModel>{
            "index": 66,
            "npcIndex": 14,
            "text": new GameText("Heyy!!!_You're_really_rich,_can_I_have_some_of_your_riches?_I_tell_all_the_other_slugs_about_how_much_you_give_me!"),
            "approveEffects": "_",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Rupie_Slug"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "Math.ceil(h+Math.min(h/3,.3*c))",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.ceil(c-.2*c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(67, <JusticeCasesRowModel>{
            "index": 67,
            "npcIndex": 14,
            "text": new GameText("Hewwo!!!_I_think_I_dropped_{_coins_around_here_on_accident..._have_you_seen_them?"),
            "approveEffects": "c-3.h6",
            "rejectEffects": "c3.h-5",
            "scaledCurrencies": "ch",
            "approveCheck": "no",
            "npc": new GameText("Rupie_Slug"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(68, <JusticeCasesRowModel>{
            "index": 68,
            "npcIndex": 14,
            "text": new GameText("Hii!!!_You're_really_tough_looking,_can_you_give_me_a_dismissal?_I_give_you_good_health!"),
            "approveEffects": "d-1.m1",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "dismisscheck",
            "npc": new GameText("Rupie_Slug"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(69, <JusticeCasesRowModel>{
            "index": 69,
            "npcIndex": 14,
            "text": new GameText("Henlo!!!_You're_really_awesome!!_I_wanna_be_just_like_you!"),
            "approveEffects": "h2",
            "rejectEffects": "h-5",
            "scaledCurrencies": "p",
            "approveCheck": "no",
            "npc": new GameText("Rupie_Slug"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "RupieMagicz+1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(70, <JusticeCasesRowModel>{
            "index": 70,
            "npcIndex": 12,
            "text": new GameText("Me_like_coin._Me_collect_coin!_You_give_me_{_coin,_I_give_you_random_DOUBLE_gift!"),
            "approveEffects": "c-3.r2",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Grumblo"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(71, <JusticeCasesRowModel>{
            "index": 71,
            "npcIndex": 12,
            "text": new GameText("Me_like_coin._Me_collect_coin!_You_give_me_{_coin,_I_give_you_random_gift!"),
            "approveEffects": "c-1.d1",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Grumblo"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(72, <JusticeCasesRowModel>{
            "index": 72,
            "npcIndex": 2,
            "text": new GameText("You_aren't_looking_too_well_my_friend..._perhaps_you_would_like_some_life_insurance?_I'll_loan_you_some_mental_health,_but_the_next_time_I_see_you,_I'm_taking_it_all_back..._PLUS_interest..._"),
            "approveEffects": "m4",
            "rejectEffects": "h2",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Head_Honcho_of_Big_Biz_LLC"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": "m",
                        "op": ">",
                        "value": 1,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "lifeInsurance",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(73, <JusticeCasesRowModel>{
            "index": 73,
            "npcIndex": 5,
            "text": new GameText("Have_you_hit_the_lottery?_Are_you_looking_to_juice_up_your_retirement_fund_to_the_MAX?_Well_look_no_further,_for_just_{_coins,_I'll_give_you_2_retirement_chests!"),
            "approveEffects": "c-10.r2",
            "rejectEffects": "_",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Retirement_Chester"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(74, <JusticeCasesRowModel>{
            "index": 74,
            "npcIndex": 15,
            "text": new GameText("Uhm,_hello._I_was_wondering_if_you_could_set_an_example_for_the_kids_of_how_popularity_isn't_everything?_I_promise_the_next_time_I_see_you,_you'll_ironically_be_more_popular_than_ever_by_being_such_a_good_role_model!"),
            "approveEffects": "_",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Concerned_Poppy"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "popularityExample",
                    "value": "h",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(75, <JusticeCasesRowModel>{
            "index": 75,
            "npcIndex": 15,
            "text": new GameText("Um,_hey_there._I_was_thinking_maybe_you_had_{_coins_I_could_borrow?_I'll_get_Scripticus_to_pay_you_back_next_time_you_see_him,_and_I'll_even_add_a_little_extra_as_a_way_to_say_thanks!"),
            "approveEffects": "c-4.h5",
            "rejectEffects": "h-3",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Concerned_Poppy"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "PoppyLoan",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "PoppyLoan",
                    "value": "Math.abs(approve_c)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(76, <JusticeCasesRowModel>{
            "index": 76,
            "npcIndex": 15,
            "text": new GameText("Ummm,_greetings_your_honor._Would_you_have_any_interest_in_buying_my_dismissal_for_{_coins?_I_just_can't_bring_myself_to_say_no_to_anyone..."),
            "approveEffects": "c-6.d1",
            "rejectEffects": "h-2",
            "scaledCurrencies": "c",
            "approveCheck": "coincheck",
            "npc": new GameText("Concerned_Poppy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(77, <JusticeCasesRowModel>{
            "index": 77,
            "npcIndex": 15,
            "text": new GameText("Uh,_hello_there._Could_you_consider_maybe_telling_lava_to_lower_the_cost_of_Megafish?_I_just_think_it_would_be_nice_for_the_players_to_get_more_of_them_is_all..."),
            "approveEffects": "h2",
            "rejectEffects": "h-2",
            "scaledCurrencies": "h",
            "approveCheck": "no",
            "npc": new GameText("Concerned_Poppy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(78, <JusticeCasesRowModel>{
            "index": 78,
            "npcIndex": 15,
            "text": new GameText("Uhm,_hi._Could_you_spare_me_a_mental_health?_I'll_give_you_all_{_coins_I_have_to_my_name,_I_really_need_it..."),
            "approveEffects": "c10.m-1",
            "rejectEffects": "h-2",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Concerned_Poppy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(79, <JusticeCasesRowModel>{
            "index": 79,
            "npcIndex": 15,
            "text": new GameText("Hey_there_judge._I_just_wanted_to_tell_you_what_a_fantastic_job_you've_done,_and_how_much_we_appreciate_the_effort_you_put_into_your_decisions._It's_not_much,_but_I_collected_{_coins_from_everyone_who_wanted_to_express_their_thanks."),
            "approveEffects": "c3.h2",
            "rejectEffects": "h-40",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Concerned_Poppy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(80, <JusticeCasesRowModel>{
            "index": 80,
            "npcIndex": 16,
            "text": new GameText("Well_well_well_aren't_you_lucky!_It_is_I,_BILLIONAIRE_Chester!_Unlike_my_cousin,_I_care_not_for_retirement,_and_I_need_nothing_from_you!_In_fact,_would_you_be_interested_in_a_FREE_gift?_It's_a_juicy_one!"),
            "approveEffects": "_",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Billionaire_Chester"),
            "appears": [],
            "redrawn": [],
            "changes": [
                {
                    "stat": "r",
                    "mark": undefined,
                    "value": "Math.round(r+2)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.3",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "r",
                    "mark": undefined,
                    "value": "Math.round(r+3)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.3",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.9",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "d",
                    "mark": undefined,
                    "value": "Math.round(d+2)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.3",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.9",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": "0.5",
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.round(c+2)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.3",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.9",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        },
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": undefined,
                            "npc": undefined,
                            "all": undefined,
                            "not": [
                                {
                                    "every": undefined,
                                    "at": undefined,
                                    "stat": undefined,
                                    "op": undefined,
                                    "value": undefined,
                                    "chance": "0.5",
                                    "mark": undefined,
                                    "held": undefined,
                                    "heard": undefined,
                                    "case": undefined,
                                    "plus": undefined,
                                    "verdict": undefined,
                                    "npc": undefined,
                                    "all": undefined,
                                    "not": undefined
                                }
                            ]
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(81, <JusticeCasesRowModel>{
            "index": 81,
            "npcIndex": 0,
            "text": new GameText("'Musical_Theme_Plays'_OOH_OHH_TEH_ICE_CWEAM_TRUCK!_Can_I_has_{_coins_to_buy_a_red_ice_cream_pwease?"),
            "approveEffects": "c-1.h1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": 81,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": "!=",
                        "plus": "TimmyIceCream",
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimmyIceCream",
                    "value": "Math.round(TimmyIceCream+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(82, <JusticeCasesRowModel>{
            "index": 82,
            "npcIndex": 0,
            "text": new GameText("'Musical_Theme_Plays'_OOH_OHH_TEH_ICE_CWEAM_TRUCK_AGAIN!!!_Can_I_has_{_coins_to_buy_a_blue_ice_cream_supreme_pwease?"),
            "approveEffects": "c-1.h1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": 81,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": "!=",
                        "plus": "TimmyIceCream",
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimmyIceCream",
                    "value": "Math.round(TimmyIceCream+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(83, <JusticeCasesRowModel>{
            "index": 83,
            "npcIndex": 0,
            "text": new GameText("'Musical_Theme_Plays'_OOH_OHH_TEH_ICE_CWEAM_TRUCK_AGAIN_AGAIN!!!!_Can_I_has_{_coins_to_buy_a_yellow_ice_cream_mega_deluxe_pwease?"),
            "approveEffects": "c-2.h1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": 81,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": "!=",
                        "plus": "TimmyIceCream",
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimmyIceCream",
                    "value": "Math.round(TimmyIceCream+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(84, <JusticeCasesRowModel>{
            "index": 84,
            "npcIndex": 0,
            "text": new GameText("'Musical_Theme_Plays'_Nonono_I_cant_eat_more_I'm_full.._Thank_u_so_so_sooooo_much_for_those_ice_cweams,_they_were_yummy_for_real!_Can_I_give_u_a_hug_pwease_ur_da_best!"),
            "approveEffects": "m4",
            "rejectEffects": "h-999",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": 81,
                        "chance": undefined,
                        "mark": undefined,
                        "held": undefined,
                        "heard": undefined,
                        "case": "!=",
                        "plus": "TimmyIceCream",
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "TimmyIceCream",
                    "value": "Math.round(TimmyIceCream+1)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(85, <JusticeCasesRowModel>{
            "index": 85,
            "npcIndex": 2,
            "text": new GameText("Greetings,_are_you_interested_in_making_some_big_money?_I_have_a_client,_some_guy_in_a_grim_reaper_costume,_who_is_ready_to_give_you_{_coins!_All_you_have_to_do_is_sign_this_contract_saying_you'll_NEVER_dismiss_him."),
            "approveEffects": "c20",
            "rejectEffects": "h1",
            "scaledCurrencies": "c",
            "approveCheck": "no",
            "npc": new GameText("Head_Honcho_of_Big_Biz_LLC"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": undefined,
                        "value": undefined,
                        "chance": undefined,
                        "mark": "noDismissDeath",
                        "held": true,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "noDismissDeath",
                    "value": "1",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(86, <JusticeCasesRowModel>{
            "index": 86,
            "npcIndex": 14,
            "text": new GameText("Omg_hi_hi!_You_have_been_so_nice_to_me,_you're_an_inspiration!_I_will_let_you_touch_my_rupie,_it_has_magic_power_to_SWAP_your_Coins_and_Popularity!!!_You'll_also_get_a_mental_health,_because_magic!"),
            "approveEffects": "m1",
            "rejectEffects": "_",
            "scaledCurrencies": "_",
            "approveCheck": "no",
            "npc": new GameText("Rupie_Slug"),
            "appears": [],
            "redrawn": [
                [
                    {
                        "every": undefined,
                        "at": undefined,
                        "stat": undefined,
                        "op": "<",
                        "value": 3,
                        "chance": undefined,
                        "mark": "RupieMagicz",
                        "held": undefined,
                        "heard": undefined,
                        "case": undefined,
                        "plus": undefined,
                        "verdict": undefined,
                        "npc": undefined,
                        "all": undefined,
                        "not": undefined
                    }
                ]
            ],
            "changes": [
                {
                    "stat": undefined,
                    "mark": "RupieMagicz",
                    "value": "c",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "c",
                    "mark": undefined,
                    "value": "Math.ceil(h)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                },
                {
                    "stat": "h",
                    "mark": undefined,
                    "value": "Math.ceil(RupieMagicz)",
                    "when": [
                        {
                            "every": undefined,
                            "at": undefined,
                            "stat": undefined,
                            "op": undefined,
                            "value": undefined,
                            "chance": undefined,
                            "mark": undefined,
                            "held": undefined,
                            "heard": undefined,
                            "case": undefined,
                            "plus": undefined,
                            "verdict": 0,
                            "npc": undefined,
                            "all": undefined,
                            "not": undefined
                        }
                    ]
                }
            ]
        }),
        new JusticeCasesRowBase(87, <JusticeCasesRowModel>{
            "index": 87,
            "npcIndex": 12,
            "text": new GameText("Me_like_coin._Me_collect_coin!_You_give_me_{_coin,_I_give_you_random_DOUBLE_gift!"),
            "approveEffects": "c-3.h4",
            "rejectEffects": "_",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Grumblo"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(88, <JusticeCasesRowModel>{
            "index": 88,
            "npcIndex": 0,
            "text": new GameText("Can_I_has_fwee_stuff_pls?_Liiike_I_want_fwee_stuff!!!_I_think_you_should_giff_me_{_coins!_You_BETTER_not_say_no!!!"),
            "approveEffects": "c-2.h1",
            "rejectEffects": "h-5",
            "scaledCurrencies": "ch",
            "approveCheck": "coincheck",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        }),
        new JusticeCasesRowBase(89, <JusticeCasesRowModel>{
            "index": 89,
            "npcIndex": 0,
            "text": new GameText("your_a_big_poopy_head!_fr_fr_you_stink!!_daddy_told_me_all_about_how_MEAN_you_are_when_I_visited_him_in_jail_last_week!!!"),
            "approveEffects": "h-1",
            "rejectEffects": "h-1",
            "scaledCurrencies": "h",
            "approveCheck": "no",
            "npc": new GameText("Little_Timmy"),
            "appears": [],
            "redrawn": [],
            "changes": []
        })    
]
}
