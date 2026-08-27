import { VendorStockModel } from './vendorStockModel';

export interface VendorModel {
    mapIndex: number,
    stock?: VendorStockModel[]
}
