export interface BossHitModel {
    kind: string,
    id?: string,
    damage?: number,
    defence0?: number,
    seconds?: number,
    heal?: number | number[],
    share?: number,
    cap?: number
}
