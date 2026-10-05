import json, re
from collections import Counter
import leaves as L
R=L.R
# call / DNSM table -> repository that holds the rows its key indexes (to be verified at build)
SRC={'Talent':'TalentRepo','TalentCalc':'TalentRepo','TalentEnh':'TalentEnhancementRepo','CardBonus':'CardRepo via IDforCardBonus','CardSetBonuses':'CardSetBonusRepo',
'EtcBonus':'ItemRepo misc via IDforETCbonus','StampBonus':'StampBonusIndexRepo','GoldFoodBonuses':'ItemRepo goldenFood','MealBonus':'CookingMealRepo',
'prayersReal':'WorshipPrayerRepo','GuildBonuses':'GuildBonusRepo','Companions':'CompanionRepo','AchieveStatus':'AchievementRepo','ArcadeBonus':'ArcadeBonusRepo',
'GetBribeBonus':'BribeRepo','Shrine':'ConstructionShrineRepo','SaltLick':'SaltLickRepo','FlurboShop':'DungeonFlurboShopRepo','MainframeBonus':'LabBonusRepo/LabJewelRepo',
'chipBonuses':'LabChipRepo','GetSetBonus':'EquipmentSetRepo','AtomCollider':'AtomColliderRepo','getbonus2':'?','GetBuffBonuses':'ActiveTalentRepo?','Dungon':'?',
'DNSM.AlchBubbles':'AlchemyBubbleRepo','DNSM.AlchVials':'AlchemyVialRepo','DNSM.StarSigns':'StarSignRepo','DNSM.BoxRewards':'PostOfficeBoxUpgradeRepo','DNSM.FamBonusQTYs':'GameClassRepo family',
'Summoning(VaultUpgBonus)':'VaultUpgradeRepo','Summoning(VotingBonusz)':'BallotBonusRepo','Summoning(WinBonus)':'SummoningWinBonusRepo','Summoning(TomeBonus)':'TomeBonusRepo','Summoning(OwlBonuses)':'OrionBonusRepo','Summoning(RooBonuses)':'PoppyBonusRepo','Summoning(GrimoireUpgBonus)':'GrimoireUpgradeRepo',
'Sailing(ArtifactBonus)':'SailingArtifactRepo','Holes(B_UPG)':'HoleBuildingRepo?','Holes(MonumentROGbonuses)':'MonumentRewardRepo','Holes(CosmoBonusQTY)':'CosmoUpgradeRepo','Holes(LampBonuses)':'LampWishRepo','Holes(GambitBonuses)':'GambitBonusRepo','Holes(MeasurementBonusTOTAL)':'HoleMeasurementRepo',
'Labb(SigilBonus)':'AlchemySigilRepo','Divinity(Bonus_Minor)':'DivinityGodRepo','Divinity(Bonus_MAJOR)':'DivinityGodRepo','Divinity(BlesssBonus)':'DivinityGodRepo','Breeding(ShinyBonusS)':'BreedingPetRepo/ShinyLevel','Breeding(PetArenaBonus)':'BreedingArenaBonusRepo',
'RiftStuff(RiftSkillETC)':'RiftSkillMasteryRepo','RiftStuff(RiftSkillBonus,0)':'RiftSkillMasteryRepo','Thingies(FriendBonusStatz)':'?','Thingies(LegendPTS_bonus)':'LegendTalentRepo','Thingies(CoralKidUpgBonus)':'CoralKidUpgradeRepo','Thingies(DancingCoralBonus)':'DancingCoralUpgradeRepo','Thingies(ZenithMarketBonus)':'ZenithMarketUpgradeRepo','Thingies(EmperorBon)':'EmperorBonusRepo',
'GamingStatType(PaletteBonus)':'GamingPaletteRepo','GamingStatType(SuperBitType)':'GamingSuperbitRepo','GamingStatType(MSA_Bonus)':'MsaBonusRepo','Windwalker(CompassBonus)':'CompassUpgradeRepo','ArcaneType(TesseractArcanist)':'TesseractUpgradeRepo',
'FarmingStuffs(ExoticBonusQTY)':'ExoticMarketUpgradeRepo','FarmingStuffs(LankRankUpgBonus)':'FarmingLandRankUpgradeRepo','FarmingStuffs(CropSCbonus)':'FarmingCropScientistRepo','FarmingStuffs(StickerBonus)':'FarmingStickerRepo',
'Summoning2(MeritocBonusz)':'MeritocracyBonusRepo','Minehead(BonusQTY)':'MineheadUpgradeRepo','Minehead(Button_Bonuses)':'ButtonBonusRepo','Spelunk(BigFishBonuses)':'BigFishBonusRepo','Spelunk(ShopUpgBonus)':'SpelunkingUpgradeRepo','RoyalG(StatueBon)':'RoyalStatueRepo',
'Bubbastuff(BubbaRoG_Bonuses)':'BubbaBonusRepo','SushiStuff(RoG_BonusQTY)':'SushiRepo','JellyOperation(RoG_BonusQTY)':'JellyUpgradeRepo','Ninja(PristineBon)':'SneakingItemRepo','ResearchStuff(Grid_Bonus)':'ResearchGridBonusRepo','Dreamstuff(AllShimmerBonuses)':'EquinoxUpgradeRepo/ShimmerChallengeRepo',
'cauldronp2wbonuses(CauldronBonus)':'AlchemyShopRewardRepo?','TrappingStuffs(TrapMGbonus)':'?','RunCodeOfTypeXforThingY(CardLv)':'CardRepo','Summoning(VaultKillzTotal)':'?','ArbitraryCode(StatueBonusGiven)':'StatueRepo'}
import stats as S
def fam(sig):
    f=S.family(sig)
    if f.startswith('ArbitraryCode(StatueBonusGiven'): return 'ArbitraryCode(StatueBonusGiven)'
    if f.startswith('RiftStuff(RiftSkillBonus'): return 'RiftStuff(RiftSkillBonus,0)'
    return f[:-2] if f.endswith('()') else f
def direct_all(key):
    f=R[key]['formula']; out=set()
    for name,args,_ in L.calls(f):
        if name in L.MATH: continue
        la=[L.lit(a) for a in args]
        out.add(name+'('+', '.join(x if x is not None else '·' for x in la)+')')
    for m in L.DN.finditer(f):
        out.add('DNSM.'+m.group(1)+('.'+(m.group(2) or m.group(3).strip('"')) if (m.group(2) or m.group(3)) else ''))
    return out
n=Counter(); stats=[]
for k in R:
    src=[x for x in direct_all(k) if fam(x) in SRC]
    if len(src)>=2: stats.append((k,len(src)))
print('rules with >=2 source terms:',len(stats))
print('pages:',Counter(k.split('.')[0] for k,_ in stats).most_common(60))
json.dump(sorted(stats),open('statset.json','w'),indent=0)
