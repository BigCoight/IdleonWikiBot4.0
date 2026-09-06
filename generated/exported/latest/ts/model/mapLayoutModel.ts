import { CreatedActorModel } from './createdActorModel';
import { MapLayerModel } from './mapLayerModel';
import { MapRegionModel } from './mapRegionModel';
import { PlacedActorModel } from './placedActorModel';

export interface MapLayoutModel {
    id: number,
    name: string,
    width: number,
    height: number,
    tileWidth?: number,
    tileHeight?: number,
    groundFromCode?: string,
    layers?: Record<string, MapLayerModel>,
    actors?: Record<string, PlacedActorModel>,
    regions?: Record<string, MapRegionModel>,
    backdropFromCode?: string,
    createdFromCode?: Record<string, CreatedActorModel>
}
