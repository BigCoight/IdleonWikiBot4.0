import { QuestNameModel } from '../model/questNameModel';

export class QuestNameBase { constructor(public index: number, public data: QuestNameModel) { } }



export const initQuestNameRepo = () => {
    return [    
        new QuestNameBase(0, <QuestNameModel>{
            "npc": "TP Pete",
            "dialogueIndex": 2,
            "internalName": "TP_Pete1",
            "reclaimable": false,
            "name": "Roll of Anger",
            "difficulty": 4
        }),
        new QuestNameBase(1, <QuestNameModel>{
            "npc": "Town Marble",
            "dialogueIndex": 2,
            "internalName": "Town_Marble1",
            "reclaimable": false,
            "name": "Visualizing the Sculpture Within...",
            "difficulty": 3
        }),
        new QuestNameBase(2, <QuestNameModel>{
            "npc": "Obol Altar",
            "dialogueIndex": 1,
            "internalName": "Obol_Altar1",
            "reclaimable": false,
            "name": "Bad Kitty, get off that altar!",
            "difficulty": 6
        }),
        new QuestNameBase(3, <QuestNameModel>{
            "npc": "Woodsman",
            "dialogueIndex": 2,
            "internalName": "Woodsman1",
            "reclaimable": false,
            "name": "A noob's first swing",
            "difficulty": 1
        }),
        new QuestNameBase(4, <QuestNameModel>{
            "npc": "Woodsman",
            "dialogueIndex": 5,
            "internalName": "Woodsman2",
            "reclaimable": false,
            "name": "A noob's 2nd first swing",
            "difficulty": 2
        }),
        new QuestNameBase(5, <QuestNameModel>{
            "npc": "Woodsman",
            "dialogueIndex": 8,
            "internalName": "Woodsman3",
            "reclaimable": false,
            "name": "It's Just a Plank, Bro!",
            "difficulty": 3
        }),
        new QuestNameBase(6, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 4,
            "internalName": "Scripticus1",
            "reclaimable": false,
            "name": "The Journey Begins!",
            "difficulty": 1
        }),
        new QuestNameBase(7, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 6,
            "internalName": "Scripticus2",
            "reclaimable": true,
            "name": "Hardcore Gamer Status, Here I Come!",
            "difficulty": 2
        }),
        new QuestNameBase(8, <QuestNameModel>{
            "npc": "Krunk",
            "dialogueIndex": 1,
            "internalName": "Krunk1",
            "reclaimable": false,
            "name": "A Plot to be Perfect",
            "difficulty": 2
        }),
        new QuestNameBase(9, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 3,
            "internalName": "Glumlee1",
            "reclaimable": false,
            "name": "Learning to Swing",
            "difficulty": 1
        }),
        new QuestNameBase(10, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 5,
            "internalName": "Picnic_Stowaway1",
            "reclaimable": false,
            "name": "The Hungry Stowaway",
            "difficulty": 2
        }),
        new QuestNameBase(11, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 9,
            "internalName": "Scripticus3",
            "reclaimable": false,
            "name": "Gear Up, Gamer!",
            "difficulty": 1
        }),
        new QuestNameBase(12, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 13,
            "internalName": "Scripticus4",
            "reclaimable": false,
            "name": "Mr. Worldwide",
            "difficulty": 3
        }),
        new QuestNameBase(13, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 6,
            "internalName": "Glumlee2",
            "reclaimable": false,
            "name": "Learning to Smelt",
            "difficulty": 2
        }),
        new QuestNameBase(14, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 17,
            "internalName": "Scripticus5",
            "reclaimable": false,
            "name": "The Choice is Yours!",
            "difficulty": 1
        }),
        new QuestNameBase(15, <QuestNameModel>{
            "npc": "Hamish",
            "dialogueIndex": 2,
            "internalName": "Hamish1",
            "reclaimable": false,
            "name": "The Hamazing Plot Twist",
            "difficulty": 2
        }),
        new QuestNameBase(16, <QuestNameModel>{
            "npc": "Mr Pigibank",
            "dialogueIndex": 5,
            "internalName": "Mr_Pigibank1",
            "reclaimable": false,
            "name": "A Pig and his Stamps",
            "difficulty": 2
        }),
        new QuestNameBase(17, <QuestNameModel>{
            "npc": "Secretkeeper",
            "dialogueIndex": 2,
            "internalName": "Secretkeeper1",
            "reclaimable": false,
            "name": "The Few, the Proud",
            "difficulty": 1
        }),
        new QuestNameBase(18, <QuestNameModel>{
            "npc": "Promotheus",
            "dialogueIndex": 2,
            "internalName": "Promotheus1",
            "reclaimable": false,
            "name": "I'm Ready, Promotion!",
            "difficulty": 2
        }),
        new QuestNameBase(19, <QuestNameModel>{
            "npc": "Promotheus",
            "dialogueIndex": 10,
            "internalName": "Promotheus2",
            "reclaimable": true,
            "name": "Three Right Answers",
            "difficulty": 1
        }),
        new QuestNameBase(20, <QuestNameModel>{
            "npc": "Bushlyte",
            "dialogueIndex": 1,
            "internalName": "Bushlyte1",
            "reclaimable": false,
            "name": "A Peanut for your Thoughts",
            "difficulty": 1
        }),
        new QuestNameBase(21, <QuestNameModel>{
            "npc": "Bushlyte",
            "dialogueIndex": 4,
            "internalName": "Bushlyte2",
            "reclaimable": false,
            "name": "Honk if you Love Peanuts!",
            "difficulty": 2
        }),
        new QuestNameBase(22, <QuestNameModel>{
            "npc": "Bushlyte",
            "dialogueIndex": 7,
            "internalName": "Bushlyte3",
            "reclaimable": false,
            "name": "A Peanut Saved is a Peanut not Eaten!",
            "difficulty": 3
        }),
        new QuestNameBase(23, <QuestNameModel>{
            "npc": "Rocklyte",
            "dialogueIndex": 2,
            "internalName": "Rocklyte1",
            "reclaimable": true,
            "name": "How It's Made, Episode 7. The Super Peanut",
            "difficulty": 3
        }),
        new QuestNameBase(24, <QuestNameModel>{
            "npc": "Rocklyte",
            "dialogueIndex": 5,
            "internalName": "Rocklyte2",
            "reclaimable": false,
            "name": "If Life Gives you Peanuts, make Shiny Peanuts!",
            "difficulty": 4
        }),
        new QuestNameBase(25, <QuestNameModel>{
            "npc": "Rocklyte",
            "dialogueIndex": 8,
            "internalName": "Rocklyte3",
            "reclaimable": true,
            "name": "Becoming the Best Beginner",
            "difficulty": 1
        }),
        new QuestNameBase(26, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 20,
            "internalName": "Scripticus6",
            "reclaimable": false,
            "name": "Certified Swinger, of Pickaxes of course!",
            "difficulty": 3
        }),
        new QuestNameBase(27, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 8,
            "internalName": "Picnic_Stowaway2",
            "reclaimable": false,
            "name": "Beating Up Frogs for some Sauce",
            "difficulty": 3
        }),
        new QuestNameBase(28, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 12,
            "internalName": "Picnic_Stowaway3",
            "reclaimable": false,
            "name": "Live-Action Entertainment",
            "difficulty": 3
        }),
        new QuestNameBase(29, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 23,
            "internalName": "Scripticus7",
            "reclaimable": false,
            "name": "The Smithing Grind",
            "difficulty": 2
        }),
        new QuestNameBase(30, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 25,
            "internalName": "Scripticus8",
            "reclaimable": true,
            "name": "Warrior, Archer or Mage?",
            "difficulty": 4
        }),
        new QuestNameBase(31, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 9,
            "internalName": "Glumlee3",
            "reclaimable": true,
            "name": "Literally Burning your Money",
            "difficulty": 1
        }),
        new QuestNameBase(32, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 5,
            "internalName": "Stiltzcho1",
            "reclaimable": false,
            "name": "Outta the Way Slimes",
            "difficulty": 3
        }),
        new QuestNameBase(33, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 10,
            "internalName": "Stiltzcho2",
            "reclaimable": false,
            "name": "No Stone Unturned",
            "difficulty": 3
        }),
        new QuestNameBase(34, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 16,
            "internalName": "Stiltzcho3",
            "reclaimable": true,
            "name": "Investigator by Day, Prankster by Night",
            "difficulty": 4
        }),
        new QuestNameBase(35, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 33,
            "internalName": "Scripticus9",
            "reclaimable": false,
            "name": "Stiltzcho, the Leaf Scout",
            "difficulty": 5
        }),
        new QuestNameBase(36, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 21,
            "internalName": "Picnic_Stowaway4",
            "reclaimable": false,
            "name": "The Most Important Meal of the Day",
            "difficulty": 2
        }),
        new QuestNameBase(37, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 24,
            "internalName": "Picnic_Stowaway5",
            "reclaimable": false,
            "name": "Brunchin' with the Blobs",
            "difficulty": 3
        }),
        new QuestNameBase(38, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 27,
            "internalName": "Picnic_Stowaway6",
            "reclaimable": false,
            "name": "Luncheon with the Inlaws",
            "difficulty": 4
        }),
        new QuestNameBase(39, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 30,
            "internalName": "Picnic_Stowaway7",
            "reclaimable": false,
            "name": "Afternoon Tea in a Jiffy",
            "difficulty": 4
        }),
        new QuestNameBase(40, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 33,
            "internalName": "Picnic_Stowaway8",
            "reclaimable": false,
            "name": "Early Evening Eating Endeavor",
            "difficulty": 5
        }),
        new QuestNameBase(41, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 37,
            "internalName": "Picnic_Stowaway9",
            "reclaimable": false,
            "name": "The Last Supper, at Least for Today!",
            "difficulty": 5
        }),
        new QuestNameBase(42, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 40,
            "internalName": "Picnic_Stowaway10",
            "reclaimable": false,
            "name": "Don't Desert the Dessert",
            "difficulty": 5
        }),
        new QuestNameBase(43, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 44,
            "internalName": "Picnic_Stowaway11",
            "reclaimable": false,
            "name": "A Midnight Snack",
            "difficulty": 6
        }),
        new QuestNameBase(44, <QuestNameModel>{
            "npc": "Picnic Stowaway",
            "dialogueIndex": 47,
            "internalName": "Picnic_Stowaway12",
            "reclaimable": false,
            "name": "King of Food",
            "difficulty": 8
        }),
        new QuestNameBase(45, <QuestNameModel>{
            "npc": "Tiki Chief",
            "dialogueIndex": 5,
            "internalName": "Tiki_Chief1",
            "reclaimable": false,
            "name": "Brochure Building",
            "difficulty": 3
        }),
        new QuestNameBase(46, <QuestNameModel>{
            "npc": "Tiki Chief",
            "dialogueIndex": 8,
            "internalName": "Tiki_Chief2",
            "reclaimable": false,
            "name": "Three Strikes, you're Out!",
            "difficulty": 3
        }),
        new QuestNameBase(47, <QuestNameModel>{
            "npc": "Tiki Chief",
            "dialogueIndex": 11,
            "internalName": "Tiki_Chief3",
            "reclaimable": false,
            "name": "Blame it on the Glublins",
            "difficulty": 4
        }),
        new QuestNameBase(48, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 39,
            "internalName": "Scripticus10",
            "reclaimable": false,
            "name": "What Lies at the Heart of the Forest",
            "difficulty": 2
        }),
        new QuestNameBase(49, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 42,
            "internalName": "Scripticus11",
            "reclaimable": false,
            "name": "The Bigger they are, the Bigger they Fall!",
            "difficulty": 3
        }),
        new QuestNameBase(50, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 47,
            "internalName": "Scripticus12",
            "reclaimable": false,
            "name": "Champion of the Grasslands",
            "difficulty": 9
        }),
        new QuestNameBase(51, <QuestNameModel>{
            "npc": "Builder Bird",
            "dialogueIndex": 1,
            "internalName": "Builder_Bird1",
            "reclaimable": false,
            "name": "Restoring Power to the Portal",
            "difficulty": 4
        }),
        new QuestNameBase(52, <QuestNameModel>{
            "npc": "Mutton",
            "dialogueIndex": 3,
            "internalName": "Mutton1",
            "reclaimable": false,
            "name": "Beatboxing Starterpack",
            "difficulty": 4
        }),
        new QuestNameBase(53, <QuestNameModel>{
            "npc": "Hamish",
            "dialogueIndex": 6,
            "internalName": "Hamish2",
            "reclaimable": false,
            "name": "Should We Tell Him?",
            "difficulty": 2
        }),
        new QuestNameBase(54, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 2,
            "internalName": "Funguy1",
            "reclaimable": false,
            "name": "Mushroom Munchies",
            "difficulty": 3
        }),
        new QuestNameBase(55, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 6,
            "internalName": "Funguy2",
            "reclaimable": false,
            "name": "Videogame Highscores are COOL!",
            "difficulty": 3
        }),
        new QuestNameBase(56, <QuestNameModel>{
            "npc": "Dog Bone",
            "dialogueIndex": 3,
            "internalName": "Dog_Bone1",
            "reclaimable": false,
            "name": "Why he Die???",
            "difficulty": 2
        }),
        new QuestNameBase(57, <QuestNameModel>{
            "npc": "Speccius",
            "dialogueIndex": 1,
            "internalName": "Speccius1",
            "reclaimable": false,
            "name": "More like 'Sleepius' lmao",
            "difficulty": 3
        }),
        new QuestNameBase(58, <QuestNameModel>{
            "npc": "Speccius",
            "dialogueIndex": 8,
            "internalName": "Speccius2",
            "reclaimable": false,
            "name": "Specialization Station",
            "difficulty": 1
        }),
        new QuestNameBase(59, <QuestNameModel>{
            "npc": "Whattso",
            "dialogueIndex": 1,
            "internalName": "Whattso1",
            "reclaimable": false,
            "name": "Mopey Dick",
            "difficulty": 1
        }),
        new QuestNameBase(60, <QuestNameModel>{
            "npc": "Whattso",
            "dialogueIndex": 4,
            "internalName": "Whattso2",
            "reclaimable": false,
            "name": "The Whaley Hard Minigame",
            "difficulty": 3
        }),
        new QuestNameBase(61, <QuestNameModel>{
            "npc": "Scubidew",
            "dialogueIndex": 2,
            "internalName": "Scubidew1",
            "reclaimable": false,
            "name": "Don't Step to Me, Bro!",
            "difficulty": 2
        }),
        new QuestNameBase(62, <QuestNameModel>{
            "npc": "Fishpaste97",
            "dialogueIndex": 3,
            "internalName": "Fishpaste971",
            "reclaimable": false,
            "name": "'Accidental' Exploit",
            "difficulty": 3
        }),
        new QuestNameBase(63, <QuestNameModel>{
            "npc": "Postboy Pablob",
            "dialogueIndex": 2,
            "internalName": "Postboy_Pablob1",
            "reclaimable": false,
            "name": "Signed, Sealed and Lost in the Post",
            "difficulty": 6
        }),
        new QuestNameBase(64, <QuestNameModel>{
            "npc": "TP Pete",
            "dialogueIndex": 5,
            "internalName": "TP_Pete2",
            "reclaimable": false,
            "name": "The Rats are to Blame!",
            "difficulty": 3
        }),
        new QuestNameBase(65, <QuestNameModel>{
            "npc": "TP Pete",
            "dialogueIndex": 10,
            "internalName": "TP_Pete3",
            "reclaimable": false,
            "name": "Fired for BS Reasons!",
            "difficulty": 5
        }),
        new QuestNameBase(66, <QuestNameModel>{
            "npc": "Sprout",
            "dialogueIndex": 3,
            "internalName": "Sprout1",
            "reclaimable": false,
            "name": "Sticks and Stone Something Something Bones...",
            "difficulty": 5
        }),
        new QuestNameBase(67, <QuestNameModel>{
            "npc": "Sprout",
            "dialogueIndex": 6,
            "internalName": "Sprout2",
            "reclaimable": false,
            "name": "Justice Wears No Clothes",
            "difficulty": 4
        }),
        new QuestNameBase(68, <QuestNameModel>{
            "npc": "Sprout",
            "dialogueIndex": 9,
            "internalName": "Sprout3",
            "reclaimable": false,
            "name": "Shoe Shopping with Sprout",
            "difficulty": 3
        }),
        new QuestNameBase(69, <QuestNameModel>{
            "npc": "Sprout",
            "dialogueIndex": 12,
            "internalName": "Sprout4",
            "reclaimable": false,
            "name": "Frisbee Fanatic",
            "difficulty": 7
        }),
        new QuestNameBase(70, <QuestNameModel>{
            "npc": "Krunk",
            "dialogueIndex": 4,
            "internalName": "Krunk2",
            "reclaimable": false,
            "name": "The Scientific Method, According to a Rock",
            "difficulty": 4
        }),
        new QuestNameBase(71, <QuestNameModel>{
            "npc": "Krunk",
            "dialogueIndex": 8,
            "internalName": "Krunk3",
            "reclaimable": false,
            "name": "King of the Cavern",
            "difficulty": 5
        }),
        new QuestNameBase(72, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 17,
            "internalName": "Glumlee4",
            "reclaimable": false,
            "name": "The Impossible Task",
            "difficulty": 7
        }),
        new QuestNameBase(73, <QuestNameModel>{
            "npc": "Desert Davey",
            "dialogueIndex": 1,
            "internalName": "Desert_Davey1",
            "reclaimable": false,
            "name": "More Tasks Pls",
            "difficulty": 1
        }),
        new QuestNameBase(74, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 1,
            "internalName": "Cowbo_Jones1",
            "reclaimable": false,
            "name": "The Grind Begins...?",
            "difficulty": 1
        }),
        new QuestNameBase(75, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 4,
            "internalName": "Cowbo_Jones2",
            "reclaimable": false,
            "name": "The Hatless Howerhouse!",
            "difficulty": 3
        }),
        new QuestNameBase(76, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 7,
            "internalName": "Cowbo_Jones3",
            "reclaimable": false,
            "name": "No Country for One Character",
            "difficulty": 4
        }),
        new QuestNameBase(77, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 12,
            "internalName": "Cowbo_Jones4",
            "reclaimable": false,
            "name": "Say Goodbye to your Dubloon!",
            "difficulty": 2
        }),
        new QuestNameBase(78, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 19,
            "internalName": "Cowbo_Jones5",
            "reclaimable": false,
            "name": "Alchemial Apprentice",
            "difficulty": 3
        }),
        new QuestNameBase(79, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 22,
            "internalName": "Cowbo_Jones6",
            "reclaimable": false,
            "name": "Three Vials? Those are Rookie Numbers!",
            "difficulty": 2
        }),
        new QuestNameBase(80, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 24,
            "internalName": "Cowbo_Jones7",
            "reclaimable": false,
            "name": "The Notorious B.O.B",
            "difficulty": 4
        }),
        new QuestNameBase(81, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 27,
            "internalName": "Cowbo_Jones8",
            "reclaimable": false,
            "name": "Bake Him Away, Toys",
            "difficulty": 5
        }),
        new QuestNameBase(82, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 33,
            "internalName": "Cowbo_Jones9",
            "reclaimable": false,
            "name": "A Hat in Crime",
            "difficulty": 4
        }),
        new QuestNameBase(83, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 38,
            "internalName": "Cowbo_Jones10",
            "reclaimable": false,
            "name": "Commence Criminal Crimes!",
            "difficulty": 6
        }),
        new QuestNameBase(84, <QuestNameModel>{
            "npc": "Loominadi",
            "dialogueIndex": 3,
            "internalName": "Loominadi1",
            "reclaimable": false,
            "name": "Rhyming is Key!",
            "difficulty": 4
        }),
        new QuestNameBase(85, <QuestNameModel>{
            "npc": "Loominadi",
            "dialogueIndex": 6,
            "internalName": "Loominadi2",
            "reclaimable": false,
            "name": "Uh, Something About Vials?",
            "difficulty": 5
        }),
        new QuestNameBase(86, <QuestNameModel>{
            "npc": "Loominadi",
            "dialogueIndex": 10,
            "internalName": "Loominadi3",
            "reclaimable": false,
            "name": "Journey to the Center of the Blundermines",
            "difficulty": 5
        }),
        new QuestNameBase(87, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 4,
            "internalName": "Goldric1",
            "reclaimable": false,
            "name": "Trickle Down Economics",
            "difficulty": 2
        }),
        new QuestNameBase(88, <QuestNameModel>{
            "npc": "Djonnut",
            "dialogueIndex": 2,
            "internalName": "Djonnut1",
            "reclaimable": false,
            "name": "Genie Dieting",
            "difficulty": 4
        }),
        new QuestNameBase(89, <QuestNameModel>{
            "npc": "Bandit Bob",
            "dialogueIndex": 7,
            "internalName": "Bandit_Bob1",
            "reclaimable": false,
            "name": "Bullets for Bandit Bob!",
            "difficulty": 3
        }),
        new QuestNameBase(90, <QuestNameModel>{
            "npc": "Bandit Bob",
            "dialogueIndex": 10,
            "internalName": "Bandit_Bob2",
            "reclaimable": false,
            "name": "Bob's Brand New Bandana",
            "difficulty": 2
        }),
        new QuestNameBase(91, <QuestNameModel>{
            "npc": "Bandit Bob",
            "dialogueIndex": 14,
            "internalName": "Bandit_Bob3",
            "reclaimable": true,
            "name": "Bringing Bob's Boxes",
            "difficulty": 3
        }),
        new QuestNameBase(92, <QuestNameModel>{
            "npc": "Hamish",
            "dialogueIndex": 10,
            "internalName": "Hamish3",
            "reclaimable": false,
            "name": "Slime for Storage",
            "difficulty": 4
        }),
        new QuestNameBase(93, <QuestNameModel>{
            "npc": "Promotheus",
            "dialogueIndex": 17,
            "internalName": "Promotheus3",
            "reclaimable": false,
            "name": "Slovakian Scare",
            "difficulty": 5
        }),
        new QuestNameBase(94, <QuestNameModel>{
            "npc": "Promotheus",
            "dialogueIndex": 20,
            "internalName": "Promotheus4",
            "reclaimable": true,
            "name": "The Witcher, but not Really",
            "difficulty": 5
        }),
        new QuestNameBase(95, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 9,
            "internalName": "Funguy3",
            "reclaimable": false,
            "name": "Partycrastination",
            "difficulty": 6
        }),
        new QuestNameBase(96, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 12,
            "internalName": "Funguy4",
            "reclaimable": false,
            "name": "Party Crashin'",
            "difficulty": 4
        }),
        new QuestNameBase(97, <QuestNameModel>{
            "npc": "Funguy",
            "dialogueIndex": 14,
            "internalName": "Funguy5",
            "reclaimable": false,
            "name": "Wicked Party Cleanup",
            "difficulty": 5
        }),
        new QuestNameBase(98, <QuestNameModel>{
            "npc": "Tiki Chief",
            "dialogueIndex": 14,
            "internalName": "Tiki_Chief4",
            "reclaimable": false,
            "name": "Hotel? Tikivago. Sorry, couldn't Help It!",
            "difficulty": 4
        }),
        new QuestNameBase(99, <QuestNameModel>{
            "npc": "Papua Piggea",
            "dialogueIndex": 7,
            "internalName": "Papua_Piggea2",
            "reclaimable": false,
            "name": "Crystal Crime Stopper",
            "difficulty": 4
        }),
        new QuestNameBase(100, <QuestNameModel>{
            "npc": "Papua Piggea",
            "dialogueIndex": 10,
            "internalName": "Papua_Piggea3",
            "reclaimable": false,
            "name": "Stamp Collecting",
            "difficulty": 6
        }),
        new QuestNameBase(101, <QuestNameModel>{
            "npc": "Papua Piggea",
            "dialogueIndex": 13,
            "internalName": "Papua_Piggea4",
            "reclaimable": false,
            "name": "This Little Piggy Felt Remorse",
            "difficulty": 5
        }),
        new QuestNameBase(102, <QuestNameModel>{
            "npc": "Mutton",
            "dialogueIndex": 6,
            "internalName": "Mutton2",
            "reclaimable": false,
            "name": "Clout Chasin'",
            "difficulty": 3
        }),
        new QuestNameBase(103, <QuestNameModel>{
            "npc": "Mutton",
            "dialogueIndex": 9,
            "internalName": "Mutton3",
            "reclaimable": false,
            "name": "Cross Platform Promotion",
            "difficulty": 5
        }),
        new QuestNameBase(104, <QuestNameModel>{
            "npc": "Mutton",
            "dialogueIndex": 12,
            "internalName": "Mutton4",
            "reclaimable": false,
            "name": "7 Figure Followers",
            "difficulty": 8
        }),
        new QuestNameBase(105, <QuestNameModel>{
            "npc": "Papua Piggea",
            "dialogueIndex": 3,
            "internalName": "Papua_Piggea1",
            "reclaimable": false,
            "name": "Oinko Boinko",
            "difficulty": 3
        }),
        new QuestNameBase(106, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 8,
            "internalName": "Goldric2",
            "reclaimable": false,
            "name": "Hoopsies",
            "difficulty": 2
        }),
        new QuestNameBase(107, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 11,
            "internalName": "Goldric3",
            "reclaimable": false,
            "name": "Only Winners have Portraits",
            "difficulty": 3
        }),
        new QuestNameBase(108, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 14,
            "internalName": "Goldric4",
            "reclaimable": false,
            "name": "Criminal Code of Conduct",
            "difficulty": 5
        }),
        new QuestNameBase(109, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 17,
            "internalName": "Goldric5",
            "reclaimable": true,
            "name": "Dress to Impress",
            "difficulty": 4
        }),
        new QuestNameBase(110, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 44,
            "internalName": "Cowbo_Jones11",
            "reclaimable": false,
            "name": "The Worst Trade Deal in History",
            "difficulty": 3
        }),
        new QuestNameBase(111, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 47,
            "internalName": "Cowbo_Jones12",
            "reclaimable": false,
            "name": "Children? What'd they ever do for Me...",
            "difficulty": 4
        }),
        new QuestNameBase(112, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 50,
            "internalName": "Cowbo_Jones13",
            "reclaimable": false,
            "name": "Oh No, not the Elderly!",
            "difficulty": 6
        }),
        new QuestNameBase(113, <QuestNameModel>{
            "npc": "Carpetiem",
            "dialogueIndex": 5,
            "internalName": "Carpetiem1",
            "reclaimable": false,
            "name": "Darn Lazy Gamers!",
            "difficulty": 3
        }),
        new QuestNameBase(114, <QuestNameModel>{
            "npc": "Carpetiem",
            "dialogueIndex": 9,
            "internalName": "Carpetiem2",
            "reclaimable": false,
            "name": "Old Timey Craftin'",
            "difficulty": 4
        }),
        new QuestNameBase(115, <QuestNameModel>{
            "npc": "Carpetiem",
            "dialogueIndex": 13,
            "internalName": "Carpetiem3",
            "reclaimable": false,
            "name": "Be like Buster!",
            "difficulty": 3
        }),
        new QuestNameBase(116, <QuestNameModel>{
            "npc": "Typhoon",
            "dialogueIndex": 2,
            "internalName": "Typhoon1",
            "reclaimable": false,
            "name": "Surprise Attack!",
            "difficulty": 2
        }),
        new QuestNameBase(117, <QuestNameModel>{
            "npc": "Scubidew",
            "dialogueIndex": 5,
            "internalName": "Scubidew2",
            "reclaimable": false,
            "name": "Uncovering the Deep Sea State!!!",
            "difficulty": 3
        }),
        new QuestNameBase(118, <QuestNameModel>{
            "npc": "Desert Davey",
            "dialogueIndex": 4,
            "internalName": "Desert_Davey2",
            "reclaimable": false,
            "name": "U Cool?",
            "difficulty": 4
        }),
        new QuestNameBase(119, <QuestNameModel>{
            "npc": "Giftmas Blobulyte",
            "dialogueIndex": 4,
            "internalName": "Giftmas_Blobulyte1",
            "reclaimable": false,
            "name": "Boo, Headshot!",
            "difficulty": 2
        }),
        new QuestNameBase(120, <QuestNameModel>{
            "npc": "Giftmas Blobulyte",
            "dialogueIndex": 7,
            "internalName": "Giftmas_Blobulyte2",
            "reclaimable": false,
            "name": "You Shouldn't Have! No, really.",
            "difficulty": 2
        }),
        new QuestNameBase(121, <QuestNameModel>{
            "npc": "Meel",
            "dialogueIndex": 3,
            "internalName": "Meel1",
            "reclaimable": false,
            "name": "Spooky Scary Skelepoops",
            "difficulty": 3
        }),
        new QuestNameBase(122, <QuestNameModel>{
            "npc": "Meel",
            "dialogueIndex": 6,
            "internalName": "Meel2",
            "reclaimable": false,
            "name": "Waitin' for the Cards to Drop",
            "difficulty": 7
        }),
        new QuestNameBase(123, <QuestNameModel>{
            "npc": "Wellington",
            "dialogueIndex": 3,
            "internalName": "Wellington1",
            "reclaimable": false,
            "name": "Platforms in Disguise, Platsformers!",
            "difficulty": 4
        }),
        new QuestNameBase(124, <QuestNameModel>{
            "npc": "Wellington",
            "dialogueIndex": 6,
            "internalName": "Wellington2",
            "reclaimable": false,
            "name": "Findin' Fingerprints",
            "difficulty": 4
        }),
        new QuestNameBase(125, <QuestNameModel>{
            "npc": "Wellington",
            "dialogueIndex": 10,
            "internalName": "Wellington3",
            "reclaimable": false,
            "name": "You Can't Run, but you Can Hide",
            "difficulty": 1
        }),
        new QuestNameBase(126, <QuestNameModel>{
            "npc": "XxX Cattleprod XxX",
            "dialogueIndex": 3,
            "internalName": "XxX_Cattleprod_XxX1",
            "reclaimable": false,
            "name": "Peak Gaming",
            "difficulty": 3
        }),
        new QuestNameBase(127, <QuestNameModel>{
            "npc": "XxX Cattleprod XxX",
            "dialogueIndex": 6,
            "internalName": "XxX_Cattleprod_XxX2",
            "reclaimable": false,
            "name": "Wait No, I meant Pathetic Gaming",
            "difficulty": 5
        }),
        new QuestNameBase(128, <QuestNameModel>{
            "npc": "XxX Cattleprod XxX",
            "dialogueIndex": 11,
            "internalName": "XxX_Cattleprod_XxX3",
            "reclaimable": false,
            "name": "Ok, NOW it's Peak Gaming!",
            "difficulty": 5
        }),
        new QuestNameBase(129, <QuestNameModel>{
            "npc": "Djonnut",
            "dialogueIndex": 5,
            "internalName": "Djonnut2",
            "reclaimable": false,
            "name": "I'm Blue Dabadedada",
            "difficulty": 4
        }),
        new QuestNameBase(130, <QuestNameModel>{
            "npc": "Snake Jar",
            "dialogueIndex": 3,
            "internalName": "Snake_Jar1",
            "reclaimable": false,
            "name": "Lookin' Like a Snack",
            "difficulty": 3
        }),
        new QuestNameBase(131, <QuestNameModel>{
            "npc": "Snake Jar",
            "dialogueIndex": 6,
            "internalName": "Snake_Jar2",
            "reclaimable": false,
            "name": "Red Stuff Bad!",
            "difficulty": 3
        }),
        new QuestNameBase(132, <QuestNameModel>{
            "npc": "Snake Jar",
            "dialogueIndex": 9,
            "internalName": "Snake_Jar3",
            "reclaimable": false,
            "name": "PSA. You Are Being Eaten!",
            "difficulty": 4
        }),
        new QuestNameBase(133, <QuestNameModel>{
            "npc": "Scripticus",
            "dialogueIndex": 52,
            "internalName": "Scripticus13",
            "reclaimable": false,
            "name": "Can't somebody else do it?",
            "difficulty": 2
        }),
        new QuestNameBase(134, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 2,
            "internalName": "Centurion1",
            "reclaimable": false,
            "name": "Down The Mimic Hole!",
            "difficulty": 3
        }),
        new QuestNameBase(135, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 7,
            "internalName": "Centurion2",
            "reclaimable": false,
            "name": "Which one of yous is the Mafia?",
            "difficulty": 3
        }),
        new QuestNameBase(136, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 11,
            "internalName": "Centurion3",
            "reclaimable": false,
            "name": "High Scorer",
            "difficulty": 4
        }),
        new QuestNameBase(137, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 15,
            "internalName": "Centurion4",
            "reclaimable": false,
            "name": "Colosseum Champ!",
            "difficulty": 5
        }),
        new QuestNameBase(138, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 19,
            "internalName": "Centurion5",
            "reclaimable": false,
            "name": "Colosseum GDQ",
            "difficulty": 6
        }),
        new QuestNameBase(139, <QuestNameModel>{
            "npc": "Telescope",
            "dialogueIndex": 4,
            "internalName": "Telescope1",
            "reclaimable": false,
            "name": "I'm Seeing Stars!",
            "difficulty": 2
        }),
        new QuestNameBase(140, <QuestNameModel>{
            "npc": "Loveulyte",
            "dialogueIndex": 2,
            "internalName": "Loveulyte1",
            "reclaimable": false,
            "name": "Heart Hogger",
            "difficulty": 2
        }),
        new QuestNameBase(141, <QuestNameModel>{
            "npc": "Loveulyte",
            "dialogueIndex": 5,
            "internalName": "Loveulyte2",
            "reclaimable": false,
            "name": "Heartbreaker",
            "difficulty": 4
        }),
        new QuestNameBase(142, <QuestNameModel>{
            "npc": "Constructor Crow",
            "dialogueIndex": 2,
            "internalName": "Constructor_Crow1",
            "reclaimable": false,
            "name": "Restoring Power to another Portal",
            "difficulty": 7
        }),
        new QuestNameBase(143, <QuestNameModel>{
            "npc": "Iceland Irwin",
            "dialogueIndex": 2,
            "internalName": "Iceland_Irwin1",
            "reclaimable": false,
            "name": "Crikey, it's cold out!",
            "difficulty": 4
        }),
        new QuestNameBase(144, <QuestNameModel>{
            "npc": "Woodsman",
            "dialogueIndex": 12,
            "internalName": "Woodsman4",
            "reclaimable": false,
            "name": "Exotic Pranks... I mean Logs!",
            "difficulty": 5
        }),
        new QuestNameBase(145, <QuestNameModel>{
            "npc": "Glumlee",
            "dialogueIndex": 24,
            "internalName": "Glumlee5",
            "reclaimable": false,
            "name": "He's Havin' a Bad Day",
            "difficulty": 2
        }),
        new QuestNameBase(146, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 23,
            "internalName": "Stiltzcho4",
            "reclaimable": false,
            "name": "Time Crime Episode 1",
            "difficulty": 2
        }),
        new QuestNameBase(147, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 26,
            "internalName": "Stiltzcho5",
            "reclaimable": false,
            "name": "Time Crime Episode 2",
            "difficulty": 2
        }),
        new QuestNameBase(148, <QuestNameModel>{
            "npc": "Stiltzcho",
            "dialogueIndex": 29,
            "internalName": "Stiltzcho6",
            "reclaimable": false,
            "name": "Time Crime Season Finale",
            "difficulty": 3
        }),
        new QuestNameBase(149, <QuestNameModel>{
            "npc": "Dazey",
            "dialogueIndex": 3,
            "internalName": "Dazey1",
            "reclaimable": false,
            "name": "Dressing like a Dork",
            "difficulty": 5
        }),
        new QuestNameBase(150, <QuestNameModel>{
            "npc": "Dazey",
            "dialogueIndex": 9,
            "internalName": "Dazey2",
            "reclaimable": false,
            "name": "Literally Physics",
            "difficulty": 4
        }),
        new QuestNameBase(151, <QuestNameModel>{
            "npc": "Dog Bone",
            "dialogueIndex": 14,
            "internalName": "Dog_Bone2",
            "reclaimable": false,
            "name": "Bow Wow going Dow..n!",
            "difficulty": 3
        }),
        new QuestNameBase(152, <QuestNameModel>{
            "npc": "Egggulyte",
            "dialogueIndex": 3,
            "internalName": "Egggulyte1",
            "reclaimable": false,
            "name": "Egg Shaped Lootboxes!",
            "difficulty": 2
        }),
        new QuestNameBase(153, <QuestNameModel>{
            "npc": "Egggulyte",
            "dialogueIndex": 7,
            "internalName": "Egggulyte2",
            "reclaimable": false,
            "name": "I've Got a Golden Tickegg!",
            "difficulty": 4
        }),
        new QuestNameBase(154, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 3,
            "internalName": "Lord_of_the_Hunt1",
            "reclaimable": false,
            "name": "Pelt for the Pelt God",
            "difficulty": 2
        }),
        new QuestNameBase(155, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 7,
            "internalName": "Lord_of_the_Hunt2",
            "reclaimable": false,
            "name": "Frogecoin to the MOON!",
            "difficulty": 2
        }),
        new QuestNameBase(156, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 10,
            "internalName": "Lord_of_the_Hunt3",
            "reclaimable": false,
            "name": "Yet another Cartoon Reference",
            "difficulty": 3
        }),
        new QuestNameBase(157, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 13,
            "internalName": "Lord_of_the_Hunt4",
            "reclaimable": false,
            "name": "Small Stingers, Big Owie",
            "difficulty": 4
        }),
        new QuestNameBase(158, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 16,
            "internalName": "Lord_of_the_Hunt5",
            "reclaimable": false,
            "name": "The Mouse n the Molerat",
            "difficulty": 4
        }),
        new QuestNameBase(159, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 19,
            "internalName": "Lord_of_the_Hunt6",
            "reclaimable": false,
            "name": "Happy Tree Friend",
            "difficulty": 5
        }),
        new QuestNameBase(160, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 22,
            "internalName": "Lord_of_the_Hunt7",
            "reclaimable": false,
            "name": "Noot Noot!",
            "difficulty": 6
        }),
        new QuestNameBase(161, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 25,
            "internalName": "Lord_of_the_Hunt8",
            "reclaimable": false,
            "name": "Bunny you Should Say That!",
            "difficulty": 7
        }),
        new QuestNameBase(162, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 28,
            "internalName": "Lord_of_the_Hunt9",
            "reclaimable": false,
            "name": "Rollin' Thunder!",
            "difficulty": 7
        }),
        new QuestNameBase(163, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 31,
            "internalName": "Lord_of_the_Hunt10",
            "reclaimable": false,
            "name": "Untitled Quest",
            "difficulty": 7
        }),
        new QuestNameBase(164, <QuestNameModel>{
            "npc": "Lord of the Hunt",
            "dialogueIndex": 35,
            "internalName": "Lord_of_the_Hunt11",
            "reclaimable": false,
            "name": "To Trap or not to Trap",
            "difficulty": 7
        }),
        new QuestNameBase(165, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 3,
            "internalName": "Hoggindaz1",
            "reclaimable": false,
            "name": "Turn ON for what???",
            "difficulty": 1
        }),
        new QuestNameBase(166, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 7,
            "internalName": "Hoggindaz2",
            "reclaimable": false,
            "name": "Trapping with the Lord",
            "difficulty": 4
        }),
        new QuestNameBase(167, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 10,
            "internalName": "Hoggindaz3",
            "reclaimable": false,
            "name": "Constructing a Tower",
            "difficulty": 3
        }),
        new QuestNameBase(168, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 15,
            "internalName": "Hoggindaz4",
            "reclaimable": false,
            "name": "Monke Tower Time!",
            "difficulty": 2
        }),
        new QuestNameBase(169, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 19,
            "internalName": "Hoggindaz5",
            "reclaimable": false,
            "name": "Taking Samples",
            "difficulty": 1
        }),
        new QuestNameBase(170, <QuestNameModel>{
            "npc": "Lonely Hunter",
            "dialogueIndex": 2,
            "internalName": "Lonely_Hunter1",
            "reclaimable": false,
            "name": "Leaf Him Alone!",
            "difficulty": 3
        }),
        new QuestNameBase(171, <QuestNameModel>{
            "npc": "Lonely Hunter",
            "dialogueIndex": 5,
            "internalName": "Lonely_Hunter2",
            "reclaimable": false,
            "name": "Skeleton? Skelegone!",
            "difficulty": 4
        }),
        new QuestNameBase(172, <QuestNameModel>{
            "npc": "Snouts",
            "dialogueIndex": 5,
            "internalName": "Snouts1",
            "reclaimable": false,
            "name": "A Salty Fall",
            "difficulty": 4
        }),
        new QuestNameBase(173, <QuestNameModel>{
            "npc": "Snouts",
            "dialogueIndex": 8,
            "internalName": "Snouts2",
            "reclaimable": false,
            "name": "Gravity VS Salt",
            "difficulty": 5
        }),
        new QuestNameBase(174, <QuestNameModel>{
            "npc": "Snouts",
            "dialogueIndex": 12,
            "internalName": "Snouts3",
            "reclaimable": false,
            "name": "Big Ol Chonker",
            "difficulty": 5
        }),
        new QuestNameBase(175, <QuestNameModel>{
            "npc": "Carpetiem",
            "dialogueIndex": 17,
            "internalName": "Carpetiem4",
            "reclaimable": false,
            "name": "Helping 100 times over",
            "difficulty": 2
        }),
        new QuestNameBase(176, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 54,
            "internalName": "Cowbo_Jones14",
            "reclaimable": false,
            "name": "Tomb Raid",
            "difficulty": 5
        }),
        new QuestNameBase(177, <QuestNameModel>{
            "npc": "Cowbo Jones",
            "dialogueIndex": 59,
            "internalName": "Cowbo_Jones15",
            "reclaimable": false,
            "name": "The New Sheriff",
            "difficulty": 9
        }),
        new QuestNameBase(178, <QuestNameModel>{
            "npc": "Bandit Bob",
            "dialogueIndex": 19,
            "internalName": "Bandit_Bob4",
            "reclaimable": false,
            "name": "The Desert Dungeon Prequest",
            "difficulty": 2
        }),
        new QuestNameBase(179, <QuestNameModel>{
            "npc": "Snake Jar",
            "dialogueIndex": 16,
            "internalName": "Snake_Jar4",
            "reclaimable": false,
            "name": "A Noob, served Medium Rare!",
            "difficulty": 2
        }),
        new QuestNameBase(180, <QuestNameModel>{
            "npc": "Whattso",
            "dialogueIndex": 7,
            "internalName": "Whattso3",
            "reclaimable": false,
            "name": "Bobbin' Bobbers",
            "difficulty": 4
        }),
        new QuestNameBase(181, <QuestNameModel>{
            "npc": "Whattso",
            "dialogueIndex": 10,
            "internalName": "Whattso4",
            "reclaimable": false,
            "name": "The Biggest Fish in the Sea...?",
            "difficulty": 6
        }),
        new QuestNameBase(182, <QuestNameModel>{
            "npc": "Goldric",
            "dialogueIndex": 24,
            "internalName": "Goldric6",
            "reclaimable": false,
            "name": "Dont lay a finger on my Sheepies!!!",
            "difficulty": 4
        }),
        new QuestNameBase(183, <QuestNameModel>{
            "npc": "Loominadi",
            "dialogueIndex": 15,
            "internalName": "Loominadi4",
            "reclaimable": false,
            "name": "The Mummy of Mystery",
            "difficulty": 7
        }),
        new QuestNameBase(184, <QuestNameModel>{
            "npc": "Djonnut",
            "dialogueIndex": 13,
            "internalName": "Djonnut3",
            "reclaimable": false,
            "name": "The Blue New World",
            "difficulty": 4
        }),
        new QuestNameBase(185, <QuestNameModel>{
            "npc": "Wellington",
            "dialogueIndex": 15,
            "internalName": "Wellington4",
            "reclaimable": false,
            "name": "Puzzles and Math, a Winning Combination!",
            "difficulty": 5
        }),
        new QuestNameBase(186, <QuestNameModel>{
            "npc": "Scubidew",
            "dialogueIndex": 11,
            "internalName": "Scubidew3",
            "reclaimable": false,
            "name": "A Normal Quest.",
            "difficulty": 1
        }),
        new QuestNameBase(187, <QuestNameModel>{
            "npc": "Fishpaste97",
            "dialogueIndex": 8,
            "internalName": "Fishpaste972",
            "reclaimable": false,
            "name": "Can you do the Can Can?",
            "difficulty": 4
        }),
        new QuestNameBase(188, <QuestNameModel>{
            "npc": "Cactolyte",
            "dialogueIndex": 5,
            "internalName": "Cactolyte1",
            "reclaimable": false,
            "name": "Super Skillage",
            "difficulty": 4
        }),
        new QuestNameBase(189, <QuestNameModel>{
            "npc": "Cactolyte",
            "dialogueIndex": 8,
            "internalName": "Cactolyte2",
            "reclaimable": false,
            "name": "Top Skillage",
            "difficulty": 6
        }),
        new QuestNameBase(190, <QuestNameModel>{
            "npc": "Cactolyte",
            "dialogueIndex": 11,
            "internalName": "Cactolyte3",
            "reclaimable": false,
            "name": "Peanut De-Aging",
            "difficulty": 5
        }),
        new QuestNameBase(191, <QuestNameModel>{
            "npc": "Cactolyte",
            "dialogueIndex": 15,
            "internalName": "Cactolyte4",
            "reclaimable": true,
            "name": "Maestro! The Stro! Mman!",
            "difficulty": 1
        }),
        new QuestNameBase(192, <QuestNameModel>{
            "npc": "Coastiolyte",
            "dialogueIndex": 2,
            "internalName": "Coastiolyte1",
            "reclaimable": false,
            "name": "Cooler than a Cooler!",
            "difficulty": 2
        }),
        new QuestNameBase(193, <QuestNameModel>{
            "npc": "Coastiolyte",
            "dialogueIndex": 5,
            "internalName": "Coastiolyte2",
            "reclaimable": false,
            "name": "Vibe Check",
            "difficulty": 2
        }),
        new QuestNameBase(194, <QuestNameModel>{
            "npc": "Walupiggy",
            "dialogueIndex": 1,
            "internalName": "Walupiggy1",
            "reclaimable": false,
            "name": "Treasure Hunt 1",
            "difficulty": 2
        }),
        new QuestNameBase(195, <QuestNameModel>{
            "npc": "Walupiggy",
            "dialogueIndex": 4,
            "internalName": "Walupiggy2",
            "reclaimable": false,
            "name": "Treasure Hunt 2",
            "difficulty": 3
        }),
        new QuestNameBase(196, <QuestNameModel>{
            "npc": "Walupiggy",
            "dialogueIndex": 7,
            "internalName": "Walupiggy3",
            "reclaimable": false,
            "name": "Treasure Hunt 3",
            "difficulty": 4
        }),
        new QuestNameBase(197, <QuestNameModel>{
            "npc": "Walupiggy",
            "dialogueIndex": 10,
            "internalName": "Walupiggy4",
            "reclaimable": false,
            "name": "Treasure Hunt 4",
            "difficulty": 5
        }),
        new QuestNameBase(198, <QuestNameModel>{
            "npc": "Toadstall",
            "dialogueIndex": 4,
            "internalName": "Toadstall1",
            "reclaimable": false,
            "name": "Creating a Party!",
            "difficulty": 1
        }),
        new QuestNameBase(199, <QuestNameModel>{
            "npc": "Toadstall",
            "dialogueIndex": 7,
            "internalName": "Toadstall2",
            "reclaimable": false,
            "name": "Bigger Party Better Party!",
            "difficulty": 1
        }),
        new QuestNameBase(200, <QuestNameModel>{
            "npc": "Toadstall",
            "dialogueIndex": 10,
            "internalName": "Toadstall3",
            "reclaimable": false,
            "name": "Bother the Frogger!",
            "difficulty": 1
        }),
        new QuestNameBase(201, <QuestNameModel>{
            "npc": "Gangster Gus",
            "dialogueIndex": 2,
            "internalName": "Gangster_Gus1",
            "reclaimable": false,
            "name": "Plunderin Down Yonder",
            "difficulty": 1
        }),
        new QuestNameBase(202, <QuestNameModel>{
            "npc": "Gangster Gus",
            "dialogueIndex": 5,
            "internalName": "Gangster_Gus2",
            "reclaimable": false,
            "name": "Perfect Progress Score",
            "difficulty": 3
        }),
        new QuestNameBase(203, <QuestNameModel>{
            "npc": "Gangster Gus",
            "dialogueIndex": 10,
            "internalName": "Gangster_Gus3",
            "reclaimable": false,
            "name": "Sanke Revival Denial",
            "difficulty": 5
        }),
        new QuestNameBase(204, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 3,
            "internalName": "Falloween_Pumpkin1",
            "reclaimable": false,
            "name": "The Spookyness",
            "difficulty": 1
        }),
        new QuestNameBase(205, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 6,
            "internalName": "Falloween_Pumpkin2",
            "reclaimable": false,
            "name": "The Scaryness",
            "difficulty": 3
        }),
        new QuestNameBase(206, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 9,
            "internalName": "Falloween_Pumpkin3",
            "reclaimable": false,
            "name": "The Horroriness",
            "difficulty": 5
        }),
        new QuestNameBase(207, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 12,
            "internalName": "Falloween_Pumpkin4",
            "reclaimable": false,
            "name": "The Booeyness",
            "difficulty": 7
        }),
        new QuestNameBase(208, <QuestNameModel>{
            "npc": "Falloween Pumpkin",
            "dialogueIndex": 15,
            "internalName": "Falloween_Pumpkin5",
            "reclaimable": false,
            "name": "The Afterparty",
            "difficulty": 7
        }),
        new QuestNameBase(209, <QuestNameModel>{
            "npc": "Lonely Hunter",
            "dialogueIndex": 8,
            "internalName": "Lonely_Hunter3",
            "reclaimable": false,
            "name": "Opening Chests",
            "difficulty": 4
        }),
        new QuestNameBase(210, <QuestNameModel>{
            "npc": "Snouts",
            "dialogueIndex": 16,
            "internalName": "Snouts4",
            "reclaimable": false,
            "name": "Mana Plox",
            "difficulty": 5
        }),
        new QuestNameBase(211, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 25,
            "internalName": "Hoggindaz6",
            "reclaimable": false,
            "name": "Voter Recognition",
            "difficulty": 3
        }),
        new QuestNameBase(212, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 28,
            "internalName": "Hoggindaz7",
            "reclaimable": false,
            "name": "Voter Appeasement",
            "difficulty": 5
        }),
        new QuestNameBase(213, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 31,
            "internalName": "Hoggindaz8",
            "reclaimable": false,
            "name": "Voter Apathy",
            "difficulty": 6
        }),
        new QuestNameBase(214, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 36,
            "internalName": "Hoggindaz9",
            "reclaimable": false,
            "name": "Chizoar No More",
            "difficulty": 5
        }),
        new QuestNameBase(215, <QuestNameModel>{
            "npc": "Hoggindaz",
            "dialogueIndex": 39,
            "internalName": "Hoggindaz10",
            "reclaimable": false,
            "name": "The Fresh Prince of the Tundra",
            "difficulty": 10
        }),
        new QuestNameBase(216, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 3,
            "internalName": "Shuvelle1",
            "reclaimable": false,
            "name": "Mayoral Luck",
            "difficulty": 3
        }),
        new QuestNameBase(217, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 6,
            "internalName": "Shuvelle2",
            "reclaimable": false,
            "name": "Mayoral Skill",
            "difficulty": 4
        }),
        new QuestNameBase(218, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 9,
            "internalName": "Shuvelle3",
            "reclaimable": false,
            "name": "Mayoral Sack Size",
            "difficulty": 6
        }),
        new QuestNameBase(219, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 12,
            "internalName": "Shuvelle4",
            "reclaimable": true,
            "name": "Mayoral Movie Taste",
            "difficulty": 5
        }),
        new QuestNameBase(220, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 15,
            "internalName": "Shuvelle5",
            "reclaimable": false,
            "name": "Diggy Hole!",
            "difficulty": 3
        }),
        new QuestNameBase(221, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 18,
            "internalName": "Shuvelle6",
            "reclaimable": false,
            "name": "Diggy Diggy Hole!",
            "difficulty": 4
        }),
        new QuestNameBase(222, <QuestNameModel>{
            "npc": "Shuvelle",
            "dialogueIndex": 21,
            "internalName": "Shuvelle7",
            "reclaimable": false,
            "name": "Dig Diggily Diggy Dig Dig Hole!",
            "difficulty": 5
        }),
        new QuestNameBase(223, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 3,
            "internalName": "Yondergreen1",
            "reclaimable": false,
            "name": "Infrastructure Plan",
            "difficulty": 2
        }),
        new QuestNameBase(224, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 6,
            "internalName": "Yondergreen2",
            "reclaimable": false,
            "name": "Economic Policy",
            "difficulty": 3
        }),
        new QuestNameBase(225, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 9,
            "internalName": "Yondergreen3",
            "reclaimable": false,
            "name": "Stance on Big Tech",
            "difficulty": 4
        }),
        new QuestNameBase(226, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 12,
            "internalName": "Yondergreen4",
            "reclaimable": true,
            "name": "Legislative Action",
            "difficulty": 5
        }),
        new QuestNameBase(227, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 16,
            "internalName": "Yondergreen5",
            "reclaimable": false,
            "name": "No Snapping Contract",
            "difficulty": 2
        }),
        new QuestNameBase(228, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 19,
            "internalName": "Yondergreen6",
            "reclaimable": false,
            "name": "Keep Away Contract",
            "difficulty": 4
        }),
        new QuestNameBase(229, <QuestNameModel>{
            "npc": "Yondergreen",
            "dialogueIndex": 22,
            "internalName": "Yondergreen7",
            "reclaimable": false,
            "name": "Ad Solidarity Contract",
            "difficulty": 7
        }),
        new QuestNameBase(230, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 2,
            "internalName": "Bill_Brr1",
            "reclaimable": false,
            "name": "Fairly Odd Damage",
            "difficulty": 4
        }),
        new QuestNameBase(231, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 5,
            "internalName": "Bill_Brr2",
            "reclaimable": false,
            "name": "Laughin' Amphibian",
            "difficulty": 2
        }),
        new QuestNameBase(232, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 9,
            "internalName": "Bill_Brr3",
            "reclaimable": false,
            "name": "The Spores are a Bore",
            "difficulty": 3
        }),
        new QuestNameBase(233, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 12,
            "internalName": "Bill_Brr4",
            "reclaimable": true,
            "name": "Coin Shenanigans",
            "difficulty": 3
        }),
        new QuestNameBase(234, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 15,
            "internalName": "Bill_Brr5",
            "reclaimable": false,
            "name": "Have a Candy",
            "difficulty": 3
        }),
        new QuestNameBase(235, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 18,
            "internalName": "Bill_Brr6",
            "reclaimable": false,
            "name": "Duckin' and Shatterin'",
            "difficulty": 5
        }),
        new QuestNameBase(236, <QuestNameModel>{
            "npc": "Bill Brr",
            "dialogueIndex": 21,
            "internalName": "Bill_Brr7",
            "reclaimable": false,
            "name": "Hatin' on the Green One",
            "difficulty": 8
        }),
        new QuestNameBase(237, <QuestNameModel>{
            "npc": "Bellows",
            "dialogueIndex": 1,
            "internalName": "Bellows1",
            "reclaimable": false,
            "name": "Poking Some Eyes Out",
            "difficulty": 2
        }),
        new QuestNameBase(238, <QuestNameModel>{
            "npc": "Bellows",
            "dialogueIndex": 4,
            "internalName": "Bellows2",
            "reclaimable": false,
            "name": "Eyexperience",
            "difficulty": 5
        }),
        new QuestNameBase(239, <QuestNameModel>{
            "npc": "Bellows",
            "dialogueIndex": 7,
            "internalName": "Bellows3",
            "reclaimable": false,
            "name": "Veyebing",
            "difficulty": 4
        }),
        new QuestNameBase(240, <QuestNameModel>{
            "npc": "Bellows",
            "dialogueIndex": 10,
            "internalName": "Bellows4",
            "reclaimable": false,
            "name": "Optometric Hoarder",
            "difficulty": 6
        }),
        new QuestNameBase(241, <QuestNameModel>{
            "npc": "Crystalswine",
            "dialogueIndex": 6,
            "internalName": "Crystalswine4",
            "reclaimable": false,
            "name": "Melting the Snakes",
            "difficulty": 4
        }),
        new QuestNameBase(242, <QuestNameModel>{
            "npc": "Crystalswine",
            "dialogueIndex": 9,
            "internalName": "Crystalswine5",
            "reclaimable": false,
            "name": "Sunrunning to Chizoar",
            "difficulty": 6
        }),
        new QuestNameBase(243, <QuestNameModel>{
            "npc": "Crystalswine",
            "dialogueIndex": 12,
            "internalName": "Crystalswine6",
            "reclaimable": false,
            "name": "Global Warming",
            "difficulty": 7
        }),
        new QuestNameBase(244, <QuestNameModel>{
            "npc": "Worldo",
            "dialogueIndex": 4,
            "internalName": "Worldo1",
            "reclaimable": false,
            "name": "Odd Jobs for Cold Hard Cash",
            "difficulty": 3
        }),
        new QuestNameBase(245, <QuestNameModel>{
            "npc": "Worldo",
            "dialogueIndex": 7,
            "internalName": "Worldo2",
            "reclaimable": false,
            "name": "Can't Guard if you're Dead!",
            "difficulty": 6
        }),
        new QuestNameBase(246, <QuestNameModel>{
            "npc": "Giftmas Blobulyte",
            "dialogueIndex": 11,
            "internalName": "Giftmas_Blobulyte3",
            "reclaimable": false,
            "name": "Giftmas Time!",
            "difficulty": 2
        }),
        new QuestNameBase(247, <QuestNameModel>{
            "npc": "Carpenter Cardinal",
            "dialogueIndex": 1,
            "internalName": "Carpenter_Cardinal1",
            "reclaimable": false,
            "name": "Restoring Power, once again, to a Portal",
            "difficulty": 8
        }),
        new QuestNameBase(248, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 3,
            "internalName": "Gobo1",
            "reclaimable": false,
            "name": "Breeding in Outer Space",
            "difficulty": 1
        }),
        new QuestNameBase(249, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 6,
            "internalName": "Gobo2",
            "reclaimable": false,
            "name": "Intense Mob Fighting",
            "difficulty": 1
        }),
        new QuestNameBase(250, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 9,
            "internalName": "Gobo3",
            "reclaimable": false,
            "name": "Squirrel Tactics",
            "difficulty": 1
        }),
        new QuestNameBase(251, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 12,
            "internalName": "Gobo4",
            "reclaimable": false,
            "name": "Spicy Cooking",
            "difficulty": 1
        }),
        new QuestNameBase(252, <QuestNameModel>{
            "npc": "Gobo",
            "dialogueIndex": 16,
            "internalName": "Gobo5",
            "reclaimable": false,
            "name": "Lab Experimentation, Ft. You",
            "difficulty": 1
        }),
        new QuestNameBase(253, <QuestNameModel>{
            "npc": "Oinkin",
            "dialogueIndex": 2,
            "internalName": "Oinkin1",
            "reclaimable": true,
            "name": "Filling the Menu",
            "difficulty": 1
        }),
        new QuestNameBase(254, <QuestNameModel>{
            "npc": "Oinkin",
            "dialogueIndex": 5,
            "internalName": "Oinkin2",
            "reclaimable": true,
            "name": "Diner Deliverer",
            "difficulty": 1
        }),
        new QuestNameBase(255, <QuestNameModel>{
            "npc": "Oinkin",
            "dialogueIndex": 8,
            "internalName": "Oinkin3",
            "reclaimable": true,
            "name": "Recipe for Fattening Pastry",
            "difficulty": 1
        }),
        new QuestNameBase(256, <QuestNameModel>{
            "npc": "Capital P",
            "dialogueIndex": 2,
            "internalName": "Capital_P1",
            "reclaimable": true,
            "name": "Right side wrong side!",
            "difficulty": 3
        }),
        new QuestNameBase(257, <QuestNameModel>{
            "npc": "Capital P",
            "dialogueIndex": 5,
            "internalName": "Capital_P2",
            "reclaimable": true,
            "name": "No room on the Dance Floor!",
            "difficulty": 4
        }),
        new QuestNameBase(258, <QuestNameModel>{
            "npc": "Capital P",
            "dialogueIndex": 8,
            "internalName": "Capital_P3",
            "reclaimable": true,
            "name": "Everybody move it move it!",
            "difficulty": 6
        }),
        new QuestNameBase(259, <QuestNameModel>{
            "npc": "Blobbo",
            "dialogueIndex": 1,
            "internalName": "Blobbo1",
            "reclaimable": false,
            "name": "A Honker Took mah Baby!",
            "difficulty": 4
        }),
        new QuestNameBase(260, <QuestNameModel>{
            "npc": "Blobbo",
            "dialogueIndex": 4,
            "internalName": "Blobbo2",
            "reclaimable": false,
            "name": "Glitter Critter",
            "difficulty": 5
        }),
        new QuestNameBase(261, <QuestNameModel>{
            "npc": "Nebula Neddy",
            "dialogueIndex": 2,
            "internalName": "Nebula_Neddy1",
            "reclaimable": false,
            "name": "Task Requirement Affirmative",
            "difficulty": 4
        }),
        new QuestNameBase(262, <QuestNameModel>{
            "npc": "Eliteus",
            "dialogueIndex": 2,
            "internalName": "Eliteus1",
            "reclaimable": false,
            "name": "The Greenie Gucci Gang",
            "difficulty": 5
        }),
        new QuestNameBase(263, <QuestNameModel>{
            "npc": "Eliteus",
            "dialogueIndex": 4,
            "internalName": "Eliteus2",
            "reclaimable": false,
            "name": "Elite Class for the Elites in Class",
            "difficulty": 5
        }),
        new QuestNameBase(264, <QuestNameModel>{
            "npc": "Slargon",
            "dialogueIndex": 3,
            "internalName": "Slargon1",
            "reclaimable": false,
            "name": "Shut up the Namecallers!",
            "difficulty": 2
        }),
        new QuestNameBase(265, <QuestNameModel>{
            "npc": "Slargon",
            "dialogueIndex": 6,
            "internalName": "Slargon2",
            "reclaimable": false,
            "name": "Smack the meanies!",
            "difficulty": 4
        }),
        new QuestNameBase(266, <QuestNameModel>{
            "npc": "Slargon",
            "dialogueIndex": 9,
            "internalName": "Slargon3",
            "reclaimable": false,
            "name": "Mess with the Misters!",
            "difficulty": 5
        }),
        new QuestNameBase(267, <QuestNameModel>{
            "npc": "Slargon",
            "dialogueIndex": 12,
            "internalName": "Slargon4",
            "reclaimable": false,
            "name": "Assert Dominance over the Meek!",
            "difficulty": 7
        }),
        new QuestNameBase(268, <QuestNameModel>{
            "npc": "Pirate Porkchop",
            "dialogueIndex": 2,
            "internalName": "Pirate_Porkchop1",
            "reclaimable": true,
            "name": "Bring me the Booty",
            "difficulty": 2
        }),
        new QuestNameBase(269, <QuestNameModel>{
            "npc": "Pirate Porkchop",
            "dialogueIndex": 5,
            "internalName": "Pirate_Porkchop2",
            "reclaimable": true,
            "name": "Sailing for some Sparks",
            "difficulty": 3
        }),
        new QuestNameBase(270, <QuestNameModel>{
            "npc": "Pirate Porkchop",
            "dialogueIndex": 8,
            "internalName": "Pirate_Porkchop3",
            "reclaimable": true,
            "name": "Seeking Treasure Shrooms",
            "difficulty": 6
        }),
        new QuestNameBase(271, <QuestNameModel>{
            "npc": "Pirate Porkchop",
            "dialogueIndex": 11,
            "internalName": "Pirate_Porkchop4",
            "reclaimable": true,
            "name": "Ye finest treasure at once!",
            "difficulty": 8
        }),
        new QuestNameBase(272, <QuestNameModel>{
            "npc": "Poigu",
            "dialogueIndex": 1,
            "internalName": "Poigu1",
            "reclaimable": true,
            "name": "Think twice speak once",
            "difficulty": 3
        }),
        new QuestNameBase(273, <QuestNameModel>{
            "npc": "Poigu",
            "dialogueIndex": 4,
            "internalName": "Poigu2",
            "reclaimable": true,
            "name": "Speak from the heart not the mind",
            "difficulty": 5
        }),
        new QuestNameBase(274, <QuestNameModel>{
            "npc": "Poigu",
            "dialogueIndex": 7,
            "internalName": "Poigu3",
            "reclaimable": false,
            "name": "Learn the Language of the Universe",
            "difficulty": 8
        }),
        new QuestNameBase(275, <QuestNameModel>{
            "npc": "Muhmuguh",
            "dialogueIndex": 2,
            "internalName": "Muhmuguh1",
            "reclaimable": false,
            "name": "Wave after wave slowly Sailing",
            "difficulty": 1
        }),
        new QuestNameBase(276, <QuestNameModel>{
            "npc": "Muhmuguh",
            "dialogueIndex": 6,
            "internalName": "Muhmuguh2",
            "reclaimable": false,
            "name": "Rising up and Growing as a Gamer",
            "difficulty": 1
        }),
        new QuestNameBase(277, <QuestNameModel>{
            "npc": "Muhmuguh",
            "dialogueIndex": 10,
            "internalName": "Muhmuguh3",
            "reclaimable": false,
            "name": "Learn the Language of the Universe",
            "difficulty": 2
        }),
        new QuestNameBase(278, <QuestNameModel>{
            "npc": "Lava Larry",
            "dialogueIndex": 2,
            "internalName": "Lava_Larry1",
            "reclaimable": false,
            "name": "W5 Task Req Check",
            "difficulty": 4
        }),
        new QuestNameBase(279, <QuestNameModel>{
            "npc": "Rift Ripper",
            "dialogueIndex": 4,
            "internalName": "Rift_Ripper1",
            "reclaimable": false,
            "name": "Entering The Rift...",
            "difficulty": 3
        }),
        new QuestNameBase(280, <QuestNameModel>{
            "npc": "Nebulyte",
            "dialogueIndex": 3,
            "internalName": "Nebulyte1",
            "reclaimable": false,
            "name": "Species Slayer",
            "difficulty": 7
        }),
        new QuestNameBase(281, <QuestNameModel>{
            "npc": "Nebulyte",
            "dialogueIndex": 6,
            "internalName": "Nebulyte2",
            "reclaimable": false,
            "name": "Chizoar Slayer",
            "difficulty": 7
        }),
        new QuestNameBase(282, <QuestNameModel>{
            "npc": "Nebulyte",
            "dialogueIndex": 9,
            "internalName": "Nebulyte3",
            "reclaimable": false,
            "name": "Oh Geez Lets Not Think About This One...",
            "difficulty": 7
        }),
        new QuestNameBase(283, <QuestNameModel>{
            "npc": "Nebulyte",
            "dialogueIndex": 12,
            "internalName": "Nebulyte4",
            "reclaimable": true,
            "name": "VMAN ACHIEVED!",
            "difficulty": 1
        }),
        new QuestNameBase(284, <QuestNameModel>{
            "npc": "Bubbulyte",
            "dialogueIndex": 2,
            "internalName": "Bubbulyte1",
            "reclaimable": false,
            "name": "Spring Splendor",
            "difficulty": 5
        }),
        new QuestNameBase(285, <QuestNameModel>{
            "npc": "Tired Mole",
            "dialogueIndex": 2,
            "internalName": "Tired_Mole1",
            "reclaimable": false,
            "name": "Establishing Order among Molekind",
            "difficulty": 3
        }),
        new QuestNameBase(286, <QuestNameModel>{
            "npc": "Tired Mole",
            "dialogueIndex": 5,
            "internalName": "Tired_Mole2",
            "reclaimable": false,
            "name": "Like taking Keys from a Crawler",
            "difficulty": 5
        }),
        new QuestNameBase(287, <QuestNameModel>{
            "npc": "Tired Mole",
            "dialogueIndex": 8,
            "internalName": "Tired_Mole3",
            "reclaimable": false,
            "name": "Divine Endeavor",
            "difficulty": 10
        }),
        new QuestNameBase(288, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 2,
            "internalName": "Omar_Da_Ogar1",
            "reclaimable": false,
            "name": "Helping Omar",
            "difficulty": 2
        }),
        new QuestNameBase(289, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 5,
            "internalName": "Omar_Da_Ogar2",
            "reclaimable": false,
            "name": "Helping Omar Again",
            "difficulty": 3
        }),
        new QuestNameBase(290, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 8,
            "internalName": "Omar_Da_Ogar3",
            "reclaimable": false,
            "name": "Helping Omar A 3rd Time",
            "difficulty": 4
        }),
        new QuestNameBase(291, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 11,
            "internalName": "Omar_Da_Ogar4",
            "reclaimable": false,
            "name": "Helping Omar Some More",
            "difficulty": 5
        }),
        new QuestNameBase(292, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 14,
            "internalName": "Omar_Da_Ogar5",
            "reclaimable": false,
            "name": "Helping Omar Yet Again Deja Vu",
            "difficulty": 6
        }),
        new QuestNameBase(293, <QuestNameModel>{
            "npc": "Omar Da Ogar",
            "dialogueIndex": 17,
            "internalName": "Omar_Da_Ogar6",
            "reclaimable": false,
            "name": "Helping Omar For the Final Time",
            "difficulty": 7
        }),
        new QuestNameBase(294, <QuestNameModel>{
            "npc": "Monolith",
            "dialogueIndex": 1,
            "internalName": "Monolith1",
            "reclaimable": false,
            "name": "Surface Level Jealousy",
            "difficulty": 2
        }),
        new QuestNameBase(295, <QuestNameModel>{
            "npc": "Monolith",
            "dialogueIndex": 4,
            "internalName": "Monolith2",
            "reclaimable": true,
            "name": "Onyx Statue Crafting",
            "difficulty": 6
        }),
        new QuestNameBase(296, <QuestNameModel>{
            "npc": "Monolith",
            "dialogueIndex": 7,
            "internalName": "Monolith3",
            "reclaimable": false,
            "name": "A Lack of Modesty",
            "difficulty": 9
        }),
        new QuestNameBase(297, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 4,
            "internalName": "Royal_Worm1",
            "reclaimable": false,
            "name": "Let the Tails Hit the Floor",
            "difficulty": 2
        }),
        new QuestNameBase(298, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 7,
            "internalName": "Royal_Worm2",
            "reclaimable": false,
            "name": "Bothering Mutants",
            "difficulty": 4
        }),
        new QuestNameBase(299, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 10,
            "internalName": "Royal_Worm3",
            "reclaimable": false,
            "name": "Royal Score",
            "difficulty": 5
        }),
        new QuestNameBase(300, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 13,
            "internalName": "Royal_Worm4",
            "reclaimable": false,
            "name": "Downfall of the Hammer Things",
            "difficulty": 4
        }),
        new QuestNameBase(301, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 16,
            "internalName": "Royal_Worm5",
            "reclaimable": false,
            "name": "Kickin' the Can",
            "difficulty": 6
        }),
        new QuestNameBase(302, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 19,
            "internalName": "Royal_Worm6",
            "reclaimable": false,
            "name": "A Royal Gift",
            "difficulty": 7
        }),
        new QuestNameBase(303, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 22,
            "internalName": "Royal_Worm7",
            "reclaimable": false,
            "name": "Bossin' the Boss",
            "difficulty": 8
        }),
        new QuestNameBase(304, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 28,
            "internalName": "Royal_Worm8",
            "reclaimable": false,
            "name": "Normie Bidding",
            "difficulty": 7
        }),
        new QuestNameBase(305, <QuestNameModel>{
            "npc": "Royal Worm",
            "dialogueIndex": 32,
            "internalName": "Royal_Worm9",
            "reclaimable": false,
            "name": "Royal Bidding",
            "difficulty": 10
        }),
        new QuestNameBase(306, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 2,
            "internalName": "Lafu_Shi1",
            "reclaimable": false,
            "name": "Seed Planting",
            "difficulty": 1
        }),
        new QuestNameBase(307, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 5,
            "internalName": "Lafu_Shi2",
            "reclaimable": false,
            "name": "Visiting the Farmer's Market",
            "difficulty": 1
        }),
        new QuestNameBase(308, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 8,
            "internalName": "Lafu_Shi3",
            "reclaimable": false,
            "name": "Climbing the Ninja Hotel",
            "difficulty": 1
        }),
        new QuestNameBase(309, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 11,
            "internalName": "Lafu_Shi4",
            "reclaimable": false,
            "name": "Emporium Investing",
            "difficulty": 1
        }),
        new QuestNameBase(310, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 14,
            "internalName": "Lafu_Shi5",
            "reclaimable": false,
            "name": "Summoning Debut",
            "difficulty": 1
        }),
        new QuestNameBase(311, <QuestNameModel>{
            "npc": "Lafu Shi",
            "dialogueIndex": 17,
            "internalName": "Lafu_Shi6",
            "reclaimable": false,
            "name": "Essence Juicing",
            "difficulty": 1
        }),
        new QuestNameBase(312, <QuestNameModel>{
            "npc": "Hoov",
            "dialogueIndex": 2,
            "internalName": "Hoov1",
            "reclaimable": true,
            "name": "Sneak Dropout",
            "difficulty": 1
        }),
        new QuestNameBase(313, <QuestNameModel>{
            "npc": "Hoov",
            "dialogueIndex": 5,
            "internalName": "Hoov2",
            "reclaimable": true,
            "name": "Stealth Check 1 2 3",
            "difficulty": 3
        }),
        new QuestNameBase(314, <QuestNameModel>{
            "npc": "Hoov",
            "dialogueIndex": 8,
            "internalName": "Hoov3",
            "reclaimable": false,
            "name": "Sneak Registration",
            "difficulty": 5
        }),
        new QuestNameBase(315, <QuestNameModel>{
            "npc": "Hoov",
            "dialogueIndex": 11,
            "internalName": "Hoov4",
            "reclaimable": false,
            "name": "Sneak Graduate",
            "difficulty": 8
        }),
        new QuestNameBase(316, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 2,
            "internalName": "Woodlin_Elder1",
            "reclaimable": false,
            "name": "Portal Issues",
            "difficulty": 2
        }),
        new QuestNameBase(317, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 5,
            "internalName": "Woodlin_Elder2",
            "reclaimable": false,
            "name": "Big Lock Picking",
            "difficulty": 3
        }),
        new QuestNameBase(318, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 8,
            "internalName": "Woodlin_Elder3",
            "reclaimable": false,
            "name": "Fiddy",
            "difficulty": 1
        }),
        new QuestNameBase(319, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 11,
            "internalName": "Woodlin_Elder4",
            "reclaimable": false,
            "name": "Hunned Fiddy",
            "difficulty": 4
        }),
        new QuestNameBase(320, <QuestNameModel>{
            "npc": "Woodlin Elder",
            "dialogueIndex": 14,
            "internalName": "Woodlin_Elder5",
            "reclaimable": false,
            "name": "Triple Tre",
            "difficulty": 7
        }),
        new QuestNameBase(321, <QuestNameModel>{
            "npc": "Sussy Gene",
            "dialogueIndex": 3,
            "internalName": "Sussy_Gene1",
            "reclaimable": true,
            "name": "Goofin' Around",
            "difficulty": 3
        }),
        new QuestNameBase(322, <QuestNameModel>{
            "npc": "Sussy Gene",
            "dialogueIndex": 6,
            "internalName": "Sussy_Gene2",
            "reclaimable": true,
            "name": "Messin' Around",
            "difficulty": 5
        }),
        new QuestNameBase(323, <QuestNameModel>{
            "npc": "Sussy Gene",
            "dialogueIndex": 9,
            "internalName": "Sussy_Gene3",
            "reclaimable": true,
            "name": "Loiterin' Around",
            "difficulty": 8
        }),
        new QuestNameBase(324, <QuestNameModel>{
            "npc": "Spirit Sungmin",
            "dialogueIndex": 2,
            "internalName": "Spirit_Sungmin1",
            "reclaimable": false,
            "name": "Mind, Body, Soul, Tasks",
            "difficulty": 5
        }),
        new QuestNameBase(325, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 25,
            "internalName": "Centurion6",
            "reclaimable": false,
            "name": "Centurio Rank",
            "difficulty": 6
        }),
        new QuestNameBase(326, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 28,
            "internalName": "Centurion7",
            "reclaimable": false,
            "name": "Legatus Rank",
            "difficulty": 7
        }),
        new QuestNameBase(327, <QuestNameModel>{
            "npc": "Centurion",
            "dialogueIndex": 31,
            "internalName": "Centurion8",
            "reclaimable": false,
            "name": "Glorious Gladiator",
            "difficulty": 9
        }),
        new QuestNameBase(328, <QuestNameModel>{
            "npc": "Masterius",
            "dialogueIndex": 2,
            "internalName": "Masterius1",
            "reclaimable": false,
            "name": "Mastering the Vibe Check",
            "difficulty": 5
        }),
        new QuestNameBase(329, <QuestNameModel>{
            "npc": "Masterius",
            "dialogueIndex": 4,
            "internalName": "Masterius2",
            "reclaimable": false,
            "name": "Mastering the Class",
            "difficulty": 5
        }),
        new QuestNameBase(330, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 3,
            "internalName": "Potti1",
            "reclaimable": false,
            "name": "First Showdown...",
            "difficulty": 5
        }),
        new QuestNameBase(331, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 6,
            "internalName": "Potti2",
            "reclaimable": false,
            "name": "Castle Cleanup",
            "difficulty": 6
        }),
        new QuestNameBase(332, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 9,
            "internalName": "Potti3",
            "reclaimable": false,
            "name": "Glory to the Crop Depot",
            "difficulty": 6
        }),
        new QuestNameBase(333, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 12,
            "internalName": "Potti4",
            "reclaimable": false,
            "name": "Star Master",
            "difficulty": 7
        }),
        new QuestNameBase(334, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 15,
            "internalName": "Potti5",
            "reclaimable": false,
            "name": "15 Time Champion",
            "difficulty": 8
        }),
        new QuestNameBase(335, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 18,
            "internalName": "Potti6",
            "reclaimable": false,
            "name": "Armor of the Gods",
            "difficulty": 9
        }),
        new QuestNameBase(336, <QuestNameModel>{
            "npc": "Potti",
            "dialogueIndex": 21,
            "internalName": "Potti7",
            "reclaimable": false,
            "name": "Spirit of the Hero",
            "difficulty": 8
        }),
        new QuestNameBase(337, <QuestNameModel>{
            "npc": "Sad Urie",
            "dialogueIndex": 4,
            "internalName": "Sad_Urie1",
            "reclaimable": true,
            "name": "Urie Wants to be a Millionaire",
            "difficulty": 7
        }),
        new QuestNameBase(338, <QuestNameModel>{
            "npc": "Snootie",
            "dialogueIndex": 2,
            "internalName": "Snootie1",
            "reclaimable": true,
            "name": "Lost Possum",
            "difficulty": 2
        }),
        new QuestNameBase(339, <QuestNameModel>{
            "npc": "Snootie",
            "dialogueIndex": 5,
            "internalName": "Snootie2",
            "reclaimable": true,
            "name": "Lost Amber",
            "difficulty": 4
        }),
        new QuestNameBase(340, <QuestNameModel>{
            "npc": "Snootie",
            "dialogueIndex": 8,
            "internalName": "Snootie3",
            "reclaimable": true,
            "name": "Lost Doll",
            "difficulty": 9
        }),
        new QuestNameBase(341, <QuestNameModel>{
            "npc": "Bloo Radley",
            "dialogueIndex": 1,
            "internalName": "Bloo_Radley1",
            "reclaimable": true,
            "name": "To Guide a Shypig",
            "difficulty": 2
        }),
        new QuestNameBase(342, <QuestNameModel>{
            "npc": "Bloo Radley",
            "dialogueIndex": 4,
            "internalName": "Bloo_Radley2",
            "reclaimable": true,
            "name": "The Hero's Journey",
            "difficulty": 4
        }),
        new QuestNameBase(343, <QuestNameModel>{
            "npc": "Toobus Goobus",
            "dialogueIndex": 4,
            "internalName": "Toobus_Goobus1",
            "reclaimable": false,
            "name": "TUNNEL EXPLORING",
            "difficulty": 2
        }),
        new QuestNameBase(344, <QuestNameModel>{
            "npc": "Toobus Goobus",
            "dialogueIndex": 7,
            "internalName": "Toobus_Goobus2",
            "reclaimable": false,
            "name": "FEAR HOLE! FEAR HOLE!",
            "difficulty": 1
        }),
        new QuestNameBase(345, <QuestNameModel>{
            "npc": "Toobus Goobus",
            "dialogueIndex": 10,
            "internalName": "Toobus_Goobus3",
            "reclaimable": false,
            "name": "READING CHALLENGE",
            "difficulty": 3
        }),
        new QuestNameBase(346, <QuestNameModel>{
            "npc": "Zenelith",
            "dialogueIndex": 1,
            "internalName": "Zenelith1",
            "reclaimable": true,
            "name": "1 Million Statues",
            "difficulty": 9
        }),
        new QuestNameBase(347, <QuestNameModel>{
            "npc": "Toobus Goobus",
            "dialogueIndex": 13,
            "internalName": "Toobus_Goobus4",
            "reclaimable": false,
            "name": "RESEARCH STUDIES",
            "difficulty": 1
        })    
]
}
