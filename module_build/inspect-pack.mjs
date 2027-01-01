/**
 * Read a compiled pack without damaging it.
 *
 * LevelDB opens read-write by default, and a read-write open of a pack that
 * is not being written can truncate it -- this repo lost a built bestiary
 * that way. `readOnly` and `createIfMissing: false` make an accidental write
 * impossible and a wrong path an error rather than a new empty database.
 *
 *   node module_build/inspect-pack.mjs dist/umberhall/packs/umberhall-bestiary
 *   node module_build/inspect-pack.mjs <pack> --full     # whole documents
 */
import { ClassicLevel } from "classic-level";

const [, , dir, ...flags] = process.argv;
if (!dir) {
    console.error("usage: node module_build/inspect-pack.mjs <pack dir> [--full]");
    process.exit(1);
}

const db = new ClassicLevel(dir, { valueEncoding: "json", createIfMissing: false, readOnly: true });
const actors = [];
const keys = {};
for await (const [key, value] of db.iterator()) {
    keys[key.split("!")[1]] = (keys[key.split("!")[1]] ?? 0) + 1;
    if (key.startsWith("!actors!")) actors.push(value);
}
await db.close();

if (flags.includes("--full")) {
    console.log(JSON.stringify(actors, null, 1));
} else {
    console.log("keys:", keys);
    for (const a of actors.sort((x, y) => x.name.localeCompare(y.name))) {
        const s = a.system ?? {};
        console.log(`  ${a.name.padEnd(32)} ${a.type.padEnd(10)}`
            + ` hp ${String(s.hp?.max ?? "-").padStart(3)}`
            + ` def ${String(s.opposition?.defense ?? "-").padStart(2)}`
            + ` atk ${String(s.opposition?.attack ?? "-").padStart(2)}`
            + ` mor ${String(s.morale?.value ?? "-").padStart(2)}`);
    }
}
