export interface StatBonusPlaceModel {
    id: string,
    kind: string,
    start?: number,
    end?: number,
    name?: string,
    replaces?: boolean,
    fixed?: number,
    includes?: string[]
}
