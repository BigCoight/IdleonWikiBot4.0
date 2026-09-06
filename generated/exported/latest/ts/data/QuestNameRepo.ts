import { GameText } from '../model/gameText';
import { QuestNameModel } from '../model/questNameModel';

export class QuestNameBase { constructor(public index: number, public data: QuestNameModel) { } }



export const initQuestNameRepo = () => {
    return [    
        new QuestNameBase(0, <QuestNameModel>{
            "npc": "TP Pete",
            "dialogueIndex": 2,
            "internalName": "TP_Pete1",
            "reclaimable": false,
            "name": new GameText("Roll_of_Anger"),
            "difficulty": 4
        }),
        new QuestNameBase(1, <QuestNameModel>{
            "npc": "Town Marble",
            "dialogueIndex": 2,
            "internalName": "Town_Marble1",
            "reclaimable": false,
            "name": new GameText("Visualizing_the_Sculpture_Within..."),
            "difficulty": 3
        }),
        new QuestNameBase(2, <QuestNameModel>{
            "npc": "Obol Altar",
            "dialogueIndex": 1,
            "internalName": "Obol_Altar1",
            "reclaimable": false,
            "name": new GameText("Bad_Kitty,_get_off_that_altar!"),
            "difficulty": 6
        }),
        new QuestNameBase(3, <QuestNameModel>{
            "npc": "Woodsman",
            "dialogueIndex": 2,
            "internalName": "Woodsman1",
            "reclaimable": false,
            "name": new GameText("A_noob's_first_swing"),
            "difficulty": 1
        }),
        new QuestNameBase(4, <QuestNameModel>{
            "npc": "Woodsman",
            "dialogueIndex": 5,
            "internalName": "Woodsman2",
            "reclaimable": false,
            "name": new GameText("A_noob's_2nd_first_swing"),
            "difficulty": 2
        }),
        new QuestNameBase(5, <QuestNameModel>{
            "npc": "Woodsman",
            "dialogueIndex": 8,
            "internalName": "Woodsman3",
            "reclaimable": false,
            "name": new GameText("It's_Just_a_Plank,_Bro!"),
            "difficulty": 3
        }),
        new QuestNameBase(6, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 4,
            "internalName": "Scripticus1",
            "reclaimable": false,
            "name": new GameText("The_Journey_Begins!"),
            "difficulty": 1
        }),
        new QuestNameBase(7, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 6,
            "internalName": "Scripticus2",
            "reclaimable": true,
            "name": new GameText("Hardcore_Gamer_Status,_Here_I_Come!"),
            "difficulty": 2
        }),
        new QuestNameBase(8, <QuestNameModel>{
            "npc": "Krunk",
            "dialogueIndex": 1,
            "internalName": "Krunk1",
            "reclaimable": false,
            "name": new GameText("A_Plot_to_be_Perfect"),
            "difficulty": 2
        }),
        new QuestNameBase(9, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 3,
            "internalName": "Glumlee1",
            "reclaimable": false,
            "name": new GameText("Learning_to_Swing"),
            "difficulty": 1
        }),
        new QuestNameBase(10, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 5,
            "internalName": "Picnic_Stowaway1",
            "reclaimable": false,
            "name": new GameText("The_Hungry_Stowaway"),
            "difficulty": 2
        }),
        new QuestNameBase(11, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 9,
            "internalName": "Scripticus3",
            "reclaimable": false,
            "name": new GameText("Gear_Up,_Gamer!"),
            "difficulty": 1
        }),
        new QuestNameBase(12, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 13,
            "internalName": "Scripticus4",
            "reclaimable": false,
            "name": new GameText("Mr._Worldwide"),
            "difficulty": 3
        }),
        new QuestNameBase(13, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 6,
            "internalName": "Glumlee2",
            "reclaimable": false,
            "name": new GameText("Learning_to_Smelt"),
            "difficulty": 2
        }),
        new QuestNameBase(14, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 17,
            "internalName": "Scripticus5",
            "reclaimable": false,
            "name": new GameText("The_Choice_is_Yours!"),
            "difficulty": 1
        }),
        new QuestNameBase(15, <QuestNameModel>{
            "npc": "Hamish",
            "dialogueIndex": 2,
            "internalName": "Hamish1",
            "reclaimable": false,
            "name": new GameText("The_Hamazing_Plot_Twist"),
            "difficulty": 2
        }),
        new QuestNameBase(16, <QuestNameModel>{
            "npc": "Mr Pigibank",
            "dialogueIndex": 5,
            "internalName": "Mr_Pigibank1",
            "reclaimable": false,
            "name": new GameText("A_Pig_and_his_Stamps"),
            "difficulty": 2
        }),
        new QuestNameBase(17, <QuestNameModel>{
            "npc": "Secretkeeper",
            "dialogueIndex": 2,
            "internalName": "Secretkeeper1",
            "reclaimable": false,
            "name": new GameText("The_Few,_the_Proud"),
            "difficulty": 1
        }),
        new QuestNameBase(18, <QuestNameModel>{
            "npc": "Promotheus",
            "dialogueIndex": 2,
            "internalName": "Promotheus1",
            "reclaimable": false,
            "name": new GameText("I'm_Ready,_Promotion!"),
            "difficulty": 2
        }),
        new QuestNameBase(19, <QuestNameModel>{
            "npc": "Promotheus",
            "dialogueIndex": 10,
            "internalName": "Promotheus2",
            "reclaimable": true,
            "name": new GameText("Three_Right_Answers"),
            "difficulty": 1
        }),
        new QuestNameBase(20, <QuestNameModel>{
            "npc": "Bushlyte",
            "dialogueIndex": 1,
            "internalName": "Bushlyte1",
            "reclaimable": false,
            "name": new GameText("A_Peanut_for_your_Thoughts"),
            "difficulty": 1
        }),
        new QuestNameBase(21, <QuestNameModel>{
            "npc": "Bushlyte",
            "dialogueIndex": 4,
            "internalName": "Bushlyte2",
            "reclaimable": false,
            "name": new GameText("Honk_if_you_Love_Peanuts!"),
            "difficulty": 2
        }),
        new QuestNameBase(22, <QuestNameModel>{
            "npc": "Bushlyte",
            "dialogueIndex": 7,
            "internalName": "Bushlyte3",
            "reclaimable": false,
            "name": new GameText("A_Peanut_Saved_is_a_Peanut_not_Eaten!"),
            "difficulty": 3
        }),
        new QuestNameBase(23, <QuestNameModel>{
            "npc": "Rocklyte",
            "dialogueIndex": 2,
            "internalName": "Rocklyte1",
            "reclaimable": true,
            "name": new GameText("How_It's_Made,_Episode_7._The_Super_Peanut"),
            "difficulty": 3
        }),
        new QuestNameBase(24, <QuestNameModel>{
            "npc": "Rocklyte",
            "dialogueIndex": 5,
            "internalName": "Rocklyte2",
            "reclaimable": false,
            "name": new GameText("If_Life_Gives_you_Peanuts,_make_Shiny_Peanuts!"),
            "difficulty": 4
        }),
        new QuestNameBase(25, <QuestNameModel>{
            "npc": "Rocklyte",
            "dialogueIndex": 8,
            "internalName": "Rocklyte3",
            "reclaimable": true,
            "name": new GameText("Becoming_the_Best_Beginner"),
            "difficulty": 1
        }),
        new QuestNameBase(26, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 20,
            "internalName": "Scripticus6",
            "reclaimable": false,
            "name": new GameText("Certified_Swinger,_of_Pickaxes_of_course!"),
            "difficulty": 3
        }),
        new QuestNameBase(27, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 8,
            "internalName": "Picnic_Stowaway2",
            "reclaimable": false,
            "name": new GameText("Beating_Up_Frogs_for_some_Sauce"),
            "difficulty": 3
        }),
        new QuestNameBase(28, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 12,
            "internalName": "Picnic_Stowaway3",
            "reclaimable": false,
            "name": new GameText("Live-Action_Entertainment"),
            "difficulty": 3
        }),
        new QuestNameBase(29, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 23,
            "internalName": "Scripticus7",
            "reclaimable": false,
            "name": new GameText("The_Smithing_Grind"),
            "difficulty": 2
        }),
        new QuestNameBase(30, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 25,
            "internalName": "Scripticus8",
            "reclaimable": true,
            "name": new GameText("Warrior,_Archer_or_Mage?"),
            "difficulty": 4
        }),
        new QuestNameBase(31, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 9,
            "internalName": "Glumlee3",
            "reclaimable": true,
            "name": new GameText("Literally_Burning_your_Money"),
            "difficulty": 1
        }),
        new QuestNameBase(32, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 5,
            "internalName": "Stiltzcho1",
            "reclaimable": false,
            "name": new GameText("Outta_the_Way_Slimes"),
            "difficulty": 3
        }),
        new QuestNameBase(33, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 10,
            "internalName": "Stiltzcho2",
            "reclaimable": false,
            "name": new GameText("No_Stone_Unturned"),
            "difficulty": 3
        }),
        new QuestNameBase(34, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 16,
            "internalName": "Stiltzcho3",
            "reclaimable": true,
            "name": new GameText("Investigator_by_Day,_Prankster_by_Night"),
            "difficulty": 4
        }),
        new QuestNameBase(35, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 33,
            "internalName": "Scripticus9",
            "reclaimable": false,
            "name": new GameText("Stiltzcho,_the_Leaf_Scout"),
            "difficulty": 5
        }),
        new QuestNameBase(36, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 21,
            "internalName": "Picnic_Stowaway4",
            "reclaimable": false,
            "name": new GameText("The_Most_Important_Meal_of_the_Day"),
            "difficulty": 2
        }),
        new QuestNameBase(37, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 24,
            "internalName": "Picnic_Stowaway5",
            "reclaimable": false,
            "name": new GameText("Brunchin'_with_the_Blobs"),
            "difficulty": 3
        }),
        new QuestNameBase(38, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 27,
            "internalName": "Picnic_Stowaway6",
            "reclaimable": false,
            "name": new GameText("Luncheon_with_the_Inlaws"),
            "difficulty": 4
        }),
        new QuestNameBase(39, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 30,
            "internalName": "Picnic_Stowaway7",
            "reclaimable": false,
            "name": new GameText("Afternoon_Tea_in_a_Jiffy"),
            "difficulty": 4
        }),
        new QuestNameBase(40, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 33,
            "internalName": "Picnic_Stowaway8",
            "reclaimable": false,
            "name": new GameText("Early_Evening_Eating_Endeavor"),
            "difficulty": 5
        }),
        new QuestNameBase(41, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 37,
            "internalName": "Picnic_Stowaway9",
            "reclaimable": false,
            "name": new GameText("The_Last_Supper,_at_Least_for_Today!"),
            "difficulty": 5
        }),
        new QuestNameBase(42, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 40,
            "internalName": "Picnic_Stowaway10",
            "reclaimable": false,
            "name": new GameText("Don't_Desert_the_Dessert"),
            "difficulty": 5
        }),
        new QuestNameBase(43, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 44,
            "internalName": "Picnic_Stowaway11",
            "reclaimable": false,
            "name": new GameText("A_Midnight_Snack"),
            "difficulty": 6
        }),
        new QuestNameBase(44, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 47,
            "internalName": "Picnic_Stowaway12",
            "reclaimable": false,
            "name": new GameText("King_of_Food"),
            "difficulty": 8
        }),
        new QuestNameBase(45, <QuestNameModel>{
            "npc": "Tiki Chief",
            "dialogueIndex": 5,
            "internalName": "Tiki_Chief1",
            "reclaimable": false,
            "name": new GameText("Brochure_Building"),
            "difficulty": 3
        }),
        new QuestNameBase(46, <QuestNameModel>{
            "npc": "Tiki Chief",
            "dialogueIndex": 8,
            "internalName": "Tiki_Chief2",
            "reclaimable": false,
            "name": new GameText("Three_Strikes,_you're_Out!"),
            "difficulty": 3
        }),
        new QuestNameBase(47, <QuestNameModel>{
            "npc": "Tiki Chief",
            "dialogueIndex": 11,
            "internalName": "Tiki_Chief3",
            "reclaimable": false,
            "name": new GameText("Blame_it_on_the_Glublins"),
            "difficulty": 4
        }),
        new QuestNameBase(48, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 39,
            "internalName": "Scripticus10",
            "reclaimable": false,
            "name": new GameText("What_Lies_at_the_Heart_of_the_Forest"),
            "difficulty": 2
        }),
        new QuestNameBase(49, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 42,
            "internalName": "Scripticus11",
            "reclaimable": false,
            "name": new GameText("The_Bigger_they_are,_the_Bigger_they_Fall!"),
            "difficulty": 3
        }),
        new QuestNameBase(50, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 47,
            "internalName": "Scripticus12",
            "reclaimable": false,
            "name": new GameText("Champion_of_the_Grasslands"),
            "difficulty": 9
        }),
        new QuestNameBase(51, <QuestNameModel>{
            "npc": "Builder Bird",
            "dialogueIndex": 1,
            "internalName": "Builder_Bird1",
            "reclaimable": false,
            "name": new GameText("Restoring_Power_to_the_Portal"),
            "difficulty": 4
        }),
        new QuestNameBase(52, <QuestNameModel>{
            "npc": "Mutton",
            "dialogueIndex": 3,
            "internalName": "Mutton1",
            "reclaimable": false,
            "name": new GameText("Beatboxing_Starterpack"),
            "difficulty": 4
        }),
        new QuestNameBase(53, <QuestNameModel>{
            "npc": "Hamish",
            "dialogueIndex": 6,
            "internalName": "Hamish2",
            "reclaimable": false,
            "name": new GameText("Should_We_Tell_Him?"),
            "difficulty": 2
        }),
        new QuestNameBase(54, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 2,
            "internalName": "Funguy1",
            "reclaimable": false,
            "name": new GameText("Mushroom_Munchies"),
            "difficulty": 3
        }),
        new QuestNameBase(55, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 6,
            "internalName": "Funguy2",
            "reclaimable": false,
            "name": new GameText("Videogame_Highscores_are_COOL!"),
            "difficulty": 3
        }),
        new QuestNameBase(56, <QuestNameModel>{
            "npc": "Dog Bone",
            "dialogueIndex": 3,
            "internalName": "Dog_Bone1",
            "reclaimable": false,
            "name": new GameText("Why_he_Die???"),
            "difficulty": 2
        }),
        new QuestNameBase(57, <QuestNameModel>{
            "npc": "Speccius",
            "dialogueIndex": 1,
            "internalName": "Speccius1",
            "reclaimable": false,
            "name": new GameText("More_like_'Sleepius'_lmao"),
            "difficulty": 3
        }),
        new QuestNameBase(58, <QuestNameModel>{
            "npc": "Speccius",
            "dialogueIndex": 8,
            "internalName": "Speccius2",
            "reclaimable": false,
            "name": new GameText("Specialization_Station"),
            "difficulty": 1
        }),
        new QuestNameBase(59, <QuestNameModel>{
            "npc": "Whattso",
            "dialogueIndex": 1,
            "internalName": "Whattso1",
            "reclaimable": false,
            "name": new GameText("Mopey_Dick"),
            "difficulty": 1
        }),
        new QuestNameBase(60, <QuestNameModel>{
            "npc": "Whattso",
            "dialogueIndex": 4,
            "internalName": "Whattso2",
            "reclaimable": false,
            "name": new GameText("The_Whaley_Hard_Minigame"),
            "difficulty": 3
        }),
        new QuestNameBase(61, <QuestNameModel>{
            "npc": "Scubidew",
            "dialogueIndex": 2,
            "internalName": "Scubidew1",
            "reclaimable": false,
            "name": new GameText("Don't_Step_to_Me,_Bro!"),
            "difficulty": 2
        }),
        new QuestNameBase(62, <QuestNameModel>{
            "npc": "Fishpaste97",
            "dialogueIndex": 3,
            "internalName": "Fishpaste971",
            "reclaimable": false,
            "name": new GameText("'Accidental'_Exploit"),
            "difficulty": 3
        }),
        new QuestNameBase(63, <QuestNameModel>{
            "npc": "Postboy Pablob",
            "dialogueIndex": 2,
            "internalName": "Postboy_Pablob1",
            "reclaimable": false,
            "name": new GameText("Signed,_Sealed_and_Lost_in_the_Post"),
            "difficulty": 6
        }),
        new QuestNameBase(64, <QuestNameModel>{
            "npc": "TP Pete",
            "dialogueIndex": 5,
            "internalName": "TP_Pete2",
            "reclaimable": false,
            "name": new GameText("The_Rats_are_to_Blame!"),
            "difficulty": 3
        }),
        new QuestNameBase(65, <QuestNameModel>{
            "npc": "TP Pete",
            "dialogueIndex": 10,
            "internalName": "TP_Pete3",
            "reclaimable": false,
            "name": new GameText("Fired_for_BS_Reasons!"),
            "difficulty": 5
        }),
        new QuestNameBase(66, <QuestNameModel>{
            "npc": "Sprout",
            "dialogueIndex": 3,
            "internalName": "Sprout1",
            "reclaimable": false,
            "name": new GameText("Sticks_and_Stone_Something_Something_Bones..."),
            "difficulty": 5
        }),
        new QuestNameBase(67, <QuestNameModel>{
            "npc": "Sprout",
            "dialogueIndex": 6,
            "internalName": "Sprout2",
            "reclaimable": false,
            "name": new GameText("Justice_Wears_No_Clothes"),
            "difficulty": 4
        }),
        new QuestNameBase(68, <QuestNameModel>{
            "npc": "Sprout",
            "dialogueIndex": 9,
            "internalName": "Sprout3",
            "reclaimable": false,
            "name": new GameText("Shoe_Shopping_with_Sprout"),
            "difficulty": 3
        }),
        new QuestNameBase(69, <QuestNameModel>{
            "npc": "Sprout",
            "dialogueIndex": 12,
            "internalName": "Sprout4",
            "reclaimable": false,
            "name": new GameText("Frisbee_Fanatic"),
            "difficulty": 7
        }),
        new QuestNameBase(70, <QuestNameModel>{
            "npc": "Krunk",
            "dialogueIndex": 4,
            "internalName": "Krunk2",
            "reclaimable": false,
            "name": new GameText("The_Scientific_Method,_According_to_a_Rock"),
            "difficulty": 4
        }),
        new QuestNameBase(71, <QuestNameModel>{
            "npc": "Krunk",
            "dialogueIndex": 8,
            "internalName": "Krunk3",
            "reclaimable": false,
            "name": new GameText("King_of_the_Cavern"),
            "difficulty": 5
        }),
        new QuestNameBase(72, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 17,
            "internalName": "Glumlee4",
            "reclaimable": false,
            "name": new GameText("The_Impossible_Task"),
            "difficulty": 7
        }),
        new QuestNameBase(73, <QuestNameModel>{
            "npc": "Desert Davey",
            "dialogueIndex": 1,
            "internalName": "Desert_Davey1",
            "reclaimable": false,
            "name": new GameText("More_Tasks_Pls"),
            "difficulty": 1
        }),
        new QuestNameBase(74, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 1,
            "internalName": "Cowbo_Jones1",
            "reclaimable": false,
            "name": new GameText("The_Grind_Begins...?"),
            "difficulty": 1
        }),
        new QuestNameBase(75, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 4,
            "internalName": "Cowbo_Jones2",
            "reclaimable": false,
            "name": new GameText("The_Hatless_Howerhouse!"),
            "difficulty": 3
        }),
        new QuestNameBase(76, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 7,
            "internalName": "Cowbo_Jones3",
            "reclaimable": false,
            "name": new GameText("No_Country_for_One_Character"),
            "difficulty": 4
        }),
        new QuestNameBase(77, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 12,
            "internalName": "Cowbo_Jones4",
            "reclaimable": false,
            "name": new GameText("Say_Goodbye_to_your_Dubloon!"),
            "difficulty": 2
        }),
        new QuestNameBase(78, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 19,
            "internalName": "Cowbo_Jones5",
            "reclaimable": false,
            "name": new GameText("Alchemial_Apprentice"),
            "difficulty": 3
        }),
        new QuestNameBase(79, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 22,
            "internalName": "Cowbo_Jones6",
            "reclaimable": false,
            "name": new GameText("Three_Vials?_Those_are_Rookie_Numbers!"),
            "difficulty": 2
        }),
        new QuestNameBase(80, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 24,
            "internalName": "Cowbo_Jones7",
            "reclaimable": false,
            "name": new GameText("The_Notorious_B.O.B"),
            "difficulty": 4
        }),
        new QuestNameBase(81, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 27,
            "internalName": "Cowbo_Jones8",
            "reclaimable": false,
            "name": new GameText("Bake_Him_Away,_Toys"),
            "difficulty": 5
        }),
        new QuestNameBase(82, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 33,
            "internalName": "Cowbo_Jones9",
            "reclaimable": false,
            "name": new GameText("A_Hat_in_Crime"),
            "difficulty": 4
        }),
        new QuestNameBase(83, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 38,
            "internalName": "Cowbo_Jones10",
            "reclaimable": false,
            "name": new GameText("Commence_Criminal_Crimes!"),
            "difficulty": 6
        }),
        new QuestNameBase(84, <QuestNameModel>{
            "npc": "Loominadi",
            "dialogueIndex": 3,
            "internalName": "Loominadi1",
            "reclaimable": false,
            "name": new GameText("Rhyming_is_Key!"),
            "difficulty": 4
        }),
        new QuestNameBase(85, <QuestNameModel>{
            "npc": "Loominadi",
            "dialogueIndex": 6,
            "internalName": "Loominadi2",
            "reclaimable": false,
            "name": new GameText("Uh,_Something_About_Vials?"),
            "difficulty": 5
        }),
        new QuestNameBase(86, <QuestNameModel>{
            "npc": "Loominadi",
            "dialogueIndex": 10,
            "internalName": "Loominadi3",
            "reclaimable": false,
            "name": new GameText("Journey_to_the_Center_of_the_Blundermines"),
            "difficulty": 5
        }),
        new QuestNameBase(87, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 4,
            "internalName": "Goldric1",
            "reclaimable": false,
            "name": new GameText("Trickle_Down_Economics"),
            "difficulty": 2
        }),
        new QuestNameBase(88, <QuestNameModel>{
            "npc": "Djonnut",
            "dialogueIndex": 2,
            "internalName": "Djonnut1",
            "reclaimable": false,
            "name": new GameText("Genie_Dieting"),
            "difficulty": 4
        }),
        new QuestNameBase(89, <QuestNameModel>{
            "npc": "Bandit Bob",
            "dialogueIndex": 7,
            "internalName": "Bandit_Bob1",
            "reclaimable": false,
            "name": new GameText("Bullets_for_Bandit_Bob!"),
            "difficulty": 3
        }),
        new QuestNameBase(90, <QuestNameModel>{
            "npc": "Bandit Bob",
            "dialogueIndex": 10,
            "internalName": "Bandit_Bob2",
            "reclaimable": false,
            "name": new GameText("Bob's_Brand_New_Bandana"),
            "difficulty": 2
        }),
        new QuestNameBase(91, <QuestNameModel>{
            "npc": "Bandit Bob",
            "dialogueIndex": 14,
            "internalName": "Bandit_Bob3",
            "reclaimable": true,
            "name": new GameText("Bringing_Bob's_Boxes"),
            "difficulty": 3
        }),
        new QuestNameBase(92, <QuestNameModel>{
            "npc": "Hamish",
            "dialogueIndex": 10,
            "internalName": "Hamish3",
            "reclaimable": false,
            "name": new GameText("Slime_for_Storage"),
            "difficulty": 4
        }),
        new QuestNameBase(93, <QuestNameModel>{
            "npc": "Promotheus",
            "dialogueIndex": 17,
            "internalName": "Promotheus3",
            "reclaimable": false,
            "name": new GameText("Slovakian_Scare"),
            "difficulty": 5
        }),
        new QuestNameBase(94, <QuestNameModel>{
            "npc": "Promotheus",
            "dialogueIndex": 20,
            "internalName": "Promotheus4",
            "reclaimable": true,
            "name": new GameText("The_Witcher,_but_not_Really"),
            "difficulty": 5
        }),
        new QuestNameBase(95, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 9,
            "internalName": "Funguy3",
            "reclaimable": false,
            "name": new GameText("Partycrastination"),
            "difficulty": 6
        }),
        new QuestNameBase(96, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 12,
            "internalName": "Funguy4",
            "reclaimable": false,
            "name": new GameText("Party_Crashin'"),
            "difficulty": 4
        }),
        new QuestNameBase(97, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 14,
            "internalName": "Funguy5",
            "reclaimable": false,
            "name": new GameText("Wicked_Party_Cleanup"),
            "difficulty": 5
        }),
        new QuestNameBase(98, <QuestNameModel>{
            "npc": "Tiki Chief",
            "dialogueIndex": 14,
            "internalName": "Tiki_Chief4",
            "reclaimable": false,
            "name": new GameText("Hotel?_Tikivago._Sorry,_couldn't_Help_It!"),
            "difficulty": 4
        }),
        new QuestNameBase(99, <QuestNameModel>{
            "npc": "Papua Piggea",
            "dialogueIndex": 7,
            "internalName": "Papua_Piggea2",
            "reclaimable": false,
            "name": new GameText("Crystal_Crime_Stopper"),
            "difficulty": 4
        }),
        new QuestNameBase(100, <QuestNameModel>{
            "npc": "Papua Piggea",
            "dialogueIndex": 10,
            "internalName": "Papua_Piggea3",
            "reclaimable": false,
            "name": new GameText("Stamp_Collecting"),
            "difficulty": 6
        }),
        new QuestNameBase(101, <QuestNameModel>{
            "npc": "Papua Piggea",
            "dialogueIndex": 13,
            "internalName": "Papua_Piggea4",
            "reclaimable": false,
            "name": new GameText("This_Little_Piggy_Felt_Remorse"),
            "difficulty": 5
        }),
        new QuestNameBase(102, <QuestNameModel>{
            "npc": "Mutton",
            "dialogueIndex": 6,
            "internalName": "Mutton2",
            "reclaimable": false,
            "name": new GameText("Clout_Chasin'"),
            "difficulty": 3
        }),
        new QuestNameBase(103, <QuestNameModel>{
            "npc": "Mutton",
            "dialogueIndex": 9,
            "internalName": "Mutton3",
            "reclaimable": false,
            "name": new GameText("Cross_Platform_Promotion"),
            "difficulty": 5
        }),
        new QuestNameBase(104, <QuestNameModel>{
            "npc": "Mutton",
            "dialogueIndex": 12,
            "internalName": "Mutton4",
            "reclaimable": false,
            "name": new GameText("7_Figure_Followers"),
            "difficulty": 8
        }),
        new QuestNameBase(105, <QuestNameModel>{
            "npc": "Papua Piggea",
            "dialogueIndex": 3,
            "internalName": "Papua_Piggea1",
            "reclaimable": false,
            "name": new GameText("Oinko_Boinko"),
            "difficulty": 3
        }),
        new QuestNameBase(106, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 8,
            "internalName": "Goldric2",
            "reclaimable": false,
            "name": new GameText("Hoopsies"),
            "difficulty": 2
        }),
        new QuestNameBase(107, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 11,
            "internalName": "Goldric3",
            "reclaimable": false,
            "name": new GameText("Only_Winners_have_Portraits"),
            "difficulty": 3
        }),
        new QuestNameBase(108, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 14,
            "internalName": "Goldric4",
            "reclaimable": false,
            "name": new GameText("Criminal_Code_of_Conduct"),
            "difficulty": 5
        }),
        new QuestNameBase(109, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 17,
            "internalName": "Goldric5",
            "reclaimable": true,
            "name": new GameText("Dress_to_Impress"),
            "difficulty": 4
        }),
        new QuestNameBase(110, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 44,
            "internalName": "Cowbo_Jones11",
            "reclaimable": false,
            "name": new GameText("The_Worst_Trade_Deal_in_History"),
            "difficulty": 3
        }),
        new QuestNameBase(111, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 47,
            "internalName": "Cowbo_Jones12",
            "reclaimable": false,
            "name": new GameText("Children?_What'd_they_ever_do_for_Me..."),
            "difficulty": 4
        }),
        new QuestNameBase(112, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 50,
            "internalName": "Cowbo_Jones13",
            "reclaimable": false,
            "name": new GameText("Oh_No,_not_the_Elderly!"),
            "difficulty": 6
        }),
        new QuestNameBase(113, <QuestNameModel>{
            "npc": "Carpetiem",
            "dialogueIndex": 5,
            "internalName": "Carpetiem1",
            "reclaimable": false,
            "name": new GameText("Darn_Lazy_Gamers!"),
            "difficulty": 3
        }),
        new QuestNameBase(114, <QuestNameModel>{
            "npc": "Carpetiem",
            "dialogueIndex": 9,
            "internalName": "Carpetiem2",
            "reclaimable": false,
            "name": new GameText("Old_Timey_Craftin'"),
            "difficulty": 4
        }),
        new QuestNameBase(115, <QuestNameModel>{
            "npc": "Carpetiem",
            "dialogueIndex": 13,
            "internalName": "Carpetiem3",
            "reclaimable": false,
            "name": new GameText("Be_like_Buster!"),
            "difficulty": 3
        }),
        new QuestNameBase(116, <QuestNameModel>{
            "npc": "Typhoon",
            "dialogueIndex": 2,
            "internalName": "Typhoon1",
            "reclaimable": false,
            "name": new GameText("Surprise_Attack!"),
            "difficulty": 2
        }),
        new QuestNameBase(117, <QuestNameModel>{
            "npc": "Scubidew",
            "dialogueIndex": 5,
            "internalName": "Scubidew2",
            "reclaimable": false,
            "name": new GameText("Uncovering_the_Deep_Sea_State!!!"),
            "difficulty": 3
        }),
        new QuestNameBase(118, <QuestNameModel>{
            "npc": "Desert Davey",
            "dialogueIndex": 4,
            "internalName": "Desert_Davey2",
            "reclaimable": false,
            "name": new GameText("U_Cool?"),
            "difficulty": 4
        }),
        new QuestNameBase(119, <QuestNameModel>{
            "npc": "Giftmas Blobulyte",
            "dialogueIndex": 4,
            "internalName": "Giftmas_Blobulyte1",
            "reclaimable": false,
            "name": new GameText("Boo,_Headshot!"),
            "difficulty": 2
        }),
        new QuestNameBase(120, <QuestNameModel>{
            "npc": "Giftmas Blobulyte",
            "dialogueIndex": 7,
            "internalName": "Giftmas_Blobulyte2",
            "reclaimable": false,
            "name": new GameText("You_Shouldn't_Have!_No,_really."),
            "difficulty": 2
        }),
        new QuestNameBase(121, <QuestNameModel>{
            "npc": "Meel",
            "dialogueIndex": 3,
            "internalName": "Meel1",
            "reclaimable": false,
            "name": new GameText("Spooky_Scary_Skelepoops"),
            "difficulty": 3
        }),
        new QuestNameBase(122, <QuestNameModel>{
            "npc": "Meel",
            "dialogueIndex": 6,
            "internalName": "Meel2",
            "reclaimable": false,
            "name": new GameText("Waitin'_for_the_Cards_to_Drop"),
            "difficulty": 7
        }),
        new QuestNameBase(123, <QuestNameModel>{
            "npc": "Wellington",
            "dialogueIndex": 3,
            "internalName": "Wellington1",
            "reclaimable": false,
            "name": new GameText("Platforms_in_Disguise,_Platsformers!"),
            "difficulty": 4
        }),
        new QuestNameBase(124, <QuestNameModel>{
            "npc": "Wellington",
            "dialogueIndex": 6,
            "internalName": "Wellington2",
            "reclaimable": false,
            "name": new GameText("Findin'_Fingerprints"),
            "difficulty": 4
        }),
        new QuestNameBase(125, <QuestNameModel>{
            "npc": "Wellington",
            "dialogueIndex": 10,
            "internalName": "Wellington3",
            "reclaimable": false,
            "name": new GameText("You_Can't_Run,_but_you_Can_Hide"),
            "difficulty": 1
        }),
        new QuestNameBase(126, <QuestNameModel>{
            "npc": "XxX Cattleprod XxX",
            "dialogueIndex": 3,
            "internalName": "XxX_Cattleprod_XxX1",
            "reclaimable": false,
            "name": new GameText("Peak_Gaming"),
            "difficulty": 3
        }),
        new QuestNameBase(127, <QuestNameModel>{
            "npc": "XxX Cattleprod XxX",
            "dialogueIndex": 6,
            "internalName": "XxX_Cattleprod_XxX2",
            "reclaimable": false,
            "name": new GameText("Wait_No,_I_meant_Pathetic_Gaming"),
            "difficulty": 5
        }),
        new QuestNameBase(128, <QuestNameModel>{
            "npc": "XxX Cattleprod XxX",
            "dialogueIndex": 11,
            "internalName": "XxX_Cattleprod_XxX3",
            "reclaimable": false,
            "name": new GameText("Ok,_NOW_it's_Peak_Gaming!"),
            "difficulty": 5
        }),
        new QuestNameBase(129, <QuestNameModel>{
            "npc": "Djonnut",
            "dialogueIndex": 5,
            "internalName": "Djonnut2",
            "reclaimable": false,
            "name": new GameText("I'm_Blue_Dabadedada"),
            "difficulty": 4
        }),
        new QuestNameBase(130, <QuestNameModel>{
            "npc": "Snake Jar",
            "dialogueIndex": 3,
            "internalName": "Snake_Jar1",
            "reclaimable": false,
            "name": new GameText("Lookin'_Like_a_Snack"),
            "difficulty": 3
        }),
        new QuestNameBase(131, <QuestNameModel>{
            "npc": "Snake Jar",
            "dialogueIndex": 6,
            "internalName": "Snake_Jar2",
            "reclaimable": false,
            "name": new GameText("Red_Stuff_Bad!"),
            "difficulty": 3
        }),
        new QuestNameBase(132, <QuestNameModel>{
            "npc": "Snake Jar",
            "dialogueIndex": 9,
            "internalName": "Snake_Jar3",
            "reclaimable": false,
            "name": new GameText("PSA._You_Are_Being_Eaten!"),
            "difficulty": 4
        }),
        new QuestNameBase(133, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 52,
            "internalName": "Scripticus13",
            "reclaimable": false,
            "name": new GameText("Can't_somebody_else_do_it?"),
            "difficulty": 2
        }),
        new QuestNameBase(134, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 2,
            "internalName": "Centurion1",
            "reclaimable": false,
            "name": new GameText("Down_The_Mimic_Hole!"),
            "difficulty": 3
        }),
        new QuestNameBase(135, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 7,
            "internalName": "Centurion2",
            "reclaimable": false,
            "name": new GameText("Which_one_of_yous_is_the_Mafia?"),
            "difficulty": 3
        }),
        new QuestNameBase(136, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 11,
            "internalName": "Centurion3",
            "reclaimable": false,
            "name": new GameText("High_Scorer"),
            "difficulty": 4
        }),
        new QuestNameBase(137, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 15,
            "internalName": "Centurion4",
            "reclaimable": false,
            "name": new GameText("Colosseum_Champ!"),
            "difficulty": 5
        }),
        new QuestNameBase(138, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 19,
            "internalName": "Centurion5",
            "reclaimable": false,
            "name": new GameText("Colosseum_GDQ"),
            "difficulty": 6
        }),
        new QuestNameBase(139, <QuestNameModel>{
            "npc": "Telescope",
            "dialogueIndex": 4,
            "internalName": "Telescope1",
            "reclaimable": false,
            "name": new GameText("I'm_Seeing_Stars!"),
            "difficulty": 2
        }),
        new QuestNameBase(140, <QuestNameModel>{
            "npc": "Loveulyte",
            "dialogueIndex": 2,
            "internalName": "Loveulyte1",
            "reclaimable": false,
            "name": new GameText("Heart_Hogger"),
            "difficulty": 2
        }),
        new QuestNameBase(141, <QuestNameModel>{
            "npc": "Loveulyte",
            "dialogueIndex": 5,
            "internalName": "Loveulyte2",
            "reclaimable": false,
            "name": new GameText("Heartbreaker"),
            "difficulty": 4
        }),
        new QuestNameBase(142, <QuestNameModel>{
            "npc": "Constructor Crow",
            "dialogueIndex": 2,
            "internalName": "Constructor_Crow1",
            "reclaimable": false,
            "name": new GameText("Restoring_Power_to_another_Portal"),
            "difficulty": 7
        }),
        new QuestNameBase(143, <QuestNameModel>{
            "npc": "Iceland Irwin",
            "dialogueIndex": 2,
            "internalName": "Iceland_Irwin1",
            "reclaimable": false,
            "name": new GameText("Crikey,_it's_cold_out!"),
            "difficulty": 4
        }),
        new QuestNameBase(144, <QuestNameModel>{
            "npc": "Woodsman",
            "dialogueIndex": 12,
            "internalName": "Woodsman4",
            "reclaimable": false,
            "name": new GameText("Exotic_Pranks..._I_mean_Logs!"),
            "difficulty": 5
        }),
        new QuestNameBase(145, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 24,
            "internalName": "Glumlee5",
            "reclaimable": false,
            "name": new GameText("He's_Havin'_a_Bad_Day"),
            "difficulty": 2
        }),
        new QuestNameBase(146, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 23,
            "internalName": "Stiltzcho4",
            "reclaimable": false,
            "name": new GameText("Time_Crime_Episode_1"),
            "difficulty": 2
        }),
        new QuestNameBase(147, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 26,
            "internalName": "Stiltzcho5",
            "reclaimable": false,
            "name": new GameText("Time_Crime_Episode_2"),
            "difficulty": 2
        }),
        new QuestNameBase(148, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 29,
            "internalName": "Stiltzcho6",
            "reclaimable": false,
            "name": new GameText("Time_Crime_Season_Finale"),
            "difficulty": 3
        }),
        new QuestNameBase(149, <QuestNameModel>{
            "npc": "Dazey",
            "dialogueIndex": 3,
            "internalName": "Dazey1",
            "reclaimable": false,
            "name": new GameText("Dressing_like_a_Dork"),
            "difficulty": 5
        }),
        new QuestNameBase(150, <QuestNameModel>{
            "npc": "Dazey",
            "dialogueIndex": 9,
            "internalName": "Dazey2",
            "reclaimable": false,
            "name": new GameText("Literally_Physics"),
            "difficulty": 4
        }),
        new QuestNameBase(151, <QuestNameModel>{
            "npc": "Dog Bone",
            "dialogueIndex": 14,
            "internalName": "Dog_Bone2",
            "reclaimable": false,
            "name": new GameText("Bow_Wow_going_Dow..n!"),
            "difficulty": 3
        }),
        new QuestNameBase(152, <QuestNameModel>{
            "npc": "Egggulyte",
            "dialogueIndex": 3,
            "internalName": "Egggulyte1",
            "reclaimable": false,
            "name": new GameText("Egg_Shaped_Lootboxes!"),
            "difficulty": 2
        }),
        new QuestNameBase(153, <QuestNameModel>{
            "npc": "Egggulyte",
            "dialogueIndex": 7,
            "internalName": "Egggulyte2",
            "reclaimable": false,
            "name": new GameText("I've_Got_a_Golden_Tickegg!"),
            "difficulty": 4
        }),
        new QuestNameBase(154, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 3,
            "internalName": "Lord_of_the_Hunt1",
            "reclaimable": false,
            "name": new GameText("Pelt_for_the_Pelt_God"),
            "difficulty": 2
        }),
        new QuestNameBase(155, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 7,
            "internalName": "Lord_of_the_Hunt2",
            "reclaimable": false,
            "name": new GameText("Frogecoin_to_the_MOON!"),
            "difficulty": 2
        }),
        new QuestNameBase(156, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 10,
            "internalName": "Lord_of_the_Hunt3",
            "reclaimable": false,
            "name": new GameText("Yet_another_Cartoon_Reference"),
            "difficulty": 3
        }),
        new QuestNameBase(157, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 13,
            "internalName": "Lord_of_the_Hunt4",
            "reclaimable": false,
            "name": new GameText("Small_Stingers,_Big_Owie"),
            "difficulty": 4
        }),
        new QuestNameBase(158, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 16,
            "internalName": "Lord_of_the_Hunt5",
            "reclaimable": false,
            "name": new GameText("The_Mouse_n_the_Molerat"),
            "difficulty": 4
        }),
        new QuestNameBase(159, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 19,
            "internalName": "Lord_of_the_Hunt6",
            "reclaimable": false,
            "name": new GameText("Happy_Tree_Friend"),
            "difficulty": 5
        }),
        new QuestNameBase(160, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 22,
            "internalName": "Lord_of_the_Hunt7",
            "reclaimable": false,
            "name": new GameText("Noot_Noot!"),
            "difficulty": 6
        }),
        new QuestNameBase(161, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 25,
            "internalName": "Lord_of_the_Hunt8",
            "reclaimable": false,
            "name": new GameText("Bunny_you_Should_Say_That!"),
            "difficulty": 7
        }),
        new QuestNameBase(162, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 28,
            "internalName": "Lord_of_the_Hunt9",
            "reclaimable": false,
            "name": new GameText("Rollin'_Thunder!"),
            "difficulty": 7
        }),
        new QuestNameBase(163, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 31,
            "internalName": "Lord_of_the_Hunt10",
            "reclaimable": false,
            "name": new GameText("Untitled_Quest"),
            "difficulty": 7
        }),
        new QuestNameBase(164, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 35,
            "internalName": "Lord_of_the_Hunt11",
            "reclaimable": false,
            "name": new GameText("To_Trap_or_not_to_Trap"),
            "difficulty": 7
        }),
        new QuestNameBase(165, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 3,
            "internalName": "Hoggindaz1",
            "reclaimable": false,
            "name": new GameText("Turn_ON_for_what???"),
            "difficulty": 1
        }),
        new QuestNameBase(166, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 7,
            "internalName": "Hoggindaz2",
            "reclaimable": false,
            "name": new GameText("Trapping_with_the_Lord"),
            "difficulty": 4
        }),
        new QuestNameBase(167, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 10,
            "internalName": "Hoggindaz3",
            "reclaimable": false,
            "name": new GameText("Constructing_a_Tower"),
            "difficulty": 3
        }),
        new QuestNameBase(168, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 15,
            "internalName": "Hoggindaz4",
            "reclaimable": false,
            "name": new GameText("Monke_Tower_Time!"),
            "difficulty": 2
        }),
        new QuestNameBase(169, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 19,
            "internalName": "Hoggindaz5",
            "reclaimable": false,
            "name": new GameText("Taking_Samples"),
            "difficulty": 1
        }),
        new QuestNameBase(170, <QuestNameModel>{
            "npc": "Lonely Hunter",
            "dialogueIndex": 2,
            "internalName": "Lonely_Hunter1",
            "reclaimable": false,
            "name": new GameText("Leaf_Him_Alone!"),
            "difficulty": 3
        }),
        new QuestNameBase(171, <QuestNameModel>{
            "npc": "Lonely Hunter",
            "dialogueIndex": 5,
            "internalName": "Lonely_Hunter2",
            "reclaimable": false,
            "name": new GameText("Skeleton?_Skelegone!"),
            "difficulty": 4
        }),
        new QuestNameBase(172, <QuestNameModel>{
            "npc": "Snouts",
            "dialogueIndex": 5,
            "internalName": "Snouts1",
            "reclaimable": false,
            "name": new GameText("A_Salty_Fall"),
            "difficulty": 4
        }),
        new QuestNameBase(173, <QuestNameModel>{
            "npc": "Snouts",
            "dialogueIndex": 8,
            "internalName": "Snouts2",
            "reclaimable": false,
            "name": new GameText("Gravity_VS_Salt"),
            "difficulty": 5
        }),
        new QuestNameBase(174, <QuestNameModel>{
            "npc": "Snouts",
            "dialogueIndex": 12,
            "internalName": "Snouts3",
            "reclaimable": false,
            "name": new GameText("Big_Ol_Chonker"),
            "difficulty": 5
        }),
        new QuestNameBase(175, <QuestNameModel>{
            "npc": "Carpetiem",
            "dialogueIndex": 17,
            "internalName": "Carpetiem4",
            "reclaimable": false,
            "name": new GameText("Helping_100_times_over"),
            "difficulty": 2
        }),
        new QuestNameBase(176, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 54,
            "internalName": "Cowbo_Jones14",
            "reclaimable": false,
            "name": new GameText("Tomb_Raid"),
            "difficulty": 5
        }),
        new QuestNameBase(177, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 59,
            "internalName": "Cowbo_Jones15",
            "reclaimable": false,
            "name": new GameText("The_New_Sheriff"),
            "difficulty": 9
        }),
        new QuestNameBase(178, <QuestNameModel>{
            "npc": "Bandit Bob",
            "dialogueIndex": 19,
            "internalName": "Bandit_Bob4",
            "reclaimable": false,
            "name": new GameText("The_Desert_Dungeon_Prequest"),
            "difficulty": 2
        }),
        new QuestNameBase(179, <QuestNameModel>{
            "npc": "Snake Jar",
            "dialogueIndex": 16,
            "internalName": "Snake_Jar4",
            "reclaimable": false,
            "name": new GameText("A_Noob,_served_Medium_Rare!"),
            "difficulty": 2
        }),
        new QuestNameBase(180, <QuestNameModel>{
            "npc": "Whattso",
            "dialogueIndex": 7,
            "internalName": "Whattso3",
            "reclaimable": false,
            "name": new GameText("Bobbin'_Bobbers"),
            "difficulty": 4
        }),
        new QuestNameBase(181, <QuestNameModel>{
            "npc": "Whattso",
            "dialogueIndex": 10,
            "internalName": "Whattso4",
            "reclaimable": false,
            "name": new GameText("The_Biggest_Fish_in_the_Sea...?"),
            "difficulty": 6
        }),
        new QuestNameBase(182, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 24,
            "internalName": "Goldric6",
            "reclaimable": false,
            "name": new GameText("Dont_lay_a_finger_on_my_Sheepies!!!"),
            "difficulty": 4
        }),
        new QuestNameBase(183, <QuestNameModel>{
            "npc": "Loominadi",
            "dialogueIndex": 15,
            "internalName": "Loominadi4",
            "reclaimable": false,
            "name": new GameText("The_Mummy_of_Mystery"),
            "difficulty": 7
        }),
        new QuestNameBase(184, <QuestNameModel>{
            "npc": "Djonnut",
            "dialogueIndex": 13,
            "internalName": "Djonnut3",
            "reclaimable": false,
            "name": new GameText("The_Blue_New_World"),
            "difficulty": 4
        }),
        new QuestNameBase(185, <QuestNameModel>{
            "npc": "Wellington",
            "dialogueIndex": 15,
            "internalName": "Wellington4",
            "reclaimable": false,
            "name": new GameText("Puzzles_and_Math,_a_Winning_Combination!"),
            "difficulty": 5
        }),
        new QuestNameBase(186, <QuestNameModel>{
            "npc": "Scubidew",
            "dialogueIndex": 11,
            "internalName": "Scubidew3",
            "reclaimable": false,
            "name": new GameText("A_Normal_Quest."),
            "difficulty": 1
        }),
        new QuestNameBase(187, <QuestNameModel>{
            "npc": "Fishpaste97",
            "dialogueIndex": 8,
            "internalName": "Fishpaste972",
            "reclaimable": false,
            "name": new GameText("Can_you_do_the_Can_Can?"),
            "difficulty": 4
        }),
        new QuestNameBase(188, <QuestNameModel>{
            "npc": "Cactolyte",
            "dialogueIndex": 5,
            "internalName": "Cactolyte1",
            "reclaimable": false,
            "name": new GameText("Super_Skillage"),
            "difficulty": 4
        }),
        new QuestNameBase(189, <QuestNameModel>{
            "npc": "Cactolyte",
            "dialogueIndex": 8,
            "internalName": "Cactolyte2",
            "reclaimable": false,
            "name": new GameText("Top_Skillage"),
            "difficulty": 6
        }),
        new QuestNameBase(190, <QuestNameModel>{
            "npc": "Cactolyte",
            "dialogueIndex": 11,
            "internalName": "Cactolyte3",
            "reclaimable": false,
            "name": new GameText("Peanut_De-Aging"),
            "difficulty": 5
        }),
        new QuestNameBase(191, <QuestNameModel>{
            "npc": "Cactolyte",
            "dialogueIndex": 15,
            "internalName": "Cactolyte4",
            "reclaimable": true,
            "name": new GameText("Maestro!_The_Stro!_Mman!"),
            "difficulty": 1
        }),
        new QuestNameBase(192, <QuestNameModel>{
            "npc": "Coastiolyte",
            "dialogueIndex": 2,
            "internalName": "Coastiolyte1",
            "reclaimable": false,
            "name": new GameText("Cooler_than_a_Cooler!"),
            "difficulty": 2
        }),
        new QuestNameBase(193, <QuestNameModel>{
            "npc": "Coastiolyte",
            "dialogueIndex": 5,
            "internalName": "Coastiolyte2",
            "reclaimable": false,
            "name": new GameText("Vibe_Check"),
            "difficulty": 2
        }),
        new QuestNameBase(194, <QuestNameModel>{
            "npc": "Walupiggy",
            "dialogueIndex": 1,
            "internalName": "Walupiggy1",
            "reclaimable": false,
            "name": new GameText("Treasure_Hunt_1"),
            "difficulty": 2
        }),
        new QuestNameBase(195, <QuestNameModel>{
            "npc": "Walupiggy",
            "dialogueIndex": 4,
            "internalName": "Walupiggy2",
            "reclaimable": false,
            "name": new GameText("Treasure_Hunt_2"),
            "difficulty": 3
        }),
        new QuestNameBase(196, <QuestNameModel>{
            "npc": "Walupiggy",
            "dialogueIndex": 7,
            "internalName": "Walupiggy3",
            "reclaimable": false,
            "name": new GameText("Treasure_Hunt_3"),
            "difficulty": 4
        }),
        new QuestNameBase(197, <QuestNameModel>{
            "npc": "Walupiggy",
            "dialogueIndex": 10,
            "internalName": "Walupiggy4",
            "reclaimable": false,
            "name": new GameText("Treasure_Hunt_4"),
            "difficulty": 5
        }),
        new QuestNameBase(198, <QuestNameModel>{
            "npc": "Toadstall",
            "dialogueIndex": 4,
            "internalName": "Toadstall1",
            "reclaimable": false,
            "name": new GameText("Creating_a_Party!"),
            "difficulty": 1
        }),
        new QuestNameBase(199, <QuestNameModel>{
            "npc": "Toadstall",
            "dialogueIndex": 7,
            "internalName": "Toadstall2",
            "reclaimable": false,
            "name": new GameText("Bigger_Party_Better_Party!"),
            "difficulty": 1
        }),
        new QuestNameBase(200, <QuestNameModel>{
            "npc": "Toadstall",
            "dialogueIndex": 10,
            "internalName": "Toadstall3",
            "reclaimable": false,
            "name": new GameText("Bother_the_Frogger!"),
            "difficulty": 1
        }),
        new QuestNameBase(201, <QuestNameModel>{
            "npc": "Gangster Gus",
            "dialogueIndex": 2,
            "internalName": "Gangster_Gus1",
            "reclaimable": false,
            "name": new GameText("Plunderin_Down_Yonder"),
            "difficulty": 1
        }),
        new QuestNameBase(202, <QuestNameModel>{
            "npc": "Gangster Gus",
            "dialogueIndex": 5,
            "internalName": "Gangster_Gus2",
            "reclaimable": false,
            "name": new GameText("Perfect_Progress_Score"),
            "difficulty": 3
        }),
        new QuestNameBase(203, <QuestNameModel>{
            "npc": "Gangster Gus",
            "dialogueIndex": 10,
            "internalName": "Gangster_Gus3",
            "reclaimable": false,
            "name": new GameText("Sanke_Revival_Denial"),
            "difficulty": 5
        }),
        new QuestNameBase(204, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 3,
            "internalName": "Falloween_Pumpkin1",
            "reclaimable": false,
            "name": new GameText("The_Spookyness"),
            "difficulty": 1
        }),
        new QuestNameBase(205, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 6,
            "internalName": "Falloween_Pumpkin2",
            "reclaimable": false,
            "name": new GameText("The_Scaryness"),
            "difficulty": 3
        }),
        new QuestNameBase(206, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 9,
            "internalName": "Falloween_Pumpkin3",
            "reclaimable": false,
            "name": new GameText("The_Horroriness"),
            "difficulty": 5
        }),
        new QuestNameBase(207, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 12,
            "internalName": "Falloween_Pumpkin4",
            "reclaimable": false,
            "name": new GameText("The_Booeyness"),
            "difficulty": 7
        }),
        new QuestNameBase(208, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 15,
            "internalName": "Falloween_Pumpkin5",
            "reclaimable": false,
            "name": new GameText("The_Afterparty"),
            "difficulty": 7
        }),
        new QuestNameBase(209, <QuestNameModel>{
            "npc": "Lonely Hunter",
            "dialogueIndex": 8,
            "internalName": "Lonely_Hunter3",
            "reclaimable": false,
            "name": new GameText("Opening_Chests"),
            "difficulty": 4
        }),
        new QuestNameBase(210, <QuestNameModel>{
            "npc": "Snouts",
            "dialogueIndex": 16,
            "internalName": "Snouts4",
            "reclaimable": false,
            "name": new GameText("Mana_Plox"),
            "difficulty": 5
        }),
        new QuestNameBase(211, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 25,
            "internalName": "Hoggindaz6",
            "reclaimable": false,
            "name": new GameText("Voter_Recognition"),
            "difficulty": 3
        }),
        new QuestNameBase(212, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 28,
            "internalName": "Hoggindaz7",
            "reclaimable": false,
            "name": new GameText("Voter_Appeasement"),
            "difficulty": 5
        }),
        new QuestNameBase(213, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 31,
            "internalName": "Hoggindaz8",
            "reclaimable": false,
            "name": new GameText("Voter_Apathy"),
            "difficulty": 6
        }),
        new QuestNameBase(214, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 36,
            "internalName": "Hoggindaz9",
            "reclaimable": false,
            "name": new GameText("Chizoar_No_More"),
            "difficulty": 5
        }),
        new QuestNameBase(215, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 39,
            "internalName": "Hoggindaz10",
            "reclaimable": false,
            "name": new GameText("The_Fresh_Prince_of_the_Tundra"),
            "difficulty": 10
        }),
        new QuestNameBase(216, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 3,
            "internalName": "Shuvelle1",
            "reclaimable": false,
            "name": new GameText("Mayoral_Luck"),
            "difficulty": 3
        }),
        new QuestNameBase(217, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 6,
            "internalName": "Shuvelle2",
            "reclaimable": false,
            "name": new GameText("Mayoral_Skill"),
            "difficulty": 4
        }),
        new QuestNameBase(218, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 9,
            "internalName": "Shuvelle3",
            "reclaimable": false,
            "name": new GameText("Mayoral_Sack_Size"),
            "difficulty": 6
        }),
        new QuestNameBase(219, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 12,
            "internalName": "Shuvelle4",
            "reclaimable": true,
            "name": new GameText("Mayoral_Movie_Taste"),
            "difficulty": 5
        }),
        new QuestNameBase(220, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 15,
            "internalName": "Shuvelle5",
            "reclaimable": false,
            "name": new GameText("Diggy_Hole!"),
            "difficulty": 3
        }),
        new QuestNameBase(221, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 18,
            "internalName": "Shuvelle6",
            "reclaimable": false,
            "name": new GameText("Diggy_Diggy_Hole!"),
            "difficulty": 4
        }),
        new QuestNameBase(222, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 21,
            "internalName": "Shuvelle7",
            "reclaimable": false,
            "name": new GameText("Dig_Diggily_Diggy_Dig_Dig_Hole!"),
            "difficulty": 5
        }),
        new QuestNameBase(223, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 3,
            "internalName": "Yondergreen1",
            "reclaimable": false,
            "name": new GameText("Infrastructure_Plan"),
            "difficulty": 2
        }),
        new QuestNameBase(224, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 6,
            "internalName": "Yondergreen2",
            "reclaimable": false,
            "name": new GameText("Economic_Policy"),
            "difficulty": 3
        }),
        new QuestNameBase(225, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 9,
            "internalName": "Yondergreen3",
            "reclaimable": false,
            "name": new GameText("Stance_on_Big_Tech"),
            "difficulty": 4
        }),
        new QuestNameBase(226, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 12,
            "internalName": "Yondergreen4",
            "reclaimable": true,
            "name": new GameText("Legislative_Action"),
            "difficulty": 5
        }),
        new QuestNameBase(227, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 16,
            "internalName": "Yondergreen5",
            "reclaimable": false,
            "name": new GameText("No_Snapping_Contract"),
            "difficulty": 2
        }),
        new QuestNameBase(228, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 19,
            "internalName": "Yondergreen6",
            "reclaimable": false,
            "name": new GameText("Keep_Away_Contract"),
            "difficulty": 4
        }),
        new QuestNameBase(229, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 22,
            "internalName": "Yondergreen7",
            "reclaimable": false,
            "name": new GameText("Ad_Solidarity_Contract"),
            "difficulty": 7
        }),
        new QuestNameBase(230, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 2,
            "internalName": "Bill_Brr1",
            "reclaimable": false,
            "name": new GameText("Fairly_Odd_Damage"),
            "difficulty": 4
        }),
        new QuestNameBase(231, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 5,
            "internalName": "Bill_Brr2",
            "reclaimable": false,
            "name": new GameText("Laughin'_Amphibian"),
            "difficulty": 2
        }),
        new QuestNameBase(232, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 9,
            "internalName": "Bill_Brr3",
            "reclaimable": false,
            "name": new GameText("The_Spores_are_a_Bore"),
            "difficulty": 3
        }),
        new QuestNameBase(233, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 12,
            "internalName": "Bill_Brr4",
            "reclaimable": true,
            "name": new GameText("Coin_Shenanigans"),
            "difficulty": 3
        }),
        new QuestNameBase(234, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 15,
            "internalName": "Bill_Brr5",
            "reclaimable": false,
            "name": new GameText("Have_a_Candy"),
            "difficulty": 3
        }),
        new QuestNameBase(235, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 18,
            "internalName": "Bill_Brr6",
            "reclaimable": false,
            "name": new GameText("Duckin'_and_Shatterin'"),
            "difficulty": 5
        }),
        new QuestNameBase(236, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 21,
            "internalName": "Bill_Brr7",
            "reclaimable": false,
            "name": new GameText("Hatin'_on_the_Green_One"),
            "difficulty": 8
        }),
        new QuestNameBase(237, <QuestNameModel>{
            "npc": "Bellows",
            "dialogueIndex": 1,
            "internalName": "Bellows1",
            "reclaimable": false,
            "name": new GameText("Poking_Some_Eyes_Out"),
            "difficulty": 2
        }),
        new QuestNameBase(238, <QuestNameModel>{
            "npc": "Bellows",
            "dialogueIndex": 4,
            "internalName": "Bellows2",
            "reclaimable": false,
            "name": new GameText("Eyexperience"),
            "difficulty": 5
        }),
        new QuestNameBase(239, <QuestNameModel>{
            "npc": "Bellows",
            "dialogueIndex": 7,
            "internalName": "Bellows3",
            "reclaimable": false,
            "name": new GameText("Veyebing"),
            "difficulty": 4
        }),
        new QuestNameBase(240, <QuestNameModel>{
            "npc": "Bellows",
            "dialogueIndex": 10,
            "internalName": "Bellows4",
            "reclaimable": false,
            "name": new GameText("Optometric_Hoarder"),
            "difficulty": 6
        }),
        new QuestNameBase(241, <QuestNameModel>{
            "npc": "Crystalswine",
            "dialogueIndex": 6,
            "internalName": "Crystalswine4",
            "reclaimable": false,
            "name": new GameText("Melting_the_Snakes"),
            "difficulty": 4
        }),
        new QuestNameBase(242, <QuestNameModel>{
            "npc": "Crystalswine",
            "dialogueIndex": 9,
            "internalName": "Crystalswine5",
            "reclaimable": false,
            "name": new GameText("Sunrunning_to_Chizoar"),
            "difficulty": 6
        }),
        new QuestNameBase(243, <QuestNameModel>{
            "npc": "Crystalswine",
            "dialogueIndex": 12,
            "internalName": "Crystalswine6",
            "reclaimable": false,
            "name": new GameText("Global_Warming"),
            "difficulty": 7
        }),
        new QuestNameBase(244, <QuestNameModel>{
            "npc": "Worldo",
            "dialogueIndex": 4,
            "internalName": "Worldo1",
            "reclaimable": false,
            "name": new GameText("Odd_Jobs_for_Cold_Hard_Cash"),
            "difficulty": 3
        }),
        new QuestNameBase(245, <QuestNameModel>{
            "npc": "Worldo",
            "dialogueIndex": 7,
            "internalName": "Worldo2",
            "reclaimable": false,
            "name": new GameText("Can't_Guard_if_you're_Dead!"),
            "difficulty": 6
        }),
        new QuestNameBase(246, <QuestNameModel>{
            "npc": "Giftmas Blobulyte",
            "dialogueIndex": 11,
            "internalName": "Giftmas_Blobulyte3",
            "reclaimable": false,
            "name": new GameText("Giftmas_Time!"),
            "difficulty": 2
        }),
        new QuestNameBase(247, <QuestNameModel>{
            "npc": "Carpenter Cardinal",
            "dialogueIndex": 1,
            "internalName": "Carpenter_Cardinal1",
            "reclaimable": false,
            "name": new GameText("Restoring_Power,_once_again,_to_a_Portal"),
            "difficulty": 8
        }),
        new QuestNameBase(248, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 3,
            "internalName": "Gobo1",
            "reclaimable": false,
            "name": new GameText("Breeding_in_Outer_Space"),
            "difficulty": 1
        }),
        new QuestNameBase(249, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 6,
            "internalName": "Gobo2",
            "reclaimable": false,
            "name": new GameText("Intense_Mob_Fighting"),
            "difficulty": 1
        }),
        new QuestNameBase(250, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 9,
            "internalName": "Gobo3",
            "reclaimable": false,
            "name": new GameText("Squirrel_Tactics"),
            "difficulty": 1
        }),
        new QuestNameBase(251, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 12,
            "internalName": "Gobo4",
            "reclaimable": false,
            "name": new GameText("Spicy_Cooking"),
            "difficulty": 1
        }),
        new QuestNameBase(252, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 16,
            "internalName": "Gobo5",
            "reclaimable": false,
            "name": new GameText("Lab_Experimentation,_Ft._You"),
            "difficulty": 1
        }),
        new QuestNameBase(253, <QuestNameModel>{
            "npc": "Oinkin",
            "dialogueIndex": 2,
            "internalName": "Oinkin1",
            "reclaimable": true,
            "name": new GameText("Filling_the_Menu"),
            "difficulty": 1
        }),
        new QuestNameBase(254, <QuestNameModel>{
            "npc": "Oinkin",
            "dialogueIndex": 5,
            "internalName": "Oinkin2",
            "reclaimable": true,
            "name": new GameText("Diner_Deliverer"),
            "difficulty": 1
        }),
        new QuestNameBase(255, <QuestNameModel>{
            "npc": "Oinkin",
            "dialogueIndex": 8,
            "internalName": "Oinkin3",
            "reclaimable": true,
            "name": new GameText("Recipe_for_Fattening_Pastry"),
            "difficulty": 1
        }),
        new QuestNameBase(256, <QuestNameModel>{
            "npc": "Capital P",
            "dialogueIndex": 2,
            "internalName": "Capital_P1",
            "reclaimable": true,
            "name": new GameText("Right_side_wrong_side!"),
            "difficulty": 3
        }),
        new QuestNameBase(257, <QuestNameModel>{
            "npc": "Capital P",
            "dialogueIndex": 5,
            "internalName": "Capital_P2",
            "reclaimable": true,
            "name": new GameText("No_room_on_the_Dance_Floor!"),
            "difficulty": 4
        }),
        new QuestNameBase(258, <QuestNameModel>{
            "npc": "Capital P",
            "dialogueIndex": 8,
            "internalName": "Capital_P3",
            "reclaimable": true,
            "name": new GameText("Everybody_move_it_move_it!"),
            "difficulty": 6
        }),
        new QuestNameBase(259, <QuestNameModel>{
            "npc": "Blobbo",
            "dialogueIndex": 1,
            "internalName": "Blobbo1",
            "reclaimable": false,
            "name": new GameText("A_Honker_Took_mah_Baby!"),
            "difficulty": 4
        }),
        new QuestNameBase(260, <QuestNameModel>{
            "npc": "Blobbo",
            "dialogueIndex": 4,
            "internalName": "Blobbo2",
            "reclaimable": false,
            "name": new GameText("Glitter_Critter"),
            "difficulty": 5
        }),
        new QuestNameBase(261, <QuestNameModel>{
            "npc": "Nebula Neddy",
            "dialogueIndex": 2,
            "internalName": "Nebula_Neddy1",
            "reclaimable": false,
            "name": new GameText("Task_Requirement_Affirmative"),
            "difficulty": 4
        }),
        new QuestNameBase(262, <QuestNameModel>{
            "npc": "Eliteus",
            "dialogueIndex": 2,
            "internalName": "Eliteus1",
            "reclaimable": false,
            "name": new GameText("The_Greenie_Gucci_Gang"),
            "difficulty": 5
        }),
        new QuestNameBase(263, <QuestNameModel>{
            "npc": "Eliteus",
            "dialogueIndex": 4,
            "internalName": "Eliteus2",
            "reclaimable": false,
            "name": new GameText("Elite_Class_for_the_Elites_in_Class"),
            "difficulty": 5
        }),
        new QuestNameBase(264, <QuestNameModel>{
            "npc": "Slargon",
            "dialogueIndex": 3,
            "internalName": "Slargon1",
            "reclaimable": false,
            "name": new GameText("Shut_up_the_Namecallers!"),
            "difficulty": 2
        }),
        new QuestNameBase(265, <QuestNameModel>{
            "npc": "Slargon",
            "dialogueIndex": 6,
            "internalName": "Slargon2",
            "reclaimable": false,
            "name": new GameText("Smack_the_meanies!"),
            "difficulty": 4
        }),
        new QuestNameBase(266, <QuestNameModel>{
            "npc": "Slargon",
            "dialogueIndex": 9,
            "internalName": "Slargon3",
            "reclaimable": false,
            "name": new GameText("Mess_with_the_Misters!"),
            "difficulty": 5
        }),
        new QuestNameBase(267, <QuestNameModel>{
            "npc": "Slargon",
            "dialogueIndex": 12,
            "internalName": "Slargon4",
            "reclaimable": false,
            "name": new GameText("Assert_Dominance_over_the_Meek!"),
            "difficulty": 7
        }),
        new QuestNameBase(268, <QuestNameModel>{
            "npc": "Pirate Porkchop",
            "dialogueIndex": 2,
            "internalName": "Pirate_Porkchop1",
            "reclaimable": true,
            "name": new GameText("Bring_me_the_Booty"),
            "difficulty": 2
        }),
        new QuestNameBase(269, <QuestNameModel>{
            "npc": "Pirate Porkchop",
            "dialogueIndex": 5,
            "internalName": "Pirate_Porkchop2",
            "reclaimable": true,
            "name": new GameText("Sailing_for_some_Sparks"),
            "difficulty": 3
        }),
        new QuestNameBase(270, <QuestNameModel>{
            "npc": "Pirate Porkchop",
            "dialogueIndex": 8,
            "internalName": "Pirate_Porkchop3",
            "reclaimable": true,
            "name": new GameText("Seeking_Treasure_Shrooms"),
            "difficulty": 6
        }),
        new QuestNameBase(271, <QuestNameModel>{
            "npc": "Pirate Porkchop",
            "dialogueIndex": 11,
            "internalName": "Pirate_Porkchop4",
            "reclaimable": true,
            "name": new GameText("Ye_finest_treasure_at_once!"),
            "difficulty": 8
        }),
        new QuestNameBase(272, <QuestNameModel>{
            "npc": "Poigu",
            "dialogueIndex": 1,
            "internalName": "Poigu1",
            "reclaimable": true,
            "name": new GameText("Think_twice_speak_once"),
            "difficulty": 3
        }),
        new QuestNameBase(273, <QuestNameModel>{
            "npc": "Poigu",
            "dialogueIndex": 4,
            "internalName": "Poigu2",
            "reclaimable": true,
            "name": new GameText("Speak_from_the_heart_not_the_mind"),
            "difficulty": 5
        }),
        new QuestNameBase(274, <QuestNameModel>{
            "npc": "Poigu",
            "dialogueIndex": 7,
            "internalName": "Poigu3",
            "reclaimable": false,
            "name": new GameText("Learn_the_Language_of_the_Universe"),
            "difficulty": 8
        }),
        new QuestNameBase(275, <QuestNameModel>{
            "npc": "Muhmuguh",
            "dialogueIndex": 2,
            "internalName": "Muhmuguh1",
            "reclaimable": false,
            "name": new GameText("Wave_after_wave_slowly_Sailing"),
            "difficulty": 1
        }),
        new QuestNameBase(276, <QuestNameModel>{
            "npc": "Muhmuguh",
            "dialogueIndex": 6,
            "internalName": "Muhmuguh2",
            "reclaimable": false,
            "name": new GameText("Rising_up_and_Growing_as_a_Gamer"),
            "difficulty": 1
        }),
        new QuestNameBase(277, <QuestNameModel>{
            "npc": "Muhmuguh",
            "dialogueIndex": 10,
            "internalName": "Muhmuguh3",
            "reclaimable": false,
            "name": new GameText("Learn_the_Language_of_the_Universe"),
            "difficulty": 2
        }),
        new QuestNameBase(278, <QuestNameModel>{
            "npc": "Lava Larry",
            "dialogueIndex": 2,
            "internalName": "Lava_Larry1",
            "reclaimable": false,
            "name": new GameText("W5_Task_Req_Check"),
            "difficulty": 4
        }),
        new QuestNameBase(279, <QuestNameModel>{
            "npc": "Rift Ripper",
            "dialogueIndex": 4,
            "internalName": "Rift_Ripper1",
            "reclaimable": false,
            "name": new GameText("Entering_The_Rift..."),
            "difficulty": 3
        }),
        new QuestNameBase(280, <QuestNameModel>{
            "npc": "Nebulyte",
            "dialogueIndex": 3,
            "internalName": "Nebulyte1",
            "reclaimable": false,
            "name": new GameText("Species_Slayer"),
            "difficulty": 7
        }),
        new QuestNameBase(281, <QuestNameModel>{
            "npc": "Nebulyte",
            "dialogueIndex": 6,
            "internalName": "Nebulyte2",
            "reclaimable": false,
            "name": new GameText("Chizoar_Slayer"),
            "difficulty": 7
        }),
        new QuestNameBase(282, <QuestNameModel>{
            "npc": "Nebulyte",
            "dialogueIndex": 9,
            "internalName": "Nebulyte3",
            "reclaimable": false,
            "name": new GameText("Oh_Geez_Lets_Not_Think_About_This_One..."),
            "difficulty": 7
        }),
        new QuestNameBase(283, <QuestNameModel>{
            "npc": "Nebulyte",
            "dialogueIndex": 12,
            "internalName": "Nebulyte4",
            "reclaimable": true,
            "name": new GameText("VMAN_ACHIEVED!"),
            "difficulty": 1
        }),
        new QuestNameBase(284, <QuestNameModel>{
            "npc": "Bubbulyte",
            "dialogueIndex": 2,
            "internalName": "Bubbulyte1",
            "reclaimable": false,
            "name": new GameText("Spring_Splendor"),
            "difficulty": 5
        }),
        new QuestNameBase(285, <QuestNameModel>{
            "npc": "Tired Mole",
            "dialogueIndex": 2,
            "internalName": "Tired_Mole1",
            "reclaimable": false,
            "name": new GameText("Establishing_Order_among_Molekind"),
            "difficulty": 3
        }),
        new QuestNameBase(286, <QuestNameModel>{
            "npc": "Tired Mole",
            "dialogueIndex": 5,
            "internalName": "Tired_Mole2",
            "reclaimable": false,
            "name": new GameText("Like_taking_Keys_from_a_Crawler"),
            "difficulty": 5
        }),
        new QuestNameBase(287, <QuestNameModel>{
            "npc": "Tired Mole",
            "dialogueIndex": 8,
            "internalName": "Tired_Mole3",
            "reclaimable": false,
            "name": new GameText("Divine_Endeavor"),
            "difficulty": 10
        }),
        new QuestNameBase(288, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 2,
            "internalName": "Omar_Da_Ogar1",
            "reclaimable": false,
            "name": new GameText("Helping_Omar"),
            "difficulty": 2
        }),
        new QuestNameBase(289, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 5,
            "internalName": "Omar_Da_Ogar2",
            "reclaimable": false,
            "name": new GameText("Helping_Omar_Again"),
            "difficulty": 3
        }),
        new QuestNameBase(290, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 8,
            "internalName": "Omar_Da_Ogar3",
            "reclaimable": false,
            "name": new GameText("Helping_Omar_A_3rd_Time"),
            "difficulty": 4
        }),
        new QuestNameBase(291, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 11,
            "internalName": "Omar_Da_Ogar4",
            "reclaimable": false,
            "name": new GameText("Helping_Omar_Some_More"),
            "difficulty": 5
        }),
        new QuestNameBase(292, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 14,
            "internalName": "Omar_Da_Ogar5",
            "reclaimable": false,
            "name": new GameText("Helping_Omar_Yet_Again_Deja_Vu"),
            "difficulty": 6
        }),
        new QuestNameBase(293, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 17,
            "internalName": "Omar_Da_Ogar6",
            "reclaimable": false,
            "name": new GameText("Helping_Omar_For_the_Final_Time"),
            "difficulty": 7
        }),
        new QuestNameBase(294, <QuestNameModel>{
            "npc": "Monolith",
            "dialogueIndex": 1,
            "internalName": "Monolith1",
            "reclaimable": false,
            "name": new GameText("Surface_Level_Jealousy"),
            "difficulty": 2
        }),
        new QuestNameBase(295, <QuestNameModel>{
            "npc": "Monolith",
            "dialogueIndex": 4,
            "internalName": "Monolith2",
            "reclaimable": true,
            "name": new GameText("Onyx_Statue_Crafting"),
            "difficulty": 6
        }),
        new QuestNameBase(296, <QuestNameModel>{
            "npc": "Monolith",
            "dialogueIndex": 7,
            "internalName": "Monolith3",
            "reclaimable": false,
            "name": new GameText("A_Lack_of_Modesty"),
            "difficulty": 9
        }),
        new QuestNameBase(297, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 4,
            "internalName": "Royal_Worm1",
            "reclaimable": false,
            "name": new GameText("Let_the_Tails_Hit_the_Floor"),
            "difficulty": 2
        }),
        new QuestNameBase(298, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 7,
            "internalName": "Royal_Worm2",
            "reclaimable": false,
            "name": new GameText("Bothering_Mutants"),
            "difficulty": 4
        }),
        new QuestNameBase(299, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 10,
            "internalName": "Royal_Worm3",
            "reclaimable": false,
            "name": new GameText("Royal_Score"),
            "difficulty": 5
        }),
        new QuestNameBase(300, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 13,
            "internalName": "Royal_Worm4",
            "reclaimable": false,
            "name": new GameText("Downfall_of_the_Hammer_Things"),
            "difficulty": 4
        }),
        new QuestNameBase(301, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 16,
            "internalName": "Royal_Worm5",
            "reclaimable": false,
            "name": new GameText("Kickin'_the_Can"),
            "difficulty": 6
        }),
        new QuestNameBase(302, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 19,
            "internalName": "Royal_Worm6",
            "reclaimable": false,
            "name": new GameText("A_Royal_Gift"),
            "difficulty": 7
        }),
        new QuestNameBase(303, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 22,
            "internalName": "Royal_Worm7",
            "reclaimable": false,
            "name": new GameText("Bossin'_the_Boss"),
            "difficulty": 8
        }),
        new QuestNameBase(304, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 28,
            "internalName": "Royal_Worm8",
            "reclaimable": false,
            "name": new GameText("Normie_Bidding"),
            "difficulty": 7
        }),
        new QuestNameBase(305, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 32,
            "internalName": "Royal_Worm9",
            "reclaimable": false,
            "name": new GameText("Royal_Bidding"),
            "difficulty": 10
        }),
        new QuestNameBase(306, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 2,
            "internalName": "Lafu_Shi1",
            "reclaimable": false,
            "name": new GameText("Seed_Planting"),
            "difficulty": 1
        }),
        new QuestNameBase(307, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 5,
            "internalName": "Lafu_Shi2",
            "reclaimable": false,
            "name": new GameText("Visiting_the_Farmer's_Market"),
            "difficulty": 1
        }),
        new QuestNameBase(308, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 8,
            "internalName": "Lafu_Shi3",
            "reclaimable": false,
            "name": new GameText("Climbing_the_Ninja_Hotel"),
            "difficulty": 1
        }),
        new QuestNameBase(309, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 11,
            "internalName": "Lafu_Shi4",
            "reclaimable": false,
            "name": new GameText("Emporium_Investing"),
            "difficulty": 1
        }),
        new QuestNameBase(310, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 14,
            "internalName": "Lafu_Shi5",
            "reclaimable": false,
            "name": new GameText("Summoning_Debut"),
            "difficulty": 1
        }),
        new QuestNameBase(311, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 17,
            "internalName": "Lafu_Shi6",
            "reclaimable": false,
            "name": new GameText("Essence_Juicing"),
            "difficulty": 1
        }),
        new QuestNameBase(312, <QuestNameModel>{
            "npc": "Hoov",
            "dialogueIndex": 2,
            "internalName": "Hoov1",
            "reclaimable": true,
            "name": new GameText("Sneak_Dropout"),
            "difficulty": 1
        }),
        new QuestNameBase(313, <QuestNameModel>{
            "npc": "Hoov",
            "dialogueIndex": 5,
            "internalName": "Hoov2",
            "reclaimable": true,
            "name": new GameText("Stealth_Check_1_2_3"),
            "difficulty": 3
        }),
        new QuestNameBase(314, <QuestNameModel>{
            "npc": "Hoov",
            "dialogueIndex": 8,
            "internalName": "Hoov3",
            "reclaimable": false,
            "name": new GameText("Sneak_Registration"),
            "difficulty": 5
        }),
        new QuestNameBase(315, <QuestNameModel>{
            "npc": "Hoov",
            "dialogueIndex": 11,
            "internalName": "Hoov4",
            "reclaimable": false,
            "name": new GameText("Sneak_Graduate"),
            "difficulty": 8
        }),
        new QuestNameBase(316, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 2,
            "internalName": "Woodlin_Elder1",
            "reclaimable": false,
            "name": new GameText("Portal_Issues"),
            "difficulty": 2
        }),
        new QuestNameBase(317, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 5,
            "internalName": "Woodlin_Elder2",
            "reclaimable": false,
            "name": new GameText("Big_Lock_Picking"),
            "difficulty": 3
        }),
        new QuestNameBase(318, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 8,
            "internalName": "Woodlin_Elder3",
            "reclaimable": false,
            "name": new GameText("Fiddy"),
            "difficulty": 1
        }),
        new QuestNameBase(319, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 11,
            "internalName": "Woodlin_Elder4",
            "reclaimable": false,
            "name": new GameText("Hunned_Fiddy"),
            "difficulty": 4
        }),
        new QuestNameBase(320, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 14,
            "internalName": "Woodlin_Elder5",
            "reclaimable": false,
            "name": new GameText("Triple_Tre"),
            "difficulty": 7
        }),
        new QuestNameBase(321, <QuestNameModel>{
            "npc": "Sussy Gene",
            "dialogueIndex": 3,
            "internalName": "Sussy_Gene1",
            "reclaimable": true,
            "name": new GameText("Goofin'_Around"),
            "difficulty": 3
        }),
        new QuestNameBase(322, <QuestNameModel>{
            "npc": "Sussy Gene",
            "dialogueIndex": 6,
            "internalName": "Sussy_Gene2",
            "reclaimable": true,
            "name": new GameText("Messin'_Around"),
            "difficulty": 5
        }),
        new QuestNameBase(323, <QuestNameModel>{
            "npc": "Sussy Gene",
            "dialogueIndex": 9,
            "internalName": "Sussy_Gene3",
            "reclaimable": true,
            "name": new GameText("Loiterin'_Around"),
            "difficulty": 8
        }),
        new QuestNameBase(324, <QuestNameModel>{
            "npc": "Spirit Sungmin",
            "dialogueIndex": 2,
            "internalName": "Spirit_Sungmin1",
            "reclaimable": false,
            "name": new GameText("Mind,_Body,_Soul,_Tasks"),
            "difficulty": 5
        }),
        new QuestNameBase(325, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 25,
            "internalName": "Centurion6",
            "reclaimable": false,
            "name": new GameText("Centurio_Rank"),
            "difficulty": 6
        }),
        new QuestNameBase(326, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 28,
            "internalName": "Centurion7",
            "reclaimable": false,
            "name": new GameText("Legatus_Rank"),
            "difficulty": 7
        }),
        new QuestNameBase(327, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 31,
            "internalName": "Centurion8",
            "reclaimable": false,
            "name": new GameText("Glorious_Gladiator"),
            "difficulty": 9
        }),
        new QuestNameBase(328, <QuestNameModel>{
            "npc": "Masterius",
            "dialogueIndex": 2,
            "internalName": "Masterius1",
            "reclaimable": false,
            "name": new GameText("Mastering_the_Vibe_Check"),
            "difficulty": 5
        }),
        new QuestNameBase(329, <QuestNameModel>{
            "npc": "Masterius",
            "dialogueIndex": 4,
            "internalName": "Masterius2",
            "reclaimable": false,
            "name": new GameText("Mastering_the_Class"),
            "difficulty": 5
        }),
        new QuestNameBase(330, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 3,
            "internalName": "Potti1",
            "reclaimable": false,
            "name": new GameText("First_Showdown..."),
            "difficulty": 5
        }),
        new QuestNameBase(331, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 6,
            "internalName": "Potti2",
            "reclaimable": false,
            "name": new GameText("Castle_Cleanup"),
            "difficulty": 6
        }),
        new QuestNameBase(332, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 9,
            "internalName": "Potti3",
            "reclaimable": false,
            "name": new GameText("Glory_to_the_Crop_Depot"),
            "difficulty": 6
        }),
        new QuestNameBase(333, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 12,
            "internalName": "Potti4",
            "reclaimable": false,
            "name": new GameText("Star_Master"),
            "difficulty": 7
        }),
        new QuestNameBase(334, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 15,
            "internalName": "Potti5",
            "reclaimable": false,
            "name": new GameText("15_Time_Champion"),
            "difficulty": 8
        }),
        new QuestNameBase(335, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 18,
            "internalName": "Potti6",
            "reclaimable": false,
            "name": new GameText("Armor_of_the_Gods"),
            "difficulty": 9
        }),
        new QuestNameBase(336, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 21,
            "internalName": "Potti7",
            "reclaimable": false,
            "name": new GameText("Spirit_of_the_Hero"),
            "difficulty": 8
        }),
        new QuestNameBase(337, <QuestNameModel>{
            "npc": "Sad Urie",
            "dialogueIndex": 4,
            "internalName": "Sad_Urie1",
            "reclaimable": true,
            "name": new GameText("Urie_Wants_to_be_a_Millionaire"),
            "difficulty": 7
        }),
        new QuestNameBase(338, <QuestNameModel>{
            "npc": "Snootie",
            "dialogueIndex": 2,
            "internalName": "Snootie1",
            "reclaimable": true,
            "name": new GameText("Lost_Possum"),
            "difficulty": 2
        }),
        new QuestNameBase(339, <QuestNameModel>{
            "npc": "Snootie",
            "dialogueIndex": 5,
            "internalName": "Snootie2",
            "reclaimable": true,
            "name": new GameText("Lost_Amber"),
            "difficulty": 4
        }),
        new QuestNameBase(340, <QuestNameModel>{
            "npc": "Snootie",
            "dialogueIndex": 8,
            "internalName": "Snootie3",
            "reclaimable": true,
            "name": new GameText("Lost_Doll"),
            "difficulty": 9
        }),
        new QuestNameBase(341, <QuestNameModel>{
            "npc": "Bloo Radley",
            "dialogueIndex": 1,
            "internalName": "Bloo_Radley1",
            "reclaimable": true,
            "name": new GameText("To_Guide_a_Shypig"),
            "difficulty": 2
        }),
        new QuestNameBase(342, <QuestNameModel>{
            "npc": "Bloo Radley",
            "dialogueIndex": 4,
            "internalName": "Bloo_Radley2",
            "reclaimable": true,
            "name": new GameText("The_Hero's_Journey"),
            "difficulty": 4
        }),
        new QuestNameBase(343, <QuestNameModel>{
            "npc": "Toobus Goobus",
            "dialogueIndex": 4,
            "internalName": "Toobus_Goobus1",
            "reclaimable": false,
            "name": new GameText("TUNNEL_EXPLORING"),
            "difficulty": 2
        }),
        new QuestNameBase(344, <QuestNameModel>{
            "npc": "Toobus Goobus",
            "dialogueIndex": 7,
            "internalName": "Toobus_Goobus2",
            "reclaimable": false,
            "name": new GameText("FEAR_HOLE!_FEAR_HOLE!"),
            "difficulty": 1
        }),
        new QuestNameBase(345, <QuestNameModel>{
            "npc": "Toobus Goobus",
            "dialogueIndex": 10,
            "internalName": "Toobus_Goobus3",
            "reclaimable": false,
            "name": new GameText("READING_CHALLENGE"),
            "difficulty": 3
        }),
        new QuestNameBase(346, <QuestNameModel>{
            "npc": "Zenelith",
            "dialogueIndex": 1,
            "internalName": "Zenelith1",
            "reclaimable": true,
            "name": new GameText("1_Million_Statues"),
            "difficulty": 9
        }),
        new QuestNameBase(347, <QuestNameModel>{
            "npc": "Toobus Goobus",
            "dialogueIndex": 13,
            "internalName": "Toobus_Goobus4",
            "reclaimable": false,
            "name": new GameText("RESEARCH_STUDIES"),
            "difficulty": 1
        }),
        new QuestNameBase(348, <QuestNameModel>{
            "npc": "Wavey Wayne",
            "dialogueIndex": 2,
            "internalName": "Wavey_Wayne1",
            "reclaimable": false,
            "name": new GameText("Briny_Tasks"),
            "difficulty": 5
        })    
]
}
