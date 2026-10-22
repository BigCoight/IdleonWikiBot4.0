export interface ServerVarModel {
    name: string,
    value: number | number[] | string | string[],
    taken: string,
    updated?: string
}
