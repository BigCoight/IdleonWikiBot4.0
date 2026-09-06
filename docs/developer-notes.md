# The developer's own notes on the game's tables

**Supplied by the maintainer, 2026-09-06, and reproduced verbatim below.** These
are the game's developer describing their own tables, in their own words and
their own formatting.

**It is incomplete, and the gaps matter.** `CosmoUpgrades`, `WeeklySHOP` and
`AlchemyDescription` are cut off mid-comment; several tables are not covered at
all. **Do not infer a column's meaning from a neighbouring entry's shape** --
that is the invented name decision 22 exists to refuse.

Three kinds of answer are in here and they are not the same:

* **A name.** `ArcaneUpg` column 3 is `Cost TYPE`. This is what we came for.
* **`filler`.** The developer saying a column holds nothing. That is a real
  answer and a better one than `x7`: it says nobody needs to look again.
* **"I do not remember."** `Titans` columns 5-8 -- *"none of these were used,
  they were gonna be for elemental resistence"*, then *"huh i guess i went with
  something else"*. **These stay unnamed.** An author's own uncertainty is not a
  licence to guess.

Nothing here has been edited, reflowed or corrected. Where it is ambiguous it is
ambiguous in the original.

---

public static function CosmoUpgrades()
 { // 0 1 2 3
 return [ // ["QTY bonus", "filler", "Name", "description", // THREE BIG LISTS (RED, BLUE, GREEN), each list within these lists is a bonus!





---



public static function EmperorBon()
 {
 return [
 /descriptions/ ["}x_Ninja_Stealth", "}x_Deathbringer_Extra_Bones", "$%_cheaper_Farming_Upgrades", "+{_Opals", "}x_Windwalker_Extra_Dust", "+{%_Equinox_Bar_Fill_Rate", "}x_Arcane_Cultist_Extra_Tachyons", "}x_Gaming_Bit_gain", "}x_Summoning_Winner_Bonuses", "+{%_something_World_7ish", "+{%_something_World_7ish", "+{%_Drop_Rate", ], /bonus QTY's/ ["30", "5", "20", "1", "5", "15", "5", "50", "1", "5", "5", "10", ], /order unlocked/ ["0","1","0","2","1","4","0","2","4","3","1","0","2","4","5","0","1","2","4","0","6","5","4","2","7","0","1","3","5","4","11","8","0","7","6","9","2","1","7","10","4","5","7","6","0","2","11","1" ],
 ]; } 



public static function PlayerCapacities()

	{                          			// 3 Lists.  #0 = inventory bags													#1 = Storage chests												#2 = max capacity	

												//each item is [ ID,   is it unlockable,   imgInstName ]					   SAME AS <<<<<<<<<<<                                  1st list has all the cap amounts, each following list is names in specific type																

		return [ 	[

					["0","1","InvBag1"],["1","1","InvBag2"],["2","1","InvBag3"],["3","1","InvBag4"],["4","1","InvBag5"],["5","1","InvBag6"],["6","1","InvBag7"],["7","1","InvBag8"],["8","0","InvBag9"],["9","0","InvBag10"],

					["10","0","InvBag11"],["11","0","InvBag12"],["12","0","InvBag13"],["13","0","InvBag14"],["14","0","InvBag15"],["15","0","InvBag16"],["16","0","InvBag17"],["17","0","InvBag18"],

					["20","1","InvBag21"],["21","1","InvBag22"],["22","1","InvBag23"],["23","1","InvBag24"],["24","1","InvBag25"],["25","1","InvBag26"],["100","1","InvBag100"],["101","1","InvBag101"],["110","1","InvBag110"],["102","1","InvBag102"],["103","1","InvBag103"],

					["109", "1", "InvBag109"],["111","1","InvBag111"], ["104","1","InvBag104"],["105","1","InvBag105"],["106","1","InvBag106"],["107","1","InvBag107"],["108","1","InvBag108"],["113","1","InvBag113"],["114","1","InvBag114"],["115","1","InvBag115"],["112","1","InvBag112"], 

		

				],

				[

					["0","1","InvStorage1"],["1","1","InvStorage2"],["2","1","InvStorage3"],["3","1","InvStorage4"],["4","1","InvStorage5"],["5","1","InvStorage6"],["6","1","InvStorage7"],["7","1","InvStorage8"],["8","1","InvStorage9"],["9","1","InvStorage10"],

					["10","1","InvStorage11"],["11","1","InvStorage12"],["12","1","InvStorage13"],["14","1","InvStorage14"],["13","1","InvStorage15"],["15","1","InvStorage16"],["16","1","InvStorage17"],["17","1","InvStorage18"],["18","1","InvStorage19"],["19","1","InvStorage20"],

					["20","1","InvStorage21"],["21","1","InvStorage22"],["22","1","InvStorage23"],["23","1","InvStorage24"],["24","1","InvStorage25"],["25","1","InvStorage26"],["26","1","InvStorage27"],["27","1","InvStorage28"],["28","0","InvStorage29"],["29","0","InvStorage30"],					

					["30","1","InvStorage31"],["31","1","InvStorage32"],["32","1","InvStorage33"],["33","1","InvStorage34"],["34","1","InvStorage35"],["35","1","InvStorage36"],["36","1","InvStorage37"],["37","1","InvStorage38"],["38","1","InvStorage39"],["39","1","InvStorage40"],

					["40","1","InvStorage41"],["41","1","InvStorage42"],			["100","1","InvStorageF"],["101","1","InvStorageS"],["102","1","InvStorageC"],["103","1","InvStorageD"],["104","1","InvStorageN"],["105","1","InvStorageH"],["106","1","InvStorageL"],["107","1","InvStorageZ"],

					

				],

				[

					["10", 	"25", 		"50",		"100",		"250",		"500",		"1000",			"2000",		"5000",		"10000",		"20000",			"25000",		"30000",		"35000",				"500000","1000000"],

	/*materials*/		["bCraft", "MaxCapBagM1","MaxCapBagM2","MaxCapBagM3","MaxCapBagM4","MaxCapBagM5","MaxCapBagM6",		"MaxCapBagM7","MaxCapBagM8","MaxCapBagM9","MaxCapBagM10",		"MaxCapBagM11","MaxCapBagM12","MaxCapBagM13",		"MaxCapBag","MaxCapBag",],

	/*foods*/			["Foods", "MaxCapBag6","MaxCapBag8","MaxCapBag10","MaxCapBagF3","MaxCapBagF4","MaxCapBagF5",			"MaxCapBagF6","MaxCapBagF7","MaxCapBagF8","MaxCapBagF9",		"MaxCapBagF10","MaxCapBagF11","MaxCapBagF12",		"MaxCapBag","MaxCapBag",],

	/*mining*/		["Mining", "MaxCapBagT2","MaxCapBag1","MaxCapBag2","MaxCapBag3","MaxCapBag4","MaxCapBag5",			"MaxCapBagMi6","MaxCapBagMi7","MaxCapBagMi8","MaxCapBagMi9",	"MaxCapBagMi10","MaxCapBagMi11","MaxCapBagMi12",		"MaxCapBag","MaxCapBag",],

	/*chopping*/		["Chopping", "MaxCapBagT1","MaxCapBag7","MaxCapBag9","MaxCapBagT3","MaxCapBagT4","MaxCapBagT5",		"MaxCapBagT6","MaxCapBagT7","MaxCapBagT8","MaxCapBagT9",		"MaxCapBagT10","MaxCapBagT11","MaxCapBagT12",		"MaxCapBag","MaxCapBag",],

	/*fishing*/		["Fishing", "MaxCapBagFi0","MaxCapBagFi1","MaxCapBagFi2","MaxCapBagFi3","MaxCapBagFi4","MaxCapBagFi5",	"MaxCapBagFi6","MaxCapBagFi7","MaxCapBagFi8","MaxCapBagFi9",	"MaxCapBagFi10","MaxCapBagFi11","MaxCapBagFi12",		"MaxCapBag","MaxCapBag",],

	/*catching*/		["Bugs", "MaxCapBagB0","MaxCapBagB1","MaxCapBagB2","MaxCapBagB3","MaxCapBagB4","MaxCapBagB5",			"MaxCapBagB6","MaxCapBagB7","MaxCapBagB8","MaxCapBagB9",		"MaxCapBagB10","MaxCapBagB11","MaxCapBagB12",		"MaxCapBag","MaxCapBag",],

	/*trapping*/		["Critters", "Blank","MaxCapBagTr0","MaxCapBagTr1","MaxCapBagTr2","MaxCapBagTr3","MaxCapBagTr4",		"MaxCapBagTr5","MaxCapBagTr6","MaxCapBagTr7","MaxCapBagTr8",	"MaxCapBagTr9","MaxCapBagTr10","MaxCapBagTr11",		"MaxCapBag","MaxCapBag","MaxCapBag",],

	/*Souls*/			["Souls", "Blank","MaxCapBagS0","MaxCapBagS1","MaxCapBagS2","MaxCapBagS3","MaxCapBagS4",				"MaxCapBagS5","MaxCapBagS6","MaxCapBagS7","MaxCapBagS8",		"MaxCapBagS9","MaxCapBagS10","MaxCapBagS11",			"MaxCapBag","MaxCapBag","MaxCapBag",],	

	/**/		/*		["", "MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag",						"MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag","MaxCapBag",],	*/

				

				],

					

               	

				];

				

	}



public static function WeeklySHOP()

    {                    //

        return [    //Each OUTER list:   0 = uiMain shop items (top 2 slots)     1 = all other shop items (bottom 2 slots)

                  //Each list corresponds to a shop item            [ name,  cost,   .png,  description     Do we get a literal item in our inventory that is exactly the same as #3 word]

                  public static function AlchemyDescription() // 0            1     2       3     4                      5            6        7             8                                                     9                                                                           10               11      12      13      14                    15
    {                                          //For bonus given VV        VV this is mainly for Active Orbs that you need to equip
        return [                   // [ "Name",         "#1", "#2", "SumType", "initial bonus",         "CostName1", "CostName2", "CostName3", "CostName4",         "Description, with '{' as number insertion",                                                            0 = passive | 1 = big        Base Costs                    Key input for bonuses map code 


public static function ArcaneUpg() //0        1            2                        3            4                        5                6        7        8            9
    {                        //    Name            Base Cost      cost increase 1.N^lv        Cost TYPE        Max LV (99999 = infinite)    Bonus per LV     Tot UPG req    filler    filler        desc
        return [

public static function ArmoryUpg() //0                1            2                3            4                        5                6        7        8            9
    {                        //    Name                    Cost Multi      cost scaling 1.N^lv    Cost TYPE        Max LV (99999 = inf)    Bonus per LV         Tot UPG req    filler    filler        desc
        return [

public static function ButtonTasks()
    {
        return [ //    Words of description                                                 base Req(B)      scaling type        Scaling Val (N)            Filler
//                                                                                            exponent = B * N^#        # = total button clicks
//                                                                                            linear = B + N * #
//                                                                                            step = B + floor (#/N)  i.e. Req goes up by +1 every N total clicks

public static function ColosseumInfo()
    {             // 0            1                    2            3         4                5                   6                    7                  8                          9                    10                    11                12                     13                    14
        return [ //entry map, Node for Entry Map,  colosseum map, key cost,  X-coord of info,    Y-coord of info,      Score REQ for 2nd c1    Score REQ for c2         Score REQ for c3           Node for c1            Node for c2            Node for c3             X for c1              X for c2                 X for c3

public static function CoralReef()
    {                   //        0        1            2                3            4            5        6        7            8            9                10                11            12            13
        return [      // Description        Max LV        Cost base            Cost^LV        DescWidth        Xbg        Ybg        XcoralLv        YcoralLv        XoffsetcoralLV        YoffsetcoralLV        Xdesc(mid)    Ydesc           maxed out description

public static function GamingPalette()
    {               //                                        vvv  if this is 0, then total bonus = LV#4    if this is 1, then total bonus = LV/(LV+25)#4
        return [  //0         1        2        3                    4        5        6                7            8                9        10
                //R        G        B        name                    bonusQTY    decay?    LVupChance(1inX)    LVupScaling    UnlockChance(1inX)    filler    description

public static function MineheadUPG()
    {
        return [  //List of the grid square bonuses
//
//                    #0-Name            #1-MaxLV        #2-CostScaling        #3-QTYperLV    #4-filler        #5-desc

public static function Occurrences()
    {
        return [  //List of "occurrences" you can find for Research skill, which are then studied with magnifying glasses to get Research EXP

//                    #0-Name            #1-LvREQ to study        #2-MapFoundIn        #3-Xcoord_FoundIn        #4-Ycoord_FoundIn        #5-unused        #6-RollREQ        #7-location hint
public static function OrbletMarket() //0    1                2                    3            4                5                6
    {                        //    Name                Base Cost        cost scale 1.N^lv          Max LV          Bonus per LV        filler            desc
        return [           //
public static function Owlz()     //    Owlz
    {                    //
        return [    //Each list is an upgrade    NAME                    COST            COST EXPONENT            FEATHER PRODUCTION REQ            BONUS DESC(not related, just in order)         This_is_a_description
public static function PetStats()
    {
        return [                  //                     0            1                  2                3                    4                           5
        //    Each LIST is a pet type.         [        Name,     Base Gene type ,        Filler,           Filler                      Filler                Index of pet in the chain                                                        ]
        //                                            filled in via RandoLIST #55                                            i.e. 2 would have the "3rd" easiest difficulty to breed   (0 is easiest)
        //World 1

:pointer2: each overall list is a world, hence why there are only 4 big lists in this one and then the rest are basically nothin
public static function PrayerInfo() //      ID within this list equates to ID of the prayer within the UI
    {                          //          0                                     1                                                           2                                                    3                        4                      5               6                        7                                    8                9
        return [                   // [ "Name" ,                 "Description of bonus",                                     "Description of Curse" ,                  "Base QTY, +1/10th per lv",   "QTY per lv for Curse",   "Soul cost TYPE",   "Soul Cost QTY",             Wave Req to unlock            ID of tower defence (0 = Forest)        Max UPG lv
public static function SpelunkRocks() //0            1                2            3                    4             5                6                7
    {                              //   Name       base POW req multi  base HP    base amber given      inf POW scaling?   scaling per depth    depth appearance      base POW of area
        return [
public static function SushiUPG()
    {
        return [  //List of the grid square bonuses
//
//                    #0-Name                #1-MaxLV        #2-CostScaling        #3-QTYperLV    #4-baseCostmulti        #5-desc
---------
//                                                                        Elemental DMG multi explained:   Fire = 0.5 means that all damage dealt with a fire weapon is 50% lower.  =2 would be 100% more.  =0.01 would be 99% lower

    public static function Titans() //0            1            2               3                4                    5             6                7                8                    9            10                11        12
    {                        //    Name                  Total HP         Map            Node                Xpos                none of these were used, they were gonna be for elemental resistence            Attack type        Attack DMG         Xface    Yface
huh i guess i went with something else, i thought they had elemental resistence
i think i just gave them the elemental type of the auto-generated type given to that map's mobs maybe
-----

public static function UpgradeVault() //0            1            2                3            4                        5                6        7        8            9                                        10
    {                        //    Name製            Base Cost      cost increase 1.N^lv        Filler        Max LV (99999 = infinite)    Bonus per LV     Tot UPG req    filler    filler        desc pt1                                           desc pt 2
public static function ZenithMarket() //0    1                2                    3            4                5                6
    {                        //    Name                Base Cost        cost scale 1.N^lv          Max LV          Bonus per LV        filler            desc
        return [           //
--------
Here's some important ones from "Spelunky"
/26 - Legend talent ordering/
oh i guess thats it
--------
Here's some important ones from "Research"
/32 - order of sushi UPGRADES/
/43 - Royal Armory order of upgrades/