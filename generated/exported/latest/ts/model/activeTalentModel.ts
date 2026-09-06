import { GameText } from './gameText';

export interface ActiveTalentModel {
    name: GameText,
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
