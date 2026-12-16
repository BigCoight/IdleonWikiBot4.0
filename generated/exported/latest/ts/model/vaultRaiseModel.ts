import { GameText } from './gameText';

export interface VaultRaiseModel {
    bundle: string,
    bundleCompanion?: string,
    bundleAdds: number,
    least: number,
    mostShop?: number,
    mostAdds?: number,
    unreached: GameText[]
}
