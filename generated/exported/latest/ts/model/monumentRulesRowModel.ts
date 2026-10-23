import { JusticeChangeModel } from './justiceChangeModel';
import { JusticePickModel } from './justicePickModel';
import { JusticeRedrawModel } from './justiceRedrawModel';

export interface MonumentRulesRowModel {
    letters: Record<string, number>,
    every: number,
    picks: JusticePickModel[],
    redraws: JusticeRedrawModel[],
    changes: JusticeChangeModel[],
    prefix?: string,
    namesList?: number
}
