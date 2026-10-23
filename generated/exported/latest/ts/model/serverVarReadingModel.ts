export interface ServerVarReadingModel {
    taken: string,
    bundle: string,
    updated?: string,
    fields: Record<string, number | number[] | string | string[]>
}
