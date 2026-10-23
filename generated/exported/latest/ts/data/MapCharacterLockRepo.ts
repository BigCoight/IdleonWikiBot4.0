import { MapCharacterLockModel } from '../model/mapCharacterLockModel';

export class MapCharacterLockBase { constructor(public index: number, public data: MapCharacterLockModel) { } }



export const initMapCharacterLockRepo = () => {
    return [    
        new MapCharacterLockBase(0, <MapCharacterLockModel>{
            "mapIndex": 255,
            "characters": 2
        }),
        new MapCharacterLockBase(1, <MapCharacterLockModel>{
            "mapIndex": 259,
            "characters": 3
        }),
        new MapCharacterLockBase(2, <MapCharacterLockModel>{
            "mapIndex": 261,
            "characters": 3
        }),
        new MapCharacterLockBase(3, <MapCharacterLockModel>{
            "mapIndex": 303,
            "characters": 5
        }),
        new MapCharacterLockBase(4, <MapCharacterLockModel>{
            "mapIndex": 311,
            "characters": 6
        }),
        new MapCharacterLockBase(5, <MapCharacterLockModel>{
            "mapIndex": 305,
            "characters": 2
        }),
        new MapCharacterLockBase(6, <MapCharacterLockModel>{
            "mapIndex": 317,
            "characters": 6
        }),
        new MapCharacterLockBase(7, <MapCharacterLockModel>{
            "mapIndex": 325,
            "characters": 11
        }),
        new MapCharacterLockBase(8, <MapCharacterLockModel>{
            "mapIndex": 320,
            "characters": 5
        }),
        new MapCharacterLockBase(9, <MapCharacterLockModel>{
            "mapIndex": 324,
            "characters": 7
        })    
]
}
