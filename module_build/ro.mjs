import { ClassicLevel } from "classic-level";
const db = new ClassicLevel(process.argv[2], { valueEncoding: "json", createIfMissing: false, readOnly: true });
const out = [];
for await (const [key, value] of db.iterator()) if (key.startsWith("!actors!")) out.push(value);
await db.close();
console.log(JSON.stringify(out));
