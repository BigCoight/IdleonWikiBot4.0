export interface ActiveTalentModel {
    name: string,
    k?: number,
    d?: number,
    s?: number,
    inputReq?: number,
    cooldown?: number,
    castTime?: number,
    manaCost?: number,
    afkRange?: number,
    afkType?: string,
    afkActivity?: number
}
