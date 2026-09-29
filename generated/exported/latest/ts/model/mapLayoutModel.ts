import { MapCreatedActorModel } from './mapCreatedActorModel';
import { MapLayerModel } from './mapLayerModel';
import { MapPlacedActorModel } from './mapPlacedActorModel';
import { MapRegionModel } from './mapRegionModel';

export interface MapLayoutModel {
    id: number,
    name: string,
    width: number,
    height: number,
    tileWidth?: number,
    tileHeight?: number,
    groundFromCode?: string,
    layers?: Record<string, MapLayerModel>,
    actors?: Record<string, MapPlacedActorModel>,
    regions?: Record<string, MapRegionModel>,
    backdropFromCode?: string,
    createdFromCode?: Record<string, MapCreatedActorModel>
}
