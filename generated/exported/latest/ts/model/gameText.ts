
export class GameText extends String {
    /** The text as the game ships it, underscores and all. */
    readonly raw: string;

    constructor(raw: string) {
        super(GameText.shown(raw));
        this.raw = raw;
    }

    /** The readable form: underscores become spaces, and so does a `|` that
     *  is not the first character, which some descriptions use as a line
     *  break. */
    static shown(raw: string): string {
        let result = raw.split("_").join(" ");
        if (result.slice(0, 1) !== "|") {
            result = result.split("|").join(" ");
        }
        return result.trim();
    }

    /** The readable form, for a caller who would rather ask than coerce. */
    get text(): string {
        return this.valueOf();
    }

    toJSON(): string {
        return this.valueOf();
    }
}
