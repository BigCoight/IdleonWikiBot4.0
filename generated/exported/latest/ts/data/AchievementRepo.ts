import { AchievementModel } from '../model/achievementModel';

export class AchievementBase { constructor(public index: number, public data: AchievementModel) { } }



export const initAchievementRepo = () => {
    return [    
        new AchievementBase(0, <AchievementModel>{
            "name": "Learn 2 Forge",
            "quantity": 1,
            "description": "Get the mining certificate from Glumlee.",
            "rewards": "*STEAM EXCLUSIVE &*10 gems &*1hr time candy",
            "world": "Blunder Hills"
        }),
        new AchievementBase(1, <AchievementModel>{
            "name": "Another Me!",
            "quantity": 1,
            "description": "Create a 2nd character. Trust me, you wanna do this ASAP.",
            "rewards": "*STEAM EXCLUSIVE &*8 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(2, <AchievementModel>{
            "name": "Sleepy Gamer",
            "quantity": 1,
            "description": "Claim 100+ hours of AFK rewards.",
            "rewards": "*STEAM EXCLUSIVE &*5 gems &*1hr time candy",
            "world": "Blunder Hills"
        }),
        new AchievementBase(3, <AchievementModel>{
            "name": "Classy!",
            "quantity": 1,
            "description": "Choose one of the 3 starting classes from Promotheus.",
            "rewards": "*STEAM EXCLUSIVE &*18 gems &*2hr time candy",
            "world": "Blunder Hills"
        }),
        new AchievementBase(4, <AchievementModel>{
            "name": "Hitting the Mark",
            "quantity": 1,
            "description": "Chop 15 yellow sections in a row during the Choppin' Minigame.",
            "rewards": "{5% Chopping EXP for &all character",
            "world": "Blunder Hills"
        }),
        new AchievementBase(5, <AchievementModel>{
            "name": "Learn 2 Entertain",
            "quantity": 1,
            "description": "Get the golden jam from the Picnic Stowaway.",
            "rewards": "*STEAM EXCLUSIVE &*15 gems &*2hr time candy",
            "world": "Blunder Hills"
        }),
        new AchievementBase(6, <AchievementModel>{
            "name": "5 'hunned Copper",
            "quantity": 1,
            "description": "Have a stack of exactly 500 Copper Ore in your Storage Chest.",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(7, <AchievementModel>{
            "name": "Rookie Player",
            "quantity": 1,
            "description": "Reach level 20 on any character.",
            "rewards": "*STEAM EXCLUSIVE &*8 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(8, <AchievementModel>{
            "name": "1.5 Ki'log'grams",
            "quantity": 1,
            "description": "Have a stack of exactly 1500 Oak Logs in your Storage Chest.",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(9, <AchievementModel>{
            "name": "Small Savings",
            "quantity": 1,
            "description": "Save up 10000 coins.",
            "rewards": "*STEAM EXCLUSIVE &*8 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(10, <AchievementModel>{
            "name": "Copper Quipment",
            "quantity": 1,
            "description": "Equip the Copper Helmet and Copper Platebody",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(11, <AchievementModel>{
            "name": "The Sculpture Within",
            "quantity": 1,
            "description": "Buy the Sculpting Tools from the Blunder Hills town shop",
            "rewards": "*STEAM EXCLUSIVE &*10 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(12, <AchievementModel>{
            "name": "Card Collector",
            "quantity": 1,
            "description": "Collect 10 unique cards. They drop randomly from monsters!",
            "rewards": "*STEAM EXCLUSIVE &*8 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(13, <AchievementModel>{
            "name": "Do What You're Told",
            "quantity": 1,
            "description": "Complete 25 unique quests. Unique here means different, not interesting btw lol",
            "rewards": "*STEAM EXCLUSIVE &*8 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(14, <AchievementModel>{
            "name": "Learn 2 Translate",
            "quantity": 1,
            "description": "Get the scouting report from Stiltzcho, the friendly jungle leaf",
            "rewards": "*STEAM EXCLUSIVE &*20 gems &*2 '2hr time candy'",
            "world": "Blunder Hills"
        }),
        new AchievementBase(15, <AchievementModel>{
            "name": "Wode Together",
            "quantity": 250,
            "description": "Defeat 250 Wode Boards with at least 1 other party member",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(16, <AchievementModel>{
            "name": "2 Tons of Iron",
            "quantity": 1,
            "description": "Have a stack of exactly 2,000 Iron Ore in your Storage Chest.",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(17, <AchievementModel>{
            "name": "Giga Decimation",
            "quantity": 1,
            "description": "Defeat all Giga Frogs before any respawn.",
            "rewards": "*Encroaching Forest BG &for Title Screen",
            "world": "Blunder Hills"
        }),
        new AchievementBase(18, <AchievementModel>{
            "name": "Shut it Poochy",
            "quantity": 1,
            "description": "Defeat Amarok, the stone golem wolf of the Encroaching Forest.",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(19, <AchievementModel>{
            "name": "Average Player",
            "quantity": 1,
            "description": "Reach level 40 on any character",
            "rewards": "*STEAM EXCLUSIVE &*12 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(20, <AchievementModel>{
            "name": "Slimeicidal Endeavor",
            "quantity": 1,
            "description": "Defeat 25,000 slimes in total. This counts kills from all your characters!",
            "rewards": "*Jungle Background &for Title Screen",
            "world": "Blunder Hills"
        }),
        new AchievementBase(21, <AchievementModel>{
            "name": "Right to Bear Iron",
            "quantity": 1,
            "description": "Equip an Iron Helmet, Iron Chestplate, Iron Pants, and one Iron Tool.",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(22, <AchievementModel>{
            "name": "5-6 Pick up Sticks",
            "quantity": 1,
            "description": "Have a stack of exactly 20,000 Sticks in your Storage Chest.",
            "rewards": "*Tree Interior BG &for Title Screen",
            "world": "Blunder Hills"
        }),
        new AchievementBase(23, <AchievementModel>{
            "name": "20 Bundles of Jungle",
            "quantity": 1,
            "description": "Have a stack of exactly 20,000 Forest Fibers in your Storage Chest.",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(24, <AchievementModel>{
            "name": "Colosseum Contender",
            "quantity": 1,
            "description": "Get a score of 25,000 or more in the Dewdrop Colosseum.",
            "rewards": "*RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(25, <AchievementModel>{
            "name": "Crystal Beatdown",
            "quantity": 1,
            "description": "Defeat a Crystal monster, who have a 1 in 2000 chance of spawning when a monster dies.",
            "rewards": "*STEAM EXCLUSIVE &*8 gems &*2 '1hr time candy'",
            "world": "Blunder Hills"
        }),
        new AchievementBase(26, <AchievementModel>{
            "name": "Ten Trips of Gold",
            "quantity": 1,
            "description": "Have a stack of exactly 30,000 Gold Ore in your Storage Chest.",
            "rewards": "*Mining Cave Background &for Title Screen",
            "world": "Blunder Hills"
        }),
        new AchievementBase(27, <AchievementModel>{
            "name": "Minecart Maniac",
            "quantity": 1,
            "description": "Slam on a yellow ore vein in the Mining Minigame, which gives 3 points!",
            "rewards": "{5% Mining EXP Bonus &for all characters",
            "world": "Blunder Hills"
        }),
        new AchievementBase(28, <AchievementModel>{
            "name": "Spike Minigame Master",
            "quantity": 1,
            "description": "Get a score of 13 in the spike minigame. Remember to say 'If u love me let me go'",
            "rewards": "*STEAM EXCLUSIVE &*20 gems &*4hr Time Candy",
            "world": "Blunder Hills"
        }),
        new AchievementBase(29, <AchievementModel>{
            "name": "Anvil Expansion",
            "quantity": 1,
            "description": "Craft the anvil expander, and unlock a new tab of item recipes!",
            "rewards": "*STEAM EXCLUSIVE &*10 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(30, <AchievementModel>{
            "name": "Steppin' on the Rats",
            "quantity": 500,
            "description": "Defeat 500 Rats with at least 1 other party member",
            "rewards": "*Sewers BG",
            "world": "Blunder Hills"
        }),
        new AchievementBase(31, <AchievementModel>{
            "name": "Tree Top Dropout",
            "quantity": 1,
            "description": "Reach the top of the Giant Tree in Blunder Hills",
            "rewards": "*STEAM EXCLUSIVE &*15 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(32, <AchievementModel>{
            "name": "Naked and Unafraid",
            "quantity": 1,
            "description": "Enter the Sewers with no equipment or weapon, and defeat a sewer poop. Don't want to get your stuff dirty!",
            "rewards": "*RNG item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(33, <AchievementModel>{
            "name": "House Flipper",
            "quantity": 1,
            "description": "Defeat Baba Yaga in under 25 seconds after they spawn in the Birch Enclave",
            "rewards": "RNG Item unlock",
            "world": "Blunder Hills"
        }),
        new AchievementBase(34, <AchievementModel>{
            "name": "Platinum 200G",
            "quantity": 1,
            "description": "Have a stack of exactly 200,000 Platinum Ore in your Storage Chest.",
            "rewards": "*W1 Boss Key EZ-Access",
            "world": "Blunder Hills"
        }),
        new AchievementBase(35, <AchievementModel>{
            "name": "Guild Member",
            "quantity": 1,
            "description": "Claim 500 GP for your guild.",
            "rewards": "*STEAM EXCLUSIVE &*14 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(36, <AchievementModel>{
            "name": "Boss Buster",
            "quantity": 1,
            "description": "Defeat both minibosses in Blunder Hills",
            "rewards": "*STEAM EXCLUSIVE &*15 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(37, <AchievementModel>{
            "name": "Nutty Crafter",
            "quantity": 42,
            "description": "Craft 42 golden peanuts, whatever those might be!",
            "rewards": "{5% Gold Food Bonus &for all characters",
            "world": "Blunder Hills"
        }),
        new AchievementBase(38, <AchievementModel>{
            "name": "Minecart Master",
            "quantity": 1,
            "description": "Get a score of 103+ in the Mining Minigame, beating the developers highscore!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*2 '4hr time candy'",
            "world": "Blunder Hills"
        }),
        new AchievementBase(39, <AchievementModel>{
            "name": "Choppin' to the Beat",
            "quantity": 1,
            "description": "Get a score of 141+ in the Choppin' Minigame, beating the developers highscore!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*4hr time candy",
            "world": "Blunder Hills"
        }),
        new AchievementBase(40, <AchievementModel>{
            "name": "Decked Out in Gold",
            "quantity": 1,
            "description": "Equip Golden Helmet, Chestplate, Pants, Shoes, two Golden tools, and the Defenders Dignity ring.",
            "rewards": "*{3% Arcade balls/hr",
            "world": "Blunder Hills"
        }),
        new AchievementBase(41, <AchievementModel>{
            "name": "Nice Fur Suit",
            "quantity": 1,
            "description": "Equip all 4 pieces of Amarok armor.",
            "rewards": "*Forest Villa Teleport",
            "world": "Blunder Hills"
        }),
        new AchievementBase(42, <AchievementModel>{
            "name": "Half a Mill-log",
            "quantity": 1,
            "description": "Have a stack of exactly 500,000 Veiny Logs in your Storage Chest.",
            "rewards": "*W1 Colosseum EZ-Access &*W1 Shops EZ-Access",
            "world": "Blunder Hills"
        }),
        new AchievementBase(43, <AchievementModel>{
            "name": "Bad Doggy!",
            "quantity": 1,
            "description": "Defeat Chaotic Amarok.",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*2 '2hr time candy'",
            "world": "Blunder Hills"
        }),
        new AchievementBase(44, <AchievementModel>{
            "name": "Two-Time Savior",
            "quantity": 2,
            "description": "Equip the Blunder Hero Trophy, while also having another in your inventory.",
            "rewards": "{5% Faster Respawn for &all Blunder Hills mobs",
            "world": "Blunder Hills"
        }),
        new AchievementBase(45, <AchievementModel>{
            "name": "Million Null 'n Void",
            "quantity": 1,
            "description": "Have a stack of exactly 1,000,000 Void Ore in your Storage Chest.",
            "rewards": "*Deep Mining Teleport",
            "world": "Blunder Hills"
        }),
        new AchievementBase(46, <AchievementModel>{
            "name": "Lucky 7s",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Punch a monster, win the Jackpot! Well, hypothetically...",
            "rewards": "*{1% Arcade balls/hr &*15 Gems &*7 '1hr time candy'",
            "world": "Blunder Hills"
        }),
        new AchievementBase(47, <AchievementModel>{
            "name": "What a View!",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Climb the 2nd tallest tree in all of Blunder Hills, and say 'Great view, 1 star'",
            "rewards": "*{1% Arcade balls/hr",
            "world": "Blunder Hills"
        }),
        new AchievementBase(48, <AchievementModel>{
            "name": "Cavernous Nook",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Find the SECRET mining area!",
            "rewards": "*Nothing!",
            "world": "Blunder Hills"
        }),
        new AchievementBase(49, <AchievementModel>{
            "name": "Seriousleaf-ast!",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Score a point in the Choppin' Minigame while the leaf is zooming at hyperspeed",
            "rewards": "*{1% Arcade balls/hr",
            "world": "Blunder Hills"
        }),
        new AchievementBase(50, <AchievementModel>{
            "name": "Peanut Pioneer",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Talk to the jungle bush, join the club...",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*2 '2hr time candy'",
            "world": "Blunder Hills"
        }),
        new AchievementBase(51, <AchievementModel>{
            "name": "Meel Time!",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Shake it! To the left, to the left! Oh yea!!!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(52, <AchievementModel>{
            "name": "Pro Gamer Move",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Keep the oil. Precious, precious oil...",
            "rewards": "*STEAM EXCLUSIVE &*10 gems &*1hr time candy",
            "world": "Blunder Hills"
        }),
        new AchievementBase(53, <AchievementModel>{
            "name": "Meet the Dev",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ I heard he's 12 feet tall and can spawn bosses just by talking...",
            "rewards": "*STEAM EXCLUSIVE &*40 gems &*4 '2hr time candy'",
            "world": "Blunder Hills"
        }),
        new AchievementBase(54, <AchievementModel>{
            "name": "Heyo!",
            "quantity": 1,
            "description": "Say 'Hi' to 250 different people without closing the game.",
            "rewards": "*5 'Tab 1' Talent Pts &*{1% Arcade balls/hr",
            "world": "Blunder Hills"
        }),
        new AchievementBase(55, <AchievementModel>{
            "name": "Anothervil Expansion",
            "quantity": 1,
            "description": "Craft the Anvil III expander. More things to craft, hooray!",
            "rewards": "*STEAM EXCLUSIVE &*30 gems",
            "world": "Blunder Hills"
        }),
        new AchievementBase(56, <AchievementModel>{
            "name": "Based Roots",
            "quantity": 20,
            "description": "Reach The Roots, which is the map below the Sticks monsters in the Giant Tree",
            "rewards": "*Acorn Hat Recipe",
            "world": "Blunder Hills"
        }),
        new AchievementBase(57, <AchievementModel>{
            "name": "Dungeon Pinch",
            "quantity": 1,
            "description": "Deal 100 or more damage in a single hit in any party dungeon.",
            "rewards": "*{1% Class EXP bonus &for all characters",
            "world": "Blunder Hills"
        }),
        new AchievementBase(58, <AchievementModel>{
            "name": "Big Frog Angry",
            "quantity": 1,
            "description": "Defeat Grandfrogger on his 1st Difficulty.",
            "rewards": "*{2% Total DMG for all &characters outside &of dungeons",
            "world": "Blunder Hills"
        }),
        new AchievementBase(59, <AchievementModel>{
            "name": "Big Frog Furious",
            "quantity": 1,
            "description": "Defeat Grandfrogger on his 2nd Difficulty.",
            "rewards": "*{3% Total DMG for all &characters outside &of dungeons",
            "world": "Blunder Hills"
        }),
        new AchievementBase(60, <AchievementModel>{
            "name": "Big Frog Big Sad",
            "quantity": 1,
            "description": "Defeat Grandfrogger on his 3rd Difficulty.",
            "rewards": "*{5% Total DMG for all &characters outside &of dungeons",
            "world": "Blunder Hills"
        }),
        new AchievementBase(61, <AchievementModel>{
            "name": "2 minute meal",
            "quantity": 1,
            "description": "Spawn Grandfrogger within 2 minutes of entering the dungeon.",
            "rewards": "*{3% Class EXP bonus &for all characters",
            "world": "Blunder Hills"
        }),
        new AchievementBase(62, <AchievementModel>{
            "name": "Big Frog Big Mad",
            "quantity": 1,
            "description": "Defeat Grandfrogger on his 4th Difficulty, and avoid becoming one with the soup...",
            "rewards": "*{5% Total DMG for all &characters outside &of dungeons",
            "world": "Blunder Hills"
        }),
        new AchievementBase(63, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Blunder Hills"
        }),
        new AchievementBase(64, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Blunder Hills"
        }),
        new AchievementBase(65, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Blunder Hills"
        }),
        new AchievementBase(66, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Blunder Hills"
        }),
        new AchievementBase(67, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Blunder Hills"
        }),
        new AchievementBase(68, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Blunder Hills"
        }),
        new AchievementBase(69, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Blunder Hills"
        }),
        new AchievementBase(70, <AchievementModel>{
            "name": "Down by the Desert",
            "quantity": 1,
            "description": "Reach world 2!",
            "rewards": "*STEAM EXCLUSIVE &*18 gems",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(71, <AchievementModel>{
            "name": "Elite Player",
            "quantity": 1,
            "description": "Reach level 60 on any character",
            "rewards": "*STEAM EXCLUSIVE &*16 gems",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(72, <AchievementModel>{
            "name": "Retirement Fund",
            "quantity": 1,
            "description": "Save up 1,000,000 coins, also known as 1 Platinum coin!",
            "rewards": "*STEAM EXCLUSIVE &*15 gems",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(73, <AchievementModel>{
            "name": "More and More Me!",
            "quantity": 1,
            "description": "Create your 4th character, who will never appreciate the struggle your first 3 characters had.",
            "rewards": "*STEAM EXCLUSIVE &*16 gems",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(74, <AchievementModel>{
            "name": "Golden Fly",
            "quantity": 1,
            "description": "Pass through the small golden hoop in the Catching Minigame. It's worth 3 points!",
            "rewards": "*{5% Catching &Efficiency",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(75, <AchievementModel>{
            "name": "Hammer Bub",
            "quantity": 1,
            "description": "Level up the 'Hammer Hammer' Alchemy bubble to Lv. 10",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(76, <AchievementModel>{
            "name": "Wassup Yo!",
            "quantity": 1,
            "description": "Say 'Hi' to 100 unique people without closing the game or changing Servers.",
            "rewards": "*2 'Tab 2' Talent Pts &*{2% Arcade balls/hr",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(77, <AchievementModel>{
            "name": "Gold School",
            "quantity": 1,
            "description": "Have a stack of exactly 1500 Goldfish in your Storage Chest.",
            "rewards": "*{1% Arcade balls/hr",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(78, <AchievementModel>{
            "name": "Buzz Buzz",
            "quantity": 1,
            "description": "Have a stack of exactly 2500 Flies in your Storage Chest.",
            "rewards": "*3 'Tab 2' Talent Pts",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(79, <AchievementModel>{
            "name": "Careful, it's Sharp!",
            "quantity": 1,
            "description": "Have a stack of exactly 15 Glass Shards in your Storage Chest.",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(80, <AchievementModel>{
            "name": "Hybernation",
            "quantity": 1,
            "description": "Leave one of your players AFK for an entire week, which is 168 hours! Anything more counts too!",
            "rewards": "*{3% Arcade balls/hr &*Good nights sleep",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(81, <AchievementModel>{
            "name": "Vial Noob",
            "quantity": 1,
            "description": "Get 3 vials to Lv. 4, which are the green ones",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(82, <AchievementModel>{
            "name": "Specializational!",
            "quantity": 2,
            "description": "Choose a subclass for two of your characters.",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(83, <AchievementModel>{
            "name": "Obols Oh Boy!",
            "quantity": 1,
            "description": "Have 10 Silver Obols equipped at once. The Family tab counts here!",
            "rewards": "{2% Arcade balls/hr",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(84, <AchievementModel>{
            "name": "Well Learned",
            "quantity": 1,
            "description": "Get a lv 92 or higher Star Book from Alchemy! The 1st one, specifically.",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(85, <AchievementModel>{
            "name": "B-o-B to Help",
            "quantity": 1,
            "description": "Complete 75 unique quests on a single character. I'm not sure what B-o-B stands for either...",
            "rewards": "*STEAM EXCLUSIVE &*16 gems",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(86, <AchievementModel>{
            "name": "Card Enthusiast",
            "quantity": 1,
            "description": "Collect 30 unique cards. If u wanna trade, I got some spare Amarok cards!",
            "rewards": "*STEAM EXCLUSIVE &*16 gems",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(87, <AchievementModel>{
            "name": "Efaunt Trumped",
            "quantity": 1,
            "description": "Defeat Efaunt, the Mummified Elephant God. He will remember you doing this.",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(88, <AchievementModel>{
            "name": "Fishing Finesse",
            "quantity": 1,
            "description": "Get a score of 67+ in the Fishing Minigame, beating the developers highscore!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*2 '4hr time candy'",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(89, <AchievementModel>{
            "name": "Catching Coronation",
            "quantity": 1,
            "description": "Get a score of 128+ in the Catching Minigame, beating the developers highscore!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*4hr time candy",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(90, <AchievementModel>{
            "name": "Crystal Superslam",
            "quantity": 1,
            "description": "Defeat 100 Crystal Mobs. This could go a couple rounds...",
            "rewards": "*STEAM EXCLUSIVE &*20 gems &*2 '2hr time candy'",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(91, <AchievementModel>{
            "name": "Slumbering Gamer",
            "quantity": 1,
            "description": "Claim 2000+ hours of AFK progress across all characters. So lazy!",
            "rewards": "*STEAM EXCLUSIVE &*12 gems &*'12hr time candy'",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(92, <AchievementModel>{
            "name": "My First Trophy!",
            "quantity": 1,
            "description": "Equip any trophy, other than the limited edition ones which don't count lol.",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*'4hr time candy'",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(93, <AchievementModel>{
            "name": "A Fish Too Far",
            "quantity": 1000,
            "description": "Catch a total of 1000 fish across all Fishing Minigame plays.",
            "rewards": "*Beach Background &for Title Screen",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(94, <AchievementModel>{
            "name": "Rat-a-tat-tat",
            "quantity": 1,
            "description": "Level up the 'FMJ' Alchemy bubble to Lv. 30",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(95, <AchievementModel>{
            "name": "Pillars of Sand",
            "quantity": 1,
            "description": "Defeat 250,000 Sandy Pots combined across all characters. Forget the Pillars of Salt though.",
            "rewards": "*Desert Oasis BG &for Title Screen",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(96, <AchievementModel>{
            "name": "Vial Connoisseur",
            "quantity": 1,
            "description": "Get 6 vials to Lv. 7, which are the pink ones",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(97, <AchievementModel>{
            "name": "Coarse Cards",
            "quantity": 1,
            "description": "Level up cards for Mafioso, Sandcastle, Pincermin, and Mashed Potato, all up to 1 star.",
            "rewards": "*Coarse Mountains BG &for Title Screen",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(98, <AchievementModel>{
            "name": "Trial by Time",
            "quantity": 1,
            "description": "Run from Town to Efaunt's Tomb in under 2 minutes. No teleporting using the World Map.",
            "rewards": "*{2% Arcade balls/hr",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(99, <AchievementModel>{
            "name": "Golden Obolden!",
            "quantity": 1,
            "description": "Have 15 Golden Obols equipped at once. The Family tab counts here!",
            "rewards": "{20% Obol Fragments &gained when trashing &obols",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(100, <AchievementModel>{
            "name": "Monocle No More",
            "quantity": 1,
            "description": "Defeat 160 Sand Giants within 10 minutes of entering the map. Auto must be off.",
            "rewards": "*Twilight Desert BG &for Title Screen",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(101, <AchievementModel>{
            "name": "Jellyfish Jelly",
            "quantity": 1,
            "description": "Have a stack of exactly 6000 Jellyfish in your Storage Chest. I heard their Jelly goes good with burgers btw.",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(102, <AchievementModel>{
            "name": "Super Cereal",
            "quantity": 1,
            "description": "Have a stack of exactly 50,000 Sentient Cereal in your Storage Chest.",
            "rewards": "*W2 Colosseum EZ-Access &*W2 Shops EZ-Access",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(103, <AchievementModel>{
            "name": "Sweet Victory",
            "quantity": 1,
            "description": "Get a Score of 200,000 or more in the Sandstone Colosseum",
            "rewards": "*{2% Arcade balls/hr",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(104, <AchievementModel>{
            "name": "Ink Blot",
            "quantity": 101,
            "description": "Use 101 silver pens in the Post Office",
            "rewards": "20% chance to keep &silver pens after &using one",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(105, <AchievementModel>{
            "name": "Demon Demolisher",
            "quantity": 1,
            "description": "Defeat the big hourglass and the toilet paper guy!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(106, <AchievementModel>{
            "name": "Dumbo Destroyer",
            "quantity": 1,
            "description": "Defeat Chaotic Efaunt. Look out for the kick, kapow!",
            "rewards": "*STEAM EXCLUSIVE &*35 gems &*2 '2hr time candy'",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(107, <AchievementModel>{
            "name": "Threadin' the Needle",
            "quantity": 1,
            "description": "Pass through the teenie tiny Lava hoop in the Catching Minigame. It only appears if you go through 25 hoops in a row!",
            "rewards": "{5% catching EXP for &all characters",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(108, <AchievementModel>{
            "name": "S-M-R-T",
            "quantity": 1,
            "description": "Level up the 'Smarty Boi' Alchemy bubble to Lv. 50",
            "rewards": "-10% Bubble upgrading &costs",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(109, <AchievementModel>{
            "name": "Two Desserts!",
            "quantity": 2,
            "description": "Have the YumYum Sheriff trophy equipped, while also having another in your inventory.",
            "rewards": "{5% faster respawn for &YumYum Desert Monsters",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(110, <AchievementModel>{
            "name": "Nuget Nightmare",
            "quantity": 1,
            "description": "Kill Crabbycakes manually, without Auto on, until one drops a Nuget Cake. Good luck...",
            "rewards": "*Nuget Cake Hat Recipe",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(111, <AchievementModel>{
            "name": "Bigtime Bloacher",
            "quantity": 1,
            "description": "Have a stack of exactly 100,000 Bloaches in your Storage Chest.",
            "rewards": "*RNG item unlock",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(112, <AchievementModel>{
            "name": "Vial Junkee",
            "quantity": 1,
            "description": "Get 10 vials to Lv. 9, which are the hyperlight Orange ones. Stop focusing so much on vials, it's not healthy!",
            "rewards": "{20% Sigil Charging &Speed",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(113, <AchievementModel>{
            "name": "Fruit Salad",
            "quantity": 1,
            "description": "Have a stack of exactly 1,000,000 Fruit Flies in your Storage Chest.",
            "rewards": "{5% catching speed &for all characters",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(114, <AchievementModel>{
            "name": "Your Skin, My Skin",
            "quantity": 1,
            "description": "Wear the Efaunt helmet, Ribcage, Hipillium, and Ankles. Also have 1 Efaunt Obol equipped.",
            "rewards": "*Djonnuttown Teleport",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(115, <AchievementModel>{
            "name": "WAAAAAAAHH!",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Complete all available Treasure Hunts! You can find them on Youtube, just search for it!",
            "rewards": "*{3% Arcade balls/hr",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(116, <AchievementModel>{
            "name": "Bobjoepicklejar",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Pickles belong in containers, after all!",
            "rewards": "*{1% Arcade balls/hr",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(117, <AchievementModel>{
            "name": "Fish Aint Biting",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ I'm tellin' ya, the fish ain't bitin' today gosh darn it!",
            "rewards": "{5% Fishing Exp for &all characters",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(118, <AchievementModel>{
            "name": "Skill Master",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Goldric's bag of peanuts may be nearly empty, but even just one peanut is enough for some...",
            "rewards": "*W2 Boss Key EZ-Access",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(119, <AchievementModel>{
            "name": "Tomb Raider",
            "quantity": 1,
            "description": "Defeat Snakenhotep on his 1st Difficulty.",
            "rewards": "*{2% Total DMG for all &characters outside &of dungeons",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(120, <AchievementModel>{
            "name": "Tomb Defiler",
            "quantity": 1,
            "description": "Defeat Snakenhotep on his 2nd Difficulty.",
            "rewards": "*{3% Total DMG for all &characters outside &of dungeons",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(121, <AchievementModel>{
            "name": "Tomb Completionist",
            "quantity": 1,
            "description": "Defeat Snakenhotep on his 3rd Difficulty.",
            "rewards": "*{5% Total DMG for all &characters outside &of dungeons",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(122, <AchievementModel>{
            "name": "Wazzzzam!",
            "quantity": 125,
            "description": "Wazam 125 rooms in Snakenhotep's Dungeon by performing exceptionally well in a room.",
            "rewards": "*{6% Multikill bonus &for all characters",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(123, <AchievementModel>{
            "name": "Just Passing By",
            "quantity": 30,
            "description": "Pass 30 rooms in Snakenhotep's Dungeon by doing the thingy the room says to do.",
            "rewards": "*{2% Multikill bonus &for all characters",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(124, <AchievementModel>{
            "name": "Dungeon Slap",
            "quantity": 1,
            "description": "Deal 1000 or more damage in a single hit within any Dungeon.",
            "rewards": "*{2% Class EXP bonus &for all characters",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(125, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(126, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(127, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(128, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(129, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(130, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(131, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(132, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(133, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(134, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(135, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(136, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(137, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(138, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(139, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Yum-Yum Desert"
        }),
        new AchievementBase(140, <AchievementModel>{
            "name": "Snowy Wonderland",
            "quantity": 1,
            "description": "Reach World 3, the coolest world in the game!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(141, <AchievementModel>{
            "name": "Veteran Gamer",
            "quantity": 1,
            "description": "Reach level 80 on any character. I'm glad you're enjoying the game, hope you get to Lv. 100!",
            "rewards": "*STEAM EXCLUSIVE &*20 gems",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(142, <AchievementModel>{
            "name": "A Family of Me!",
            "quantity": 1,
            "description": "Create your 8th character, who will never get the love you gave to your earlier characters when making new ones was still special.",
            "rewards": "*STEAM EXCLUSIVE &*20 gems",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(143, <AchievementModel>{
            "name": "Croakin' Froge",
            "quantity": 1,
            "description": "Have a stack of exactly 250 Doge -I mean froge- critters in your Storage Chest.",
            "rewards": "*RNG item unlock",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(144, <AchievementModel>{
            "name": "Sad Souls",
            "quantity": 1,
            "description": "Have a stack of exactly 1,000 Forest Souls in your Storage Chest.",
            "rewards": "*{1% Arcade balls/hr",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(145, <AchievementModel>{
            "name": "Checkout Takeout",
            "quantity": 1000,
            "description": "Checkout a total of 1000 talent books from the Talent Book Library",
            "rewards": "*{5 Book Max LV &*{30% Library charge &rate",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(146, <AchievementModel>{
            "name": "Yawning Cogs",
            "quantity": 1,
            "description": "Have 4 unclaimed Yellow Cogs during any single moment in time, apart from March 16, 2022 at 3.07pm",
            "rewards": "*{2% Arcade balls/hr",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(147, <AchievementModel>{
            "name": "Blunder Skull",
            "quantity": 1,
            "description": "Get a Copper Skull or higher on every Blunder Hills monster in the Deathnote.",
            "rewards": "*RNG item unlock",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(148, <AchievementModel>{
            "name": "Too Cute To Live",
            "quantity": 1,
            "description": "You're gonna kill all them lil' poofs? You monster... well, at least make it quick, like 20s or less after entering the map.",
            "rewards": "*{5% Total Multikill &on all monsters",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(149, <AchievementModel>{
            "name": "Big Mobs Eek",
            "quantity": 5,
            "description": "Defeat 5 Giant Monsters. Giants only spawn IF you equip the Titan Tachion prayer, unlocked by beating wave 10 of Waka Tower Defence (world 2)",
            "rewards": "*STEAM EXCLUSIVE &*15 gems &*2 '2hr time candy'",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(150, <AchievementModel>{
            "name": "Powdered Neutronium",
            "quantity": 1,
            "description": "Rank up the Explosive Combustion refinery chamber to Rank 2.",
            "rewards": "*STEAM EXCLUSIVE &*15 gems &*3 '2hr time candy'",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(151, <AchievementModel>{
            "name": "Soulslike",
            "quantity": 1,
            "description": "Have 4 Prayers in your Prayer Rock thingy. You get Prayers by placing these wizard dudes into towers and stuff and kickin' butt!",
            "rewards": "*{2% Arcade balls/hr",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(152, <AchievementModel>{
            "name": "Good Times Roll",
            "quantity": 1,
            "description": "Beat wave 50 in Glublin Gorefest using ONLY Boulder Roller wizards. No freeze, no confetti, just boulder.",
            "rewards": "*RNG item unlock",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(153, <AchievementModel>{
            "name": "Cog in the System",
            "quantity": 1,
            "description": "Have 20 Grey Cogs placed on the board at once. Not sure why this is an achievement, cogs are boring.",
            "rewards": "*{5% Build Speed &in Construction",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(154, <AchievementModel>{
            "name": "I Create...",
            "quantity": 1,
            "description": "Upgrade buildings in construction a total of 50 times. Any buildings, utilities, wizards, shrines, they all count!",
            "rewards": "*{1% Arcade balls/hr",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(155, <AchievementModel>{
            "name": "I Sawed...",
            "quantity": 1,
            "description": "Upgrade buildings in construction a total of 250 times.",
            "rewards": "*RNG item unlock",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(156, <AchievementModel>{
            "name": "Hairy Ice Comb",
            "quantity": 3000,
            "description": "Manually loot 1000 floof poofs, then 1000 melty cubes, then 1000 moustache combs. So 3000 in total!",
            "rewards": "*Frosty Peaks BG &for Title Screen",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(157, <AchievementModel>{
            "name": "Giant Slayer",
            "quantity": 25,
            "description": "Defeat 5 Giant Mobs of each type; Bloque, Mamooth, Snowman, Penguin, then Thermister, IN THAT ORDER. So 25 in total!.",
            "rewards": "*Tundra Outback BG &for Title Screen",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(158, <AchievementModel>{
            "name": "Saharan Skull",
            "quantity": 1,
            "description": "Get a Golden Skull or higher on every YumYum Desert monster in the Deathnote.",
            "rewards": "*{1% Printer Sample &Rate",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(159, <AchievementModel>{
            "name": "Fat Souls",
            "quantity": 1,
            "description": "Have a stack of exactly 10,000 Dune Souls in your Storage Chest.",
            "rewards": "*Start with {15 &more points in Worship &Tower Defence",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(160, <AchievementModel>{
            "name": "Borrowed Pens",
            "quantity": 1,
            "description": "Remember all those pens you lent out in school and never got back? You've got 13 seconds to vent your anger on every penguin mob!",
            "rewards": "*{3% Arcade balls/hr",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(161, <AchievementModel>{
            "name": "Large Fortune",
            "quantity": 1,
            "description": "Save up 100,000,000 coins. But remember, as far as the idleon government knows, none of those coins came from a taxable income wink wink.",
            "rewards": "*STEAM EXCLUSIVE &*25 gems",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(162, <AchievementModel>{
            "name": "Sqeakin' Mousey",
            "quantity": 1,
            "description": "Have a stack of exactly 60,000 Mouseys in your Storage Chest. Imagine the noise in that chest of yours... or even the smell, ugh.",
            "rewards": "*Hunters Grove BG &for Title Screen",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(163, <AchievementModel>{
            "name": "Geared for Success",
            "quantity": 1,
            "description": "Have 40 Yellow Cogs placed on the board at once. Alright now I see how this is achievement worthy, cogs are kinda neat.",
            "rewards": "*{5% Construction EXP &gain",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(164, <AchievementModel>{
            "name": "Guild Higher-Up",
            "quantity": 1,
            "description": "Contribute 3,000 GP to your guild, putting you above the other guild members who only have the 500 GP Achievment!",
            "rewards": "*STEAM EXCLUSIVE &*22 gems",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(165, <AchievementModel>{
            "name": "Legendary Gamer",
            "quantity": 1,
            "description": "Reach level 100 on any character! Just 4 more digits and you'd have a phone number!",
            "rewards": "*STEAM EXCLUSIVE &*23 gems",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(166, <AchievementModel>{
            "name": "Entangled Compounds",
            "quantity": 1,
            "description": "Rank up the Spontaneous Combustion refinery chamber to Rank 3.",
            "rewards": "*{5 'Tab 3' Talent Pts",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(167, <AchievementModel>{
            "name": "There Can Be Only 1",
            "quantity": 1,
            "description": "Beat wave 50 of Wakawaka War without using more than 1 of any specific tower. Can't have 2 pulsers, or 2 frozones!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*3 '12hr time candy'",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(168, <AchievementModel>{
            "name": "Blurple Skull",
            "quantity": 1,
            "description": "Get a Dementia Skull or higher on every Frostbite Tundra monster in the Deathnote.",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*5 '72hr time candy'",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(169, <AchievementModel>{
            "name": "Souped Up Salts",
            "quantity": 1,
            "description": "Rank up the Redox Combustion refinery chamber to Rank 10.",
            "rewards": "*RNG item unlock",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(170, <AchievementModel>{
            "name": "I Constructed!",
            "quantity": 1,
            "description": "Upgrade buildings in construction a total of 900 times.",
            "rewards": "*{10 'Tab 3' Talent Pts",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(171, <AchievementModel>{
            "name": "Cogs Be Waitin'",
            "quantity": 1,
            "description": "Have 16 unclaimed Grey Cogs at once. Jeez, I'm glad anthropomorphic cogs aren't real.",
            "rewards": "*{4% Arcade balls/hr",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(172, <AchievementModel>{
            "name": "Simpin' for NPC's",
            "quantity": 1,
            "description": "Complete 150 unique quests on a single character. Apparently people find 'simp' offensive, and I'm kinda offended by that...",
            "rewards": "*STEAM EXCLUSIVE &*24 gems",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(173, <AchievementModel>{
            "name": "Top Cogs",
            "quantity": 1,
            "description": "78 Cogs. All purple cogs. Did I say cogs are great? I think cogs are great. Cog cog cog!",
            "rewards": "*W3 Boss Key EZ-Access",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(174, <AchievementModel>{
            "name": "Card Dude",
            "quantity": 1,
            "description": "Collect 120 unique cards. Not sure why something as mundane as 'dude' is the descriptor here, don't read too much into it.",
            "rewards": "*STEAM EXCLUSIVE &*24 gems",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(175, <AchievementModel>{
            "name": "Crystal Champ",
            "quantity": 1,
            "description": "Defeat 2000 crystal mobs. You must've watched a whole lotta Dev Streams to get this!",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*12hr time candy",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(176, <AchievementModel>{
            "name": "Smirky Souls",
            "quantity": 1,
            "description": "Have a stack of exactly 250,000 Rooted Souls in your Storage Chest.",
            "rewards": "*RNG item unlock",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(177, <AchievementModel>{
            "name": "Comatosed Gamer",
            "quantity": 1,
            "description": "Claim 30,000+ Hrs of AFK gains. Thats two years, woah!",
            "rewards": "*STEAM EXCLUSIVE &*25 gems &*24hr time candy",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(178, <AchievementModel>{
            "name": "Knock on Wood",
            "quantity": 1,
            "description": "Beat wave 50 of Acorn Assault with just 4 towers active. Place down a 5th tower at any time, and it wont count!",
            "rewards": "*{3% Arcade balls/hr",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(179, <AchievementModel>{
            "name": "The Goose is Loose",
            "quantity": 1,
            "description": "Have a HONK of exactly 1,000,000 Honkers in your HONK Chest. HONKHONKHONK HOOOONK!!!",
            "rewards": "*HONK Hat Recipe",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(180, <AchievementModel>{
            "name": "Sepia Vision",
            "quantity": 1,
            "description": "Have a stack of exactly 500 Black Lenses in your Storage Chest. Better complete this before I make it 1,000!",
            "rewards": "*Crystal Caverns BG &for Title Screen",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(181, <AchievementModel>{
            "name": "Rattle them Bones",
            "quantity": 1,
            "description": "Defeat every Bloodbone in just 12 seconds after entering the map. Wow, wild.",
            "rewards": "*Pristalle Lake BG &for Title Screen",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(182, <AchievementModel>{
            "name": "A Most Nice Sale",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ You SOLD gems to the World 3 town store...? All at once? How many...? Nice.",
            "rewards": "*STEAM EXCLUSIVE &*1 gem &*1 '24hr time candy'",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(183, <AchievementModel>{
            "name": "Cool Score!",
            "quantity": 1,
            "description": "Get a Score of 2,500,000 or more in the Chillsnap Colosseum",
            "rewards": "*W3 Colosseum EZ-Access &*W3 Shops EZ-Access",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(184, <AchievementModel>{
            "name": "Dungeon Wallop",
            "quantity": 1,
            "description": "Deal 25000 or more damage in a single hit within any Dungeon.",
            "rewards": "*{4% Crit Chance Bonus &for all characters &outside of dungeon",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(185, <AchievementModel>{
            "name": "Boss Defeated",
            "quantity": 1,
            "description": "Defeat Glaciaxus on its 1st difficulty",
            "rewards": "*{2% Total DMG for all &characters outside &of dungeons",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(186, <AchievementModel>{
            "name": "Manager Defeated",
            "quantity": 1,
            "description": "Defeat Glaciaxus on its 2nd difficulty",
            "rewards": "*{3% Total DMG for all &characters outside &of dungeons",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(187, <AchievementModel>{
            "name": "Kingpin Defeated",
            "quantity": 1,
            "description": "Defeat Glaciaxus on its 3rd difficulty",
            "rewards": "*{5% Total DMG for all &characters outside &of dungeons",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(188, <AchievementModel>{
            "name": "Capitalist Win",
            "quantity": 1000,
            "description": "Complete 1000 jobs within the Glacial Basement dungeon.",
            "rewards": "*{5% Class EXP for all &characters outside &of dungeons",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(189, <AchievementModel>{
            "name": "Equinox Visitor",
            "quantity": 1,
            "description": "Find the Equinox Mirror drop from Bloodbones, a 1 in 1000 drop, and use it to visit the Equinox Valley.",
            "rewards": "*{4% Total DMG for all &characters",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(190, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(191, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(192, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(193, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(194, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(195, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(196, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(197, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(198, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(199, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(200, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(201, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(202, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(203, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(204, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(205, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(206, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(207, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(208, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(209, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*Item3",
            "world": "Frostbite Tundra"
        }),
        new AchievementBase(210, <AchievementModel>{
            "name": "Milky Wayfarer",
            "quantity": 1,
            "description": "Reach World 4, the purple one with outer space stuff!",
            "rewards": "*STEAM EXCLUSIVE &*RNG item unlock &*Some Gems and Candy",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(211, <AchievementModel>{
            "name": "Channel Surfing",
            "quantity": 1,
            "description": "Have a stack of exactly 75,000 TV remotes in your Storage Chest.",
            "rewards": "*Nebula BG &for Title Screen",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(212, <AchievementModel>{
            "name": "Bottle Capital",
            "quantity": 1,
            "description": "Have a stack of exactly 800,000 Bottle Caps in your Storage Chest.",
            "rewards": "*{10 Star Tab &Talent Pts",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(213, <AchievementModel>{
            "name": "Too Many Tentacles",
            "quantity": 1,
            "description": "Have a stack of exactly 10,000,000 Wriggly Balls in your Storage Chest. Green Stack bro!",
            "rewards": "*{3% Arcade balls/hr",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(214, <AchievementModel>{
            "name": "Mythical Gamer",
            "quantity": 1,
            "description": "Reach level 125 on any character! This used to be a HUGE deal, now it's just a big deal.",
            "rewards": "*STEAM EXCLUSIVE &*30 gems",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(215, <AchievementModel>{
            "name": "Matrix Wickermen",
            "quantity": 8760,
            "description": "Accumulate 8760 hours, or an entire year, of Lab AFK time across all players.",
            "rewards": "*RNG item unlock",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(216, <AchievementModel>{
            "name": "Bland Dish",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ What exactly were you expecting to cook, an invisible meal?",
            "rewards": "{6 Tab 1 &Talent Pts",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(217, <AchievementModel>{
            "name": "Lv. 5 Nothing",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Ah, I see you enjoy reading upgrade flavor text as well!",
            "rewards": "*STEAM EXCLUSIVE &*30 gems &*2 '12hr time candy'",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(218, <AchievementModel>{
            "name": "I Like This Mob",
            "quantity": 1,
            "description": "Get a Breedability III heart on at least 2 Mobs within the nest.",
            "rewards": "Mob Breedability &multiplier goes up &1.20x faster",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(219, <AchievementModel>{
            "name": "I LOVE These Mobs",
            "quantity": 1,
            "description": "Get a Breedability VII heart on at least 15 Mobs within the nest.",
            "rewards": "{10 Tab 3 &Talent Pts",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(220, <AchievementModel>{
            "name": "Shiny Shells",
            "quantity": 1,
            "description": "Have 6 bronze (or rarer) eggs in your nest at the same time, waiting to be hatched!",
            "rewards": "{10% Faster Egg &Incubator Speed",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(221, <AchievementModel>{
            "name": "Gilded Shells",
            "quantity": 1,
            "description": "Have 12 gold (or rarer) eggs in your nest at the same time, waiting to be hatched!",
            "rewards": "Eggs increase in &rarity 1.10x more &often",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(222, <AchievementModel>{
            "name": "Barley Lost",
            "quantity": 1,
            "description": "Fail a Mob battle with the enemy team having only 5% HP or less. Wait, it's spelled HOW???",
            "rewards": "{5% Mob Fight &Damage",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(223, <AchievementModel>{
            "name": "Mobless",
            "quantity": 1,
            "description": "Trash a total of 2500 Mobs. How could you be so heartless, so cold...",
            "rewards": "*STEAM EXCLUSIVE &*50 gems &*1 '72hr time candy'",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(224, <AchievementModel>{
            "name": "Cabbage Patch",
            "quantity": 1,
            "description": "Have 5 kitchens all cooking cabbages at the same time. Remember gamers, eat your vegetables, they ain't so bad!",
            "rewards": "{10% Meal Cooking &Speed",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(225, <AchievementModel>{
            "name": "Le Pretzel Bleu",
            "quantity": 1,
            "description": "Have 8 kitchens all cooking Pretzels at the same time. Don't get it twisted, them pretzels are the real deal.",
            "rewards": "{20% Meal Cooking &Speed",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(226, <AchievementModel>{
            "name": "Michelin Ranked",
            "quantity": 1,
            "description": "Upgrade any kitchen stat to Lv. 300, giving you an elite crown over the upgrade bars, thus resulting in dopamine.",
            "rewards": "*RNG item unlock",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(227, <AchievementModel>{
            "name": "WOAH That's Fast",
            "quantity": 1,
            "description": "Have a speed of 'Too Fast' displayed while cooking an Eggplant. No this is not a metaphor.",
            "rewards": "*{2% Arcade balls/hr",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(228, <AchievementModel>{
            "name": "Stars Among Stars",
            "quantity": 1,
            "description": "Complete all constellations in the Hyperion Nebula. Thats what world 4 is called btw.",
            "rewards": "*Eternity Beach BG &for Title Screen",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(229, <AchievementModel>{
            "name": "Chippin' Away",
            "quantity": 25,
            "description": "Claim 25 chips from the Chip Repository. I was gonna make this 250 chips, but people from the future told me not to.",
            "rewards": "*{2% Arcade balls/hr",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(230, <AchievementModel>{
            "name": "Hunned Times a Day",
            "quantity": 10000,
            "description": "Claim spices by any means 10,000 times. Like, individual claims.",
            "rewards": "{8 Tab 2 &Talent Pts",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(231, <AchievementModel>{
            "name": "Good Plate",
            "quantity": 1,
            "description": "Upgrade a meal at the Dinner Menu to the point where it gets a diamond plate!",
            "rewards": "*RNG item unlock &*W4 Shops EZ-Access",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(232, <AchievementModel>{
            "name": "Great Plate",
            "quantity": 1,
            "description": "Upgrade a meal at the Dinner Menu to the point where it gets a purple plate!",
            "rewards": "*{2% Arcade balls/hr",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(233, <AchievementModel>{
            "name": "Best Plate",
            "quantity": 1,
            "description": "Upgrade a meal at the Dinner Menu to the point where it gets a void pearl plate!",
            "rewards": "-10% lower cost &to upgrade meals &at the Dinner Table",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(234, <AchievementModel>{
            "name": "Space Party!!!",
            "quantity": 1,
            "description": "Dance with at least 5 other people while you're all in World 4 town!",
            "rewards": "*{2% Arcade balls/hr",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(235, <AchievementModel>{
            "name": "Zero G Scorin'",
            "quantity": 1,
            "description": "Get a Score of 10,000,000 or more in the Astro Colosseum",
            "rewards": "{5% Cash from &Monsters",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(236, <AchievementModel>{
            "name": "Hibernating Gamer",
            "quantity": 1,
            "description": "Claim 111,000 hours of AFK time. Jeez, thats like an entire year of all characters idling to the max.",
            "rewards": "*STEAM EXCLUSIVE &*100 gems &*1 '72hr time candy'",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(237, <AchievementModel>{
            "name": "Mutant Massacrer",
            "quantity": 1,
            "description": "Defeat both Mutant Minibosses, the W3 Slush and W4 Mush. You must defeat Slush before Mush, in that order.",
            "rewards": "*STEAM EXCLUSIVE &*RNG item unlock &*Some Gems and Candy",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(238, <AchievementModel>{
            "name": "Soda Poisoning",
            "quantity": 1,
            "description": "Beat wave 50 of Clash of Cans with 3 Poisonic Elders at Lv 5 or higher. Also, you can't sell towers.",
            "rewards": "*Starfield Belt BG &for Title Screen",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(239, <AchievementModel>{
            "name": "The True King",
            "quantity": 1000000,
            "description": "Reach a total of 1 million Orb Kills.",
            "rewards": "{10 Tab 4 Talent Pts",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(240, <AchievementModel>{
            "name": "The True Pirate",
            "quantity": 1000000,
            "description": "Reach a total of 1 million Plunderous Kills. This one is the true challenge of the three.",
            "rewards": "{15 Tab 4 Talent Pts &{1% Total Dmg",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(241, <AchievementModel>{
            "name": "The True Emperor",
            "quantity": 1000000,
            "description": "Reach a total of 1 million Wormhole Kills.",
            "rewards": "{12 Tab 4 Talent Pts",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(242, <AchievementModel>{
            "name": "Veritable Master",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Destruction comes to all who cross your path, no matter how many times you cross paths.",
            "rewards": "{1 Void Talent Pt",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(243, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(244, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(245, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(246, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(247, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(248, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(249, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(250, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(251, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(252, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(253, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(254, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(255, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(256, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(257, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(258, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(259, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(260, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(261, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(262, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(263, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(264, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(265, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(266, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(267, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(268, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(269, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(270, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(271, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(272, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(273, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(274, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(275, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(276, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(277, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(278, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(279, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Hyperion Nebula"
        }),
        new AchievementBase(280, <AchievementModel>{
            "name": "Maple Logger",
            "quantity": 1,
            "description": "Have a stack of exactly 200,000 Maple Logs in your Storage Chest.",
            "rewards": "{1% Damage for all &characters",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(281, <AchievementModel>{
            "name": "Vitamin D-licious",
            "quantity": 1,
            "description": "Have a stack of exactly 5,000,000 Orange Slices in your Storage Chest.",
            "rewards": "{50% Forge Ore &Capacity",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(282, <AchievementModel>{
            "name": "Wurm Wumbo",
            "quantity": 1,
            "description": "Have a stack of exactly 100,000,000 Mongo Worm Slices in your Storage Chest.",
            "rewards": "*Wurm Catacombs BG",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(283, <AchievementModel>{
            "name": "Supernatural Gamer",
            "quantity": 1,
            "description": "Reach level 300 on any character! My oh my! This would have been inconceivable just a few years ago!",
            "rewards": "{10% All Skill EXP",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(284, <AchievementModel>{
            "name": "Smokin' Stars",
            "quantity": 1,
            "description": "Complete all constellations in the Smolderin' Plateau. You can check your progress within the Telescope.",
            "rewards": "{20% All Skill EXP",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(285, <AchievementModel>{
            "name": "The Plateauourist",
            "quantity": 1,
            "description": "Reach World 5, a personal favorite world of mine! Look, I like lava what can I say.",
            "rewards": "{4 Daily Crystal Mob &Spawn Guarantee",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(286, <AchievementModel>{
            "name": "No Krakens? ):",
            "quantity": 1,
            "description": "Reach Wave 50 of Citric Conflict tower defence without placing a single Kraken Towers. Not even one.",
            "rewards": "{25% Class EXP",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(287, <AchievementModel>{
            "name": "Artifact Finder",
            "quantity": 1,
            "description": "Collect 15 Artifacts from Sailing",
            "rewards": "*1 Extra Chest Slot in &Sailing Loot Pile",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(288, <AchievementModel>{
            "name": "Artifact Enjoyer",
            "quantity": 1,
            "description": "Collect all 30 Artifacts from Sailing",
            "rewards": "*Magma Rivertown BG",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(289, <AchievementModel>{
            "name": "Artifact Jones",
            "quantity": 1,
            "description": "Collect all 30 ANCIENT Artifacts from Sailing. All that glitters is not gold, but it sure is shiny!",
            "rewards": "{20 Star Talent Pts",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(290, <AchievementModel>{
            "name": "Gilded Vessel",
            "quantity": 1,
            "description": "Upgrade a boat to Lv 100 in Sailing. It'll turn gold to reflect its power!",
            "rewards": "*1 Extra Chest Slot in &Sailing Loot Pile",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(291, <AchievementModel>{
            "name": "Maroon Warship",
            "quantity": 1,
            "description": "Upgrade a boat to Lv 300 in Sailing. This is the pinnacle of naval prowess, it doesn't get fancier than this!",
            "rewards": "{1 Lv to all Talents &for all characters",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(292, <AchievementModel>{
            "name": "Glory To Nobisect",
            "quantity": 1,
            "description": "Unlock the 3rd Divinity God.",
            "rewards": "{10 'Tab 4' Talent Pts",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(293, <AchievementModel>{
            "name": "All Hail Purrmep",
            "quantity": 1,
            "description": "Unlock the 7th Divinity God.",
            "rewards": "{10 Alternate Particle &Alchemy Upgrades Per &Day",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(294, <AchievementModel>{
            "name": "Long Live Bagur",
            "quantity": 1,
            "description": "Unlock the 10th and final Divinity God.",
            "rewards": "{10% All Skill EXP",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(295, <AchievementModel>{
            "name": "POiNG Champion",
            "quantity": 1,
            "description": "Get a POiNG score of 25,000 or more! My personal highscore is 38,323 at the time of coding this!",
            "rewards": "{10 'Tab 4' Talent Pts",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(296, <AchievementModel>{
            "name": "Lucky Harvest",
            "quantity": 1,
            "description": "Harvest a plant with a Bit worth who's first 3 digits are 777. For example, 77.7K Bits would count, or 777M Bits too!",
            "rewards": "*1.05x Bit Gain in &Gaming",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(297, <AchievementModel>{
            "name": "Chemical Collector",
            "quantity": 1000,
            "description": "Harvest a total of 1000 Chemical-type Plants in Gaming.",
            "rewards": "{3% Damage for all &characters",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(298, <AchievementModel>{
            "name": "Voraci Vantasia",
            "quantity": 500,
            "description": "Harvest a total of 500 Voraci-type Plants in Gaming.",
            "rewards": "{10% Divinity Points &Gained",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(299, <AchievementModel>{
            "name": "Bonsai Bonanza",
            "quantity": 100,
            "description": "Harvest a total of 100 Bonsai-type Plants in Gaming.",
            "rewards": "*W5 Shop EZ-Access",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(300, <AchievementModel>{
            "name": "Perfect Trade Deal",
            "quantity": 1,
            "description": "Make a trade with Blobby G worth a gold bar amount that starts with 777, like 777K or 7.77M for example. PS; 776 and 778 work too lol",
            "rewards": "{1 additional Treasure &Per Chest for Sailing",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(301, <AchievementModel>{
            "name": "True Naval Captain",
            "quantity": 1,
            "description": "Buy all 20 Boats in Sailing. Uh, yea, there is a scroll bar below the boats, you can buy more than 5 boats #",
            "rewards": "{20% Captain EXP &for sailing",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(302, <AchievementModel>{
            "name": "Legendary Orb",
            "quantity": 1,
            "description": "On your Divine Knight, get an Orb Score of 400 or more on OJ Bay. This is the number above your Orb!",
            "rewards": "*Smoggy Basin BG",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(303, <AchievementModel>{
            "name": "Legendary Flag",
            "quantity": 1,
            "description": "On your Siege Breaker, get a Flag Score of 150 or more on Erruption River. This is the number above your Flag!",
            "rewards": "{2% Damage for all &characters",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(304, <AchievementModel>{
            "name": "Legendary Wormhole",
            "quantity": 1,
            "description": "On your Elemental Sorcerer, get a Wormhole Score of 83 or more on Niagrilled Falls. This is the number above your Wormhole!",
            "rewards": "{10% Divinity Points &Gained",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(305, <AchievementModel>{
            "name": "Utter DISRESPECT",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Why did you even hire the poor fella in the first place???",
            "rewards": "{20 Star Talent Pts",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(306, <AchievementModel>{
            "name": "Sneaky Stealing",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Walk to a uh... weird location? Well it's not that weird, but it's just like, what ya doin' back there?",
            "rewards": "{25% Shop Capacity &for all Town Shops",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(307, <AchievementModel>{
            "name": "Broken Controller",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ You got... zero? Literally zero?? Jeez, Im sorry but I think you need to uninstall ^",
            "rewards": "*1.05x Bit Gain in &Gaming",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(308, <AchievementModel>{
            "name": "Lavathian Skulls",
            "quantity": 1,
            "description": "Get a Lava Skull or higher on every Smolderin' Plateau monster in the Deathnote. Yea, the 100M Kill Skull. This is gonna take a while.",
            "rewards": "{2% Faster Monster &Respawn Time for &All World 5 mobs",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(309, <AchievementModel>{
            "name": "Seaworthy Captain",
            "quantity": 1,
            "description": "Level up a Sailing Captain to Lv 15. Few captains in the universe can rival their ability to plunder!",
            "rewards": "{1% ALL STAT for &all characters",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(310, <AchievementModel>{
            "name": "Grand Captain",
            "quantity": 1,
            "description": "Level up a Sailing Captain to Lv 10. They shall sail the seas with confidence!",
            "rewards": "{20% Captain EXP &for sailing",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(311, <AchievementModel>{
            "name": "Hug from Timmy",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ The lil' fella REALLY likes icecream!",
            "rewards": "{10% Monument AFK",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(312, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(313, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(314, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(315, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(316, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(317, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(318, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(319, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(320, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(321, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(322, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(323, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(324, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(325, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(326, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(327, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(328, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(329, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(330, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(331, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(332, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(333, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(334, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(335, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(336, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(337, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(338, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(339, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(340, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(341, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(342, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(343, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(344, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(345, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(346, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(347, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(348, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(349, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Smolderin' Plateau"
        }),
        new AchievementBase(350, <AchievementModel>{
            "name": "Valley Visitor",
            "quantity": 1,
            "description": "Reach World 6, the Spirited Valley! You'll love it here, all the spirits are very friendly!",
            "rewards": "{10% Money for all &characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(351, <AchievementModel>{
            "name": "Scorin' the Ladies",
            "quantity": 1,
            "description": "Have a stack of exactly 250,000 Ladybugs in your Storage Chest.",
            "rewards": "{10% Catching &Efficiency",
            "world": "Spirited Valley"
        }),
        new AchievementBase(352, <AchievementModel>{
            "name": "Effervess Enthusiess",
            "quantity": 1,
            "description": "Have a stack of exactly 5,000,000 Effervescent Logs in your Storage Chest.",
            "rewards": "{10% Choppin Efficiency",
            "world": "Spirited Valley"
        }),
        new AchievementBase(353, <AchievementModel>{
            "name": "That's MY Crown",
            "quantity": 1,
            "description": "Have a stack of exactly 100,000,000 Royal Headpiece in your Storage Chest.",
            "rewards": "*Dharma Mesa BG",
            "world": "Spirited Valley"
        }),
        new AchievementBase(354, <AchievementModel>{
            "name": "Leet Lanterns",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Oh yea, that's a good number. Sure, it's no 69420, but it's vintage!",
            "rewards": "{4% Damage for all &characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(355, <AchievementModel>{
            "name": "Lil' Overgrowth",
            "quantity": 1,
            "description": "Get an overgrowth of 32x on a single crop.",
            "rewards": "*1.05x Crop Evo &chance",
            "world": "Spirited Valley"
        }),
        new AchievementBase(356, <AchievementModel>{
            "name": "Major Overgrowth",
            "quantity": 1,
            "description": "Get an overgrowth of 1,024x on a single crop.",
            "rewards": "{15% Farming EXP",
            "world": "Spirited Valley"
        }),
        new AchievementBase(357, <AchievementModel>{
            "name": "Unreal Overgrowth",
            "quantity": 1,
            "description": "Get an overgrowth of 8,192x on a single crop.",
            "rewards": "{20% Class EXP",
            "world": "Spirited Valley"
        }),
        new AchievementBase(358, <AchievementModel>{
            "name": "Doctor Repellant",
            "quantity": 1,
            "description": "Have 10,000 or more Apple crops in your Depot at once. You can lock the first crop before it grows to guarantee an apple!",
            "rewards": "*W6 Shop EZ Access",
            "world": "Spirited Valley"
        }),
        new AchievementBase(359, <AchievementModel>{
            "name": "Cob Enjoyer",
            "quantity": 1,
            "description": "Have 1,000,000 or more Corn crops in your Depot at once. Mmmm, Corn!",
            "rewards": "{15% All Skill EXP",
            "world": "Spirited Valley"
        }),
        new AchievementBase(360, <AchievementModel>{
            "name": "Science Undergrad",
            "quantity": 1,
            "description": "Find 30 unique crops, as shown by the Crop Scientist!",
            "rewards": "{10% Farm EXP",
            "world": "Spirited Valley"
        }),
        new AchievementBase(361, <AchievementModel>{
            "name": "Science Graduate",
            "quantity": 1,
            "description": "Find 70 unique crops, as shown by the Crop Scientist!",
            "rewards": "*Spirit Fields BG",
            "world": "Spirited Valley"
        }),
        new AchievementBase(362, <AchievementModel>{
            "name": "Science Post Doc",
            "quantity": 1,
            "description": "Find 110 unique crops, as shown by the Crop Scientist!",
            "rewards": "{1% All Stat &for all characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(363, <AchievementModel>{
            "name": "Crop Flooding",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ That's... That's enough... THAT'S ENOUGH WATER! THAT'S ENOUGH!",
            "rewards": "{5% Magic Beans &from Legumulyte",
            "world": "Spirited Valley"
        }),
        new AchievementBase(364, <AchievementModel>{
            "name": "Legumulucky",
            "quantity": 1,
            "description": "Make a crop trade with the Legumulyte worth exactly 777 magic beans.",
            "rewards": "{2% Damage for all &characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(365, <AchievementModel>{
            "name": "Big Time Land Owner",
            "quantity": 1,
            "description": "Get 27 plots of land in your farm.",
            "rewards": "*1.15x Crop OG Chance",
            "world": "Spirited Valley"
        }),
        new AchievementBase(366, <AchievementModel>{
            "name": "Ceramic Sneaking",
            "quantity": 1,
            "description": "Reach the Sneaking Floor with the Petrified Ceramist guest.",
            "rewards": "*1.03x Jade Gain",
            "world": "Spirited Valley"
        }),
        new AchievementBase(367, <AchievementModel>{
            "name": "Top Floor Sneaking",
            "quantity": 1,
            "description": "Reach what seems like the top Floor of Sneaking with the Eldar Kingulyte guest.",
            "rewards": "*1.07x Jade Gain",
            "world": "Spirited Valley"
        }),
        new AchievementBase(368, <AchievementModel>{
            "name": "Untying Extraordinaire",
            "quantity": 1,
            "description": "Untie 6 other Ninja Twins.",
            "rewards": "*1.05x Stealth for &all Ninja Twins",
            "world": "Spirited Valley"
        }),
        new AchievementBase(369, <AchievementModel>{
            "name": "Lucky Stealy",
            "quantity": 1,
            "description": "Successfully find 6 items in a row, in a single AFK claim within Sneaking.",
            "rewards": "*1.05x Jade Gain",
            "world": "Spirited Valley"
        }),
        new AchievementBase(370, <AchievementModel>{
            "name": "Yellow Belt",
            "quantity": 1,
            "description": "Find a 论50 Yellow Belt Sneaking Charm. Yes, exactly 论50.",
            "rewards": "{10% Sneaking EXP gain",
            "world": "Spirited Valley"
        }),
        new AchievementBase(371, <AchievementModel>{
            "name": "Straw Hat Stacking",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ It's a shame you can't wear them all at once...",
            "rewards": "*1.01x DMG Multiplier &for all characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(372, <AchievementModel>{
            "name": "Best Bloomie",
            "quantity": 1,
            "description": "Get a Bloomy Summoning Familiar.",
            "rewards": "*1.05x All Essence &Gain",
            "world": "Spirited Valley"
        }),
        new AchievementBase(373, <AchievementModel>{
            "name": "Regalis My Beloved",
            "quantity": 1,
            "description": "Get a Regalis Summoning Familiar.",
            "rewards": "*1.01x larger Winners &Bonuses from Summoning",
            "world": "Spirited Valley"
        }),
        new AchievementBase(374, <AchievementModel>{
            "name": "This, is, Summoning!",
            "quantity": 1,
            "description": "Survive for 5 minutes in The King's Gambit. Find this feature in Cavern 14 of the Hole in world 5.",
            "rewards": "*1.05x All Essence &Gain",
            "world": "Spirited Valley"
        }),
        new AchievementBase(375, <AchievementModel>{
            "name": "Summoning CM",
            "quantity": 1,
            "description": "Get 10 Career Wins within Summoning",
            "rewards": "{3% Damage for all &characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(376, <AchievementModel>{
            "name": "Summoning IM",
            "quantity": 1,
            "description": "Get 25 Career Wins within Summoning",
            "rewards": "{20% Money for all &characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(377, <AchievementModel>{
            "name": "Summoning GM",
            "quantity": 1,
            "description": "Get 58 Career Wins within Summoning",
            "rewards": "{6% Drop Rate &for all characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(378, <AchievementModel>{
            "name": "Penta Defence",
            "quantity": 1,
            "description": "Reach Wave 50 in Breezy Battle without placing more than 5 Towers in total.",
            "rewards": "*Lullaby Airways BG",
            "world": "Spirited Valley"
        }),
        new AchievementBase(379, <AchievementModel>{
            "name": "Spectre Stars",
            "quantity": 1,
            "description": "Complete all constellations in the Spirited Valley. You can check your progress within the Telescope.",
            "rewards": "*1.01x larger Winners &Bonuses from Summoning",
            "world": "Spirited Valley"
        }),
        new AchievementBase(380, <AchievementModel>{
            "name": "Beanstacker Trainee",
            "quantity": 1,
            "description": "Add 5 different golden foods to The Beanstalk.",
            "rewards": "{2% All Golden Food &Bonuses",
            "world": "Spirited Valley"
        }),
        new AchievementBase(381, <AchievementModel>{
            "name": "Big Big Hampter",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ Hampter is worth it!",
            "rewards": "{4% Drop Rate &for all characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(382, <AchievementModel>{
            "name": "Ghost Buster",
            "quantity": 1,
            "description": "SECRET ACHIEVEMENT ------------------------ You took out the baddest spirit of them all!",
            "rewards": "*Bamboo Forest BG",
            "world": "Spirited Valley"
        }),
        new AchievementBase(383, <AchievementModel>{
            "name": "Beanstacker Prodigy",
            "quantity": 1,
            "description": "Add 14 different golden foods to The Beanstalk.",
            "rewards": "{3% All Golden Food &Bonuses",
            "world": "Spirited Valley"
        }),
        new AchievementBase(384, <AchievementModel>{
            "name": "W6 is Donezo",
            "quantity": 1,
            "description": "Get a Lava Skull or higher on every Spirited Valley monster in the Deathnote.",
            "rewards": "*1.01x DMG Multiplier &for all characters",
            "world": "Spirited Valley"
        }),
        new AchievementBase(385, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(386, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(387, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(388, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(389, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(390, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(391, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(392, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(393, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(394, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(395, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(396, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(397, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(398, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(399, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(400, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(401, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(402, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(403, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(404, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(405, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(406, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(407, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(408, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(409, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(410, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(411, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(412, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(413, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(414, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(415, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(416, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(417, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(418, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        }),
        new AchievementBase(419, <AchievementModel>{
            "name": "FILLERZZZ ACH",
            "quantity": 20,
            "description": "-",
            "rewards": "*FILLERZ &*FILLERZ &*FILLERZ",
            "world": "Spirited Valley"
        })    
]
}
