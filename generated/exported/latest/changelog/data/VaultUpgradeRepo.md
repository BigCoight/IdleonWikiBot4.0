# Vault Upgrade — Account/Upgrade Vault

1.25 → 1.26. *75 changed.*

| | What | Was | Is now |
| --- | --- | --- | --- |
|  | **Bigger Damage** | | |
| | Reads 1 | …ltSTATtype)+q._customBlock_GoldFoodBonuses("BaseDamage")+Math.min(15… | …ltSTATtype)+p._customBlock_GoldFoodBonuses("BaseDamage")+Math.min(15… |
|  | **Natural Talent** | | |
| | Reads 1 | …alent1")+(5*p._customBlock_AchieveStatus(54)+(p._customBlock_FlurboS… | …alent1")+(5*q._customBlock_AchieveStatus(54)+(q._customBlock_FlurboS… |
|  | **Monster Tax** | | |
| | Reads 1 | …+Math.max(1,p._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… | …+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… |
|  | **Bullseye** | | |
| | Reads 1 | …nuses("28")+q._customBlock_GoldFoodBonuses("BaseAcc"))+(k._customBlo… | …nuses("28")+p._customBlock_GoldFoodBonuses("BaseAcc"))+(k._customBlo… |
|  | **Steel Guard** | | |
| | Reads 1 | (-1!=p._customBlock_Dungon()?(t=a.engine.getGameAttribute("DNSM").h.T… | (-1!=q._customBlock_Dungon()?(t=a.engine.getGameAttribute("DNSM").h.T… |
|  | **Evolving Talent** | | |
| | Reads 1 | …er(1,44)+(2*p._customBlock_AchieveStatus(76)+3*p._customBlock_Achiev… | …er(1,44)+(2*q._customBlock_AchieveStatus(76)+3*q._customBlock_Achiev… |
|  | **Massive Whirl** | | |
| | Reads | -- | -- |
|  | **Rapid Arrows** | | |
| | Reads 1 | …Events_20"),z)._PlayerDirection-1,d.gameAttributes.h.DummyNumber=b,g… | …Events_20"),A)._PlayerDirection-1,d.gameAttributes.h.DummyNumber=b,g… |
|  | **Dual Fireballs** | | |
| | Reads 1 | …Events_20"),z)._PlayerDirection-1),_=a.engine.getGameAttribute("Othe… | …Events_20"),A)._PlayerDirection-1),_=a.engine.getGameAttribute("Othe… |
|  | **Weapon Craft** | | |
| | Reads 1 | …onus",10,0)+q._customBlock_GetBribeBonus("30"))+q._customBlock_GetBr… | …onus",10,0)+p._customBlock_GetBribeBonus("30"))+p._customBlock_GetBr… |
|  | **Major Discount** | | |
| | Reads 2 | …_DT1,"^",""+q._customBlock_CommaNotation(m._customBlock_Summoning("V… | …_DT1,"^",""+p._customBlock_CommaNotation(m._customBlock_Summoning("V… |
|  | **Bored to Death** | | |
| | Reads 1 | …+Math.max(1,p._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… | …+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… |
|  | **Knockout!** | | |
| | Reads 1 | …onus",10,0)+q._customBlock_GetBribeBonus("30"))+q._customBlock_GetBr… | …onus",10,0)+p._customBlock_GetBribeBonus("30"))+p._customBlock_GetBr… |
|  | **Stamp Bonanza** | | |
| | Reads 1 | …ype_X=i),2==p._customBlock_MainframeBonus(7)&&2>c.asNumber(a.engine.… | …ype_X=i),2==q._customBlock_MainframeBonus(7)&&2>c.asNumber(a.engine.… |
|  | **Mining Payday$** | | |
| | Reads 1 | …+Math.max(1,p._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… | …+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… |
|  | **Drops for Days** | | |
| | Reads 1 | …t1"),25)))+(q._customBlock_GoldFoodBonuses("DropRatez")+(6*p._custom… | …t1"),25)))+(p._customBlock_GoldFoodBonuses("DropRatez")+(6*q._custom… |
|  | **Slice N Dice** | | |
| | Reads 1 | …ltSTATtype)+q._customBlock_GoldFoodBonuses("BaseDamage")+Math.min(15… | …ltSTATtype)+p._customBlock_GoldFoodBonuses("BaseDamage")+Math.min(15… |
|  | **Go Go Secret Owl** | | |
| | Reads 1 | …18)/100)*(1+4*p._customBlock_Breeding("PetArenaCrucBonus","0",1,0))*… | …18)/100)*(1+p._customBlock_OreMunch("UpgBonus",4,2)/100)*(1+4*q._cus… |
|  | **Boss Decimation** | | |
| | Reads 1 | …("a")&&(-1==p._customBlock_Dungon()?(r=a.engine,_=a.engine.getGameAt… | …("a")&&(-1==q._customBlock_Dungon()?(r=a.engine,_=a.engine.getGameAt… |
|  | **Sleepy Time** | | |
| | Reads 1 | …gainzzALL)+(p._customBlock_ArcadeBonus(6)+(m._customBlock_Windwalker… | …gainzzALL)+(q._customBlock_ArcadeBonus(6)+(m._customBlock_Windwalker… |
|  | **Production Revolution** | | |
| | Reads 1 | …CTIVE)/100)*q._customBlock_AnvilProduceStats("ProdSpdBonusFromAGI") | …CTIVE)/100)*p._customBlock_AnvilProduceStats("ProdSpdBonusFromAGI") |
|  | **Beeg Forge** | | |
| | Reads | -- | -- |
|  | **Stick Snapping** | | |
| | Reads 1 | …onus",10,0)+q._customBlock_GetBribeBonus("30"))+q._customBlock_GetBr… | …onus",10,0)+p._customBlock_GetBribeBonus("30"))+p._customBlock_GetBr… |
|  | **Liquid Knowledge** | | |
| | Reads 1 | …lxpz")/100+(q._customBlock_cauldronp2wbonuses("CauldronBonus",3,1,"0… | …lxpz")/100+(p._customBlock_cauldronp2wbonuses("CauldronBonus",3,1,"0… |
|  | **Bug Knowledge** | | |
| | Reads 1 | ….57)*(2/(1+(q._customBlock_TotalFoodBonuses("CatchingSpeedBoosts")+(… | ….57)*(2/(1+(p._customBlock_TotalFoodBonuses("CatchingSpeedBoosts")+(… |
|  | **Fish Knowledge** | | |
| | Reads 1 | …MULTI")*(1+(q._customBlock_FishingToolkit("EXP")+(k._customBlock_Get… | …MULTI")*(1+(p._customBlock_FishingToolkit("EXP")+(k._customBlock_Get… |
|  | **Dirty Money** | | |
| | Reads 1 | …+Math.max(1,p._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… | …+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… |
|  | **Recipe for Profit** | | |
| | Reads 1 | …+Math.max(1,p._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… | …+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… |
|  | **Straight to Storage** | | |
| | Reads 1 | …nt(295)),1==q._customBlock_IsXYmouseWithinBounds(this.actor.getX()-8… | …nt(295)),1==p._customBlock_IsXYmouseWithinBounds(this.actor.getX()-8… |
|  | **Bubble Money** | | |
| | Reads 1 | …+Math.max(1,p._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… | …+Math.max(1,q._customBlock_getbonus2(1,433,-1))*k._customBlock_getLO… |
|  | **Drip Drip Drip** | | |
| | Reads | -- | -- |
|  | **Active Learning** | | |
| | Reads 1 | ….ExpActive)+p._customBlock_Shrine(6))/100)*(1+c.asNumber(n.__cast(a.… | ….ExpActive)+q._customBlock_Shrine(6))/100)*(1+c.asNumber(n.__cast(a.… |
|  | **Stunning Talent** | | |
| | Reads 1 | …alent3")+(5*p._customBlock_AchieveStatus(166)+10*p._customBlock_Achi… | …alent3")+(5*q._customBlock_AchieveStatus(166)+10*q._customBlock_Achi… |
|  | **Bug Power En Masse$** | | |
| | Reads 1 | p._customBlock_WorkbenchStuff("AdditionExtraDMG",0,0)*(1+c.asNumber(a… | q._customBlock_WorkbenchStuff("AdditionExtraDMG",0,0)*(1+c.asNumber(a… |
|  | **Vial Overtune** | | |
| | Reads 1 | …atDNzz=s,2==p._customBlock_MainframeBonus(10)?2*(1+c.asNumber(a.engi… | …atDNzz=s,2==q._customBlock_MainframeBonus(10)?2*(1+c.asNumber(a.engi… |
|  | **Active Murdering** | | |
| | Reads 1 | "CoinDropMulti"==e?1+m._customBlock_Companions(38):"PetBonusTokensOwn… | (1+m._customBlock_Summoning("VaultUpgBonus",43,0)/100)*(x._customBloc… |
|  | **Card Retirement** | | |
| | Reads | -- | -- |
|  | **Go Go Secret Kangaroo Mouse** | | |
| | Reads 1 | …)/100)*(1+3*p._customBlock_Breeding("PetArenaCrucBonus","0",7,0))*(1… | …)/100)*(1+3*q._customBlock_Breeding("PetArenaCrucBonus","0",7,0))*(1… |
|  | **All Armoured Up** | | |
| | Reads 1 | (-1!=p._customBlock_Dungon()?(t=a.engine.getGameAttribute("DNSM").h.T… | (-1!=q._customBlock_Dungon()?(t=a.engine.getGameAttribute("DNSM").h.T… |
|  | **Buildie Sheepie** | | |
| | Reads | -- | -- |
|  | **Quest KAPOW!** | | |
| | Reads | -- | -- |
|  | **Critters 'n Souls** | | |
| | Reads | -- | -- |
|  | **Special Talent** | | |
| | Reads 1 | …(Math.floor(p._customBlock_GuildBonuses(11))+(p._customBlock_FlurboS… | …(Math.floor(q._customBlock_GuildBonuses(11))+(q._customBlock_FlurboS… |
|  | **Kitchen Dream-mare** | | |
| | Reads 1 | …,0)/100)*(1+q._customBlock_MealBonus("zMealFarm")*Math.ceil((c.asNum… | …,0)/100)*(1+p._customBlock_MealBonus("zMealFarm")*Math.ceil((c.asNum… |
|  | **Lab Knowledge** | | |
| | Reads | -- | -- |
|  | **Foraging Forever** | | |
| | Reads 1 | …s")[_+(27+4*p._customBlock_Breeding("TerritoryID","0",i,42))\|0]&&(r=… | …s")[_+(27+4*q._customBlock_Breeding("TerritoryID","0",i,42))\|0]&&(r=… |
|  | **Pet Punchies** | | |
| | Reads 1 | (1+p._customBlock_Breeding("PetUpgBONUS","0",6,0)/100)*(1+m._customBl… | (1+q._customBlock_Breeding("PetUpgBONUS","0",6,0)/100)*(1+m._customBl… |
|  | **Breeding Knowledge** | | |
| | Reads 1 | …MULTI")*(1+(p._customBlock_getbonus2(1,372,-1)+p._customBlock_Mainfr… | …MULTI")*(1+(q._customBlock_getbonus2(1,372,-1)+q._customBlock_Mainfr… |
|  | **Cooking Knowledge** | | |
| | Reads 1 | ….h[42][9])+(q._customBlock_MealBonus("CookExp")+(c.asNumber(a.engine… | ….h[42][9])+(p._customBlock_MealBonus("CookExp")+(c.asNumber(a.engine… |
|  | **Speedy Sailing** | | |
| | Reads 1 | …sGiven24")+(q._customBlock_MealBonus("Sailing")+(c.asNumber(a.engine… | …sGiven24")+(p._customBlock_MealBonus("Sailing")+(c.asNumber(a.engine… |
|  | **Artifact Find Chance** | | |
| | Reads 1 | …[0\|t][0]))+(p._customBlock_Breeding("ShinyBonusS","Nah",21,-1)+(20*m… | …[0\|t][0]))+(q._customBlock_Breeding("ShinyBonusS","Nah",21,-1)+(20*m… |
|  | **Skulltrick** | | |
| | Reads | -- | -- |
|  | **Go Go Bubba the Seal** | | |
| | Reads 1 | …)/100)*(1+2*p._customBlock_Breeding("PetArenaCrucBonus","0",10,0))*(… | …)/100)*(1+2*q._customBlock_Breeding("PetArenaCrucBonus","0",10,0))*(… |
|  | **Ocean Knowledge** | | |
| | Reads 1 | …MULTI")*(1+(p._customBlock_getbonus2(1,326,-1)+(c.asNumber(a.engine.… | …MULTI")*(1+(q._customBlock_getbonus2(1,326,-1)+(c.asNumber(a.engine.… |
|  | **Sailing Loot** | | |
| | Reads 1 | (1+(p._customBlock_Labb("SigilBonus","Blank",21,0)+(m._customBlock_Sa… | (1+(q._customBlock_Labb("SigilBonus","Blank",21,0)+(m._customBlock_Sa… |
|  | **Mega Bits** | | |
| | Reads 1 | …",3,0)/100)*Math.max(1,m._customBlock_GamingStatType("SnailStuff",2,… | …",3,0)/100)*(1+p._customBlock_OreMunch("UpgBonus",0,4)/100)*Math.max… |
|  | **Gamer Knowledge** | | |
| | Reads 1 | …amingExp")+(q._customBlock_MealBonus("GamingExp")+(c.asNumber(a.engi… | …amingExp")+(p._customBlock_MealBonus("GamingExp")+(c.asNumber(a.engi… |
|  | **Collection Cashout** | | |
| | Reads | -- | -- |
|  | **Divinity Points** | | |
| | Reads | -- | -- |
|  | **Divine Knowledge** | | |
| | Reads 1 | …R",0,6))*(1+p._customBlock_getbonus2(1,506,-1)/100)*(1+m._customBloc… | …R",0,6))*(1+q._customBlock_getbonus2(1,506,-1)/100)*(1+m._customBloc… |
|  | **Smarter Villagers** | | |
| | Reads 1 | …,0)/100)*(1+p._customBlock_ArcadeBonus(38)/100)*(1+m._customBlock_Su… | …,0)/100)*(1+q._customBlock_ArcadeBonus(38)/100)*(1+m._customBlock_Su… |
|  | **Super Slab** | | |
| | Reads 1 | …MULTI")*(1+(p._customBlock_getbonus2(1,326,-1)+(c.asNumber(a.engine.… | …MULTI")*(1+(q._customBlock_getbonus2(1,326,-1)+(c.asNumber(a.engine.… |
|  | **Better Captains** | | |
| | Reads 1 | …,45,0)/100)*q._customBlock_MenagerieStuff("NightmarinerBon",1,0)*(1+… | …,45,0)/100)*p._customBlock_MenagerieStuff("NightmarinerBon",1,0)*(1+… |
|  | **Big Blessings** | | |
| | Reads 1 | …nus",76,0)+(q._customBlock_JellyOperation("RoG_BonusQTY",49,0)+q._cu… | …nus",76,0)+(p._customBlock_JellyOperation("RoG_BonusQTY",49,0)+p._cu… |
|  | **Farming Knowledge** | | |
| | Reads 1 | …nus,15",0)+(q._customBlock_MealBonus("zFarmExp")+(p._customBlock_Arc… | …nus,15",0)+(p._customBlock_MealBonus("zFarmExp")+(q._customBlock_Arc… |
|  | **Croppius Evolvius** | | |
| | Reads | -- | -- |
|  | **Properly Funded Research** | | |
| | Reads 1 | (1+p._customBlock_MainframeBonus(17)/100)*(1+(m._customBlock_Summonin… | (1+q._customBlock_MainframeBonus(17)/100)*(1+(m._customBlock_Summonin… |
|  | **Raw Damage** | | |
| | Reads 1 | …onus",10,0)+q._customBlock_GetBribeBonus("30"))+q._customBlock_GetBr… | …onus",10,0)+p._customBlock_GetBribeBonus("30"))+p._customBlock_GetBr… |
|  | **Finders Keepers** | | |
| | Reads 1 | …onus",7,0)+(p._customBlock_Labb("SigilBonus","Blank",23,0)+(p._custo… | …onus",7,0)+(q._customBlock_Labb("SigilBonus","Blank",23,0)+(q._custo… |
|  | **Sneaking Knowledge** | | |
| | Reads 1 | …,0)/100)*(1+p._customBlock_ArcadeBonus(52)/100)*(1+m._customBlock_Ni… | …,0)/100)*(1+q._customBlock_ArcadeBonus(52)/100)*(1+m._customBlock_Ni… |
|  | **White Essentials** | | |
| | Reads 1 | …sGiven27")+(p._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(… | …sGiven27")+(q._customBlock_ArcadeBonus(34)+m._customBlock_Summoning(… |
|  | **Summoning Knowledge** | | |
| | Reads 1 | …?Math.max(1,p._customBlock_getbonus2(1,596,-1))*x._customBlock_Skill… | …?Math.max(1,q._customBlock_getbonus2(1,596,-1))*x._customBlock_Skill… |
|  | **Bigger Better Beans** | | |
| | Reads 1 | …s",15,0)+(5*p._customBlock_AchieveStatus(363)+(m._customBlock_Farmin… | …s",15,0)+(5*q._customBlock_AchieveStatus(363)+(m._customBlock_Farmin… |
|  | **24 Karat Foods** | | |
| | Reads 1 | …X("GFood")+(p._customBlock_AchieveStatus(37)+(c.asNumber(a.engine.ge… | …X("GFood")+(q._customBlock_AchieveStatus(37)+(c.asNumber(a.engine.ge… |
|  | **Rest of the Essentials** | | |
| | Reads | -- | -- |
