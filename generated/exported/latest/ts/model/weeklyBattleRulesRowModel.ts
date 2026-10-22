export interface WeeklyBattleRulesRowModel {
    base: number,
    offset: number,
    per: number,
    clouds: number[],
    difficulties: number,
    tasks?: number[],
    logDivisor?: number
}
