export interface MapLayerModel {
    id: number,
    name: string,
    order: number,
    opacity?: number,
    blendMode?: string,
    visible?: boolean,
    kind?: string,
    resourceId?: number
}
