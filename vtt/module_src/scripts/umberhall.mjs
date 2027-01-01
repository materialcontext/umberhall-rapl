/**
 * Umberhall runtime helpers for Foundry VTT v14.
 * Everything here is table-driven: the RollTables in the Adventure are the single source of truth,
 * this script only rolls them, reports to the GM, and builds improvised scenes.
 * API: game.modules.get("umberhall").api
 */
import { openClocks } from "./clocks.mjs";
import { openQuietTimer, quietTick } from "./quiet.mjs";
import { openGauge, setGauge, sluice, banksWalk, banksHazard } from "./banks.mjs";
const MODULE = "umberhall";
const T = name => game.tables.getName(`Umberhall: ${name}`);
const gm = () => ChatMessage.getWhisperRecipients("GM").map(u => u.id);
const say = (title, body) => ChatMessage.create({ content: `<h3>${title}</h3>${body}`, whisper: gm(), speaker: { alias: "Umberhall" } });
const strip = html => (html ?? "").replace(/<p>|<\/p>/g, "");
const resultText = r => [r?.name, strip(r?.description ?? r?.text)].filter(Boolean).join(". ");

let DATA = null;
async function data() {
  if (!DATA) DATA = await (await fetch(`modules/${MODULE}/scripts/umberhall-data.json`)).json();
  return DATA;
}

const LAYERS = {
  maze:       { label: "Maze", table: "Encounters: Maze", locality: "The Mourning Shears cuts a new straight gap nearby: a one-turn shortcut between two adjacent walks." },
  manor:      { label: "Manor & Undercroft", table: "Encounters: Manor & Undercroft", locality: "The ruin settles. In U1, a collapse: DEX save (target 10) or 1d6." },
  cisterns:   { label: "Root Cisterns", table: "Encounters: Root Cisterns", locality: "The water rises one step (R5). At step 2 the Siphon (P16) floods and the Pale Road is cut." },
  road:       { label: "Pale Road", table: "Encounters: Pale Road", locality: "Traffic: a coffin-cart on the rails. Step into a niche or DEX save (target 8), 2d6." },
  unfinished: { label: "The Unfinished", table: "Encounters: Unfinished", locality: "Each PC not touching something real: CON save (target 10) or a Sketched mark." },
  quiet:      { label: "Quiet Side", table: "Encounters: Quiet Side", locality: "Every PC on the Quiet Side loses a further WIS round." },
  mouse:      { label: "Mouse-size", table: null, locality: "Something enormous passes: a boot, a broom, a rat the size of a horse." },
};

async function choose(title, fields) {
  const { DialogV2 } = foundry.applications.api;
  return DialogV2.wait({
    window: { title }, content: fields, rejectClose: false,
    buttons: [{ action: "ok", label: "Go", default: true, callback: (ev, button) => Object.fromEntries(new FormData(button.form)) }],
  });
}
const select = (name, opts, label) =>
  `<div class="form-group"><label>${label}</label><select name="${name}">${Object.entries(opts).map(([k, v]) => `<option value="${k}">${v}</option>`).join("")}</select></div>`;

/* ---------------- Hazard die ---------------- */
async function hazardDie({ layer, night } = {}) {
  if (!layer) {
    const f = await choose("Umberhall: hazard die", select("layer", Object.fromEntries(Object.entries(LAYERS).map(([k, v]) => [k, v.label])), "Layer") +
      `<div class="form-group"><label>Night (maze only)</label><input type="checkbox" name="night"></div>`);
    if (!f) return; layer = f.layer; night = !!f.night;
  }
  const L = LAYERS[layer];
  const turn = (game.settings.get(MODULE, "hazardTurn") ?? 0) + 1;
  await game.settings.set(MODULE, "hazardTurn", turn);
  const roll = await new Roll("1d6").evaluate();
  const v = roll.total; let body = "";
  const enc = async () => {
    const t = L.table && T(L.table); if (!t) return null;
    const r = await t.draw({ displayChat: false, roll: (layer === "maze" && night) ? new Roll("1d10+1") : undefined });
    return r.results[0];
  };
  if (v === 1) { const r = await enc(); body = r ? `<b>Encounter:</b> ${r.name}` : "<b>Encounter</b> (no table for this layer)"; }
  else if (v === 2) { const r = await enc(); body = r ? `<b>Sign</b> of the next encounter: ${strip(r.description).replace(/^<strong>Sign:<\/strong>\s*/, "")}<br><i>(Next encounter will be: ${r.name})</i>` : "<b>Sign.</b>"; }
  else if (v === 3) { body = `<b>Locality:</b> ${L.locality}`; if (layer === "quiet") await quietTick(1); }
  else if (v === 4) body = "<b>Light:</b> torches gutter; one lit more than three turns ago goes out.";
  else if (v === 5) body = "<b>Weariness:</b> rest this turn or −1 on all rolls until they do.";
  else body = turn % 2 ? "<b>The Lodger's cat</b> is watching from somewhere." : "<b>A rabbit.</b> (WIS save, target 12, to notice it's taking notes.)";
  return say(`Hazard die (${L.label}, turn ${turn}): ${v}`, body);
}

/* ---------------- Maze pointcrawl ---------------- */
async function mazeWalk() {
  const D = await data();
  const courts = [...new Set(D.routes.flatMap(r => [r.a, r.b]))].sort((x, y) => x.localeCompare(y, undefined, { numeric: true }));
  const f1 = await choose("Umberhall: walk the maze", select("from", Object.fromEntries(courts.map(c => [c, c])), "From court"));
  if (!f1) return;
  const walks = D.routes.filter(r => r.a === f1.from || r.b === f1.from);
  const f2 = await choose(`From ${f1.from}`, select("i", Object.fromEntries(walks.map((r, i) => [i, `to ${r.a === f1.from ? r.b : r.a} (${r.ft} ft, ${r.j} junctions)`])), "Walk") +
    `<div class="form-group"><label>Guided, mapped or chalked?</label><input type="checkbox" name="guided"></div>
     <div class="form-group"><label>Night?</label><input type="checkbox" name="night"></div>`);
  if (!f2) return;
  const w = walks[Number(f2.i)], to = w.a === f1.from ? w.b : w.a;
  const turns = Math.max(1, Math.floor(w.ft / 100));
  const guided = !!f2.guided;
  const lines = [`<b>${f1.from} → ${to}</b>: ${w.ft} ft, ${w.j} junctions, ${turns} turn(s).`];
  if (w.j >= 3 && !guided) {
    const others = walks.filter(x => x !== w).map(x => x.a === f1.from ? x.b : x.a);
    const alt = others.length ? others[Math.floor(Math.random() * others.length)] : null;
    lines.push(`Leader makes a <b>WIS save (target 8)</b>. On a failure they arrive at <b>${alt ?? "a dead end"}</b> instead${alt ? "" : " (lose a turn and roll the hazard die again)"}.`);
  }
  const nooks = Object.entries(D.nooks).filter(([, n]) => (n.route[0] === w.a && n.route[1] === w.b) || (n.route[0] === w.b && n.route[1] === w.a));
  for (const [id, n] of nooks) lines.push(`A dead end off this walk leads ${n.ft} ft in to <b>${id}</b>, if they explore.`);
  await say("Maze walk", lines.join("<br>"));
  const rolls = guided ? Math.ceil(turns / 2) : turns;
  for (let i = 0; i < rolls; i++) await hazardDie({ layer: "maze", night: !!f2.night });
}

/* ---------------- Improvised scenes: Road stretches and the deeper Unfinished ---------------- */
const G = 100; // px per 5-ft square
const px = v => Math.round(v * G);
const W = (x0, y0, x1, y1, o = {}) => ({ c: [px(x0), px(y0), px(x1), px(y1)], ...o });
const DOOR = { door: 1, ds: 0 }, LOCKED = { door: 1, ds: 2 }, SECRET = { door: 2, ds: 0 };

/** Rectangle walls with gaps: [{side:'N'|'S'|'E'|'W', a, b, door}] (door object makes the gap a door). */
function rectWalls(x0, y0, x1, y1, gaps = []) {
  const out = [];
  const sides = { N: [x0, y0, x1, y0, true], S: [x0, y1, x1, y1, true], W: [x0, y0, x0, y1, false], E: [x1, y0, x1, y1, false] };
  for (const [s, [ax, ay, bx, by, h]] of Object.entries(sides)) {
    const lo = h ? ax : ay, hi = h ? bx : by;
    const gs = gaps.filter(g => g.side === s).sort((p, q) => p.a - q.a);
    let cur = lo;
    for (const g of [...gs, { a: hi, b: hi }]) {
      if (g.a > cur) out.push(h ? W(cur, ay, g.a, ay) : W(ax, cur, ax, g.a));
      if (g.door) out.push(h ? W(g.a, ay, g.b, ay, g.door) : W(ax, g.a, ax, g.b, g.door));
      cur = Math.max(cur, g.b);
    }
  }
  return out;
}
const rect = (x0, y0, x1, y1, fill, o = {}) => ({ shape: { type: "r", width: px(x1 - x0), height: px(y1 - y0) }, x: px(x0), y: px(y0),
  fillType: 1, fillColor: fill, fillAlpha: o.alpha ?? 1, strokeWidth: o.stroke ?? 0, strokeColor: o.strokeColor ?? "#000000", strokeAlpha: 1, hidden: !!o.hidden, locked: true });
const ell = (cx, cy, r, fill, o = {}) => ({ shape: { type: "e", width: px(2 * r), height: px(2 * r) }, x: px(cx - r), y: px(cy - r),
  fillType: 1, fillColor: fill, fillAlpha: o.alpha ?? 1, strokeWidth: o.stroke ?? 0, strokeColor: o.strokeColor ?? "#000000", strokeAlpha: 1, locked: true });
const label = (x, y, text, o = {}) => ({ shape: { type: "r", width: px(o.w ?? 12), height: px(1.2) }, x: px(x), y: px(y), fillType: 0,
  strokeWidth: 0, text, fontSize: o.size ?? 34, textColor: o.color ?? "#f3e3b0", hidden: o.hidden ?? true, locked: true });
const lamp = (x, y, o = {}) => ({ x: px(x), y: px(y), config: { dim: o.dim ?? 20, bright: o.bright ?? 5, color: o.color ?? "#b3261e", alpha: o.alpha ?? 0.5,
  animation: { type: o.anim ?? "torch", speed: 2, intensity: 3 } } });

const DEPTH_NAME = d => d <= 1 ? "Pike" : d <= 3 ? "Loach" : d <= 5 ? "Cod" : "Goby";
const ROAD = { y0: 8, y1: 12, len: 40, h: 20 };

/** Feature builders keyed by the Location roll (d12+Depth). Each returns walls/drawings/lights plus road-wall gaps. */
const FEATURES = {
  milepost: () => ({ drawings: [rect(19.6, 7.4, 20.4, 8, "#8a97a6")], top: [], bot: [] }),
  spurgate: () => ({ walls: [...rectWalls(18, 0, 22, 8, [{ side: "S", a: 18, b: 22 }, { side: "N", a: 19, b: 21 }]), W(19, 3, 21, 3, LOCKED)],
    drawings: [rect(18, 0, 22, 8, "#3a3f47")], top: [{ a: 18, b: 22 }], bot: [] }),
  siding: () => ({ walls: rectWalls(12, 4, 28, 8, [{ side: "S", a: 12, b: 28 }]), drawings: [rect(12, 4, 28, 8, "#40454d"), rect(15, 5, 21, 7, "#5b4636", { stroke: 4 })], top: [{ a: 12, b: 28 }], bot: [] }),
  siphon: () => ({ drawings: [rect(19, 0, 21, 20, "#3f7fb0", { alpha: 0.75 })], top: [{ a: 19, b: 21 }], bot: [{ a: 19, b: 21 }],
    walls: [W(19, 0, 19, 8), W(21, 0, 21, 8), W(19, 12, 19, 20), W(21, 12, 21, 20)] }),
  niches: () => { const walls = [], drawings = [], top = [], bot = [];
    for (let x = 4; x < 38; x += 4) { top.push({ a: x, b: x + 1 }); bot.push({ a: x + 2, b: x + 3 });
      walls.push(...rectWalls(x, 7, x + 1, 8, [{ side: "S", a: x, b: x + 1 }]), ...rectWalls(x + 2, 12, x + 3, 13, [{ side: "N", a: x + 2, b: x + 3 }]));
      drawings.push(rect(x, 7, x + 1, 8, "#6d7480"), rect(x + 2, 12, x + 3, 13, "#6d7480")); }
    return { walls, drawings, top, bot }; },
  sunshaft: () => ({ drawings: [ell(20, 10, 2, "#fff6c8", { alpha: 0.5 })], lights: [lamp(20, 10, { dim: 25, bright: 12, color: "#fff2c0", alpha: 0.6, anim: "none" })], top: [], bot: [] }),
  waystation: () => ({ walls: rectWalls(12, 12, 24, 19, [{ side: "N", a: 17, b: 19, door: DOOR }]), drawings: [rect(12, 12, 24, 19, "#4a4f58")], top: [], bot: [{ a: 17, b: 19 }], door: true }),
  toll: () => ({ walls: [W(24, 8, 24, 9.5), W(24, 9.5, 24, 10.5, DOOR), W(24, 10.5, 24, 12), ...rectWalls(25, 12, 29, 15, [{ side: "N", a: 26, b: 27, door: DOOR }])],
    drawings: [rect(25, 12, 29, 15, "#4a4f58")], top: [], bot: [{ a: 26, b: 27 }] }),
  well: () => ({ walls: rectWalls(16, 3, 22, 8, [{ side: "S", a: 18, b: 20, door: DOOR }]), drawings: [rect(16, 3, 22, 8, "#4a4f58"), ell(19, 5.5, 1, "#9aa35a", { stroke: 6, strokeColor: "#2d2a26" })], top: [{ a: 18, b: 20 }], bot: [] }),
  collapse: () => { const g = 10 + Math.floor(Math.random() * 3);
    return { walls: [W(20, 8, 20, g), W(20, g + 1, 20, 12)], drawings: [rect(18, 8, 23, 12, "#6f7680", { alpha: 0.85 })], top: [], bot: [] }; },
  countertunnel: () => ({ walls: [W(25, 0, 25, 8), W(28, 0, 28, 8), W(25, 12, 25, 20), W(28, 12, 28, 20)], drawings: [rect(25, 0, 28, 20, "#5a3a33", { alpha: 0.9 })], top: [{ a: 25, b: 28 }], bot: [{ a: 25, b: 28 }] }),
  fair: () => ({ walls: rectWalls(6, 12, 34, 19.5, [{ side: "N", a: 14, b: 26 }]), drawings: [rect(6, 12, 34, 19.5, "#4d3f52"),
    ...[8, 12, 16, 22, 26, 30].map(x => rect(x, 16.5, x + 2.5, 18.5, "#8a6b2a", { stroke: 3 }))], lights: [lamp(20, 16, { color: "#f0c070", dim: 30, bright: 10 })], top: [], bot: [{ a: 14, b: 26 }] }),
  bridge: () => ({ drawings: [rect(16, 8, 24, 12, "#050505"), rect(16, 9.6, 24, 10.4, "#d8d2c0", { stroke: 2 })], top: [], bot: [] }),
  crypt: () => ({ walls: rectWalls(12, 1, 28, 8, [{ side: "S", a: 19, b: 21, door: LOCKED }]), drawings: [rect(12, 1, 28, 8, "#2e2a33", { stroke: 8, strokeColor: "#6b5f73" })], top: [{ a: 19, b: 21 }], bot: [] }),
  flooded: () => ({ drawings: [rect(0, 8, 40, 12, "#2f5f86", { alpha: 0.7 })], top: [], bot: [] }),
  surfaces: () => ({ walls: [W(32, 8, 32, 12)], drawings: [rect(32, 8, 40, 12, "#111111"), ...[0, 1, 2, 3, 4].map(i => rect(28 + i * 0.8, 8.2, 28.6 + i * 0.8, 11.8, "#9aa4ae"))], top: [], bot: [] }),
};
const LOCATION_FEATURE = v => v <= 3 ? "milepost" : ["spurgate", "siding", "siphon", "niches", "sunshaft", "waystation", "toll", "well", "collapse", "countertunnel", "fair", "bridge", "crypt", "flooded"][v - 4] ?? "surfaces";

async function roadStretch({ mode = "road", step } = {}) {
  const key = mode === "road" ? "roadDepth" : "unfinishedDepth";
  let depth = game.settings.get(MODULE, key) ?? 0;
  if (!step) {
    const f = await choose(mode === "road" ? "The endless Road" : "The deeper Unfinished",
      `<p>Current Depth: <b>${depth}</b> (${DEPTH_NAME(depth)})</p>` + select("step", { onward: "Onward (Depth +1)", back: "Back (Depth −1)", branch: "Take a branch (same Depth)", reset: "Reset to the map's edge (Depth 0)" }, "Go"));
    if (!f) return; step = f.step;
  }
  depth = step === "reset" ? 0 : Math.max(0, depth + (step === "onward" ? 1 : step === "back" ? -1 : 0));
  await game.settings.set(MODULE, key, depth);

  const base = await new Roll("1d12").evaluate();
  const locValue = Math.min(18, Math.max(2, base.total + Math.min(depth, 6)));
  const loc = T("Depthcrawl Location")?.getResultsForRoll(locValue)?.[0];
  const det = (await T("Depthcrawl Detail")?.draw({ displayChat: false }))?.results?.[0];
  let interrupted = mode === "unfinished";
  if (!interrupted && depth >= 3) { const d = (await new Roll("1d6").evaluate()).total; interrupted = depth >= 6 ? d <= 2 : d === 1; }
  const intr = interrupted ? (await T("Depthcrawl Interruption")?.draw({ displayChat: false }))?.results?.[0] : null;

  const scene = mode === "road" ? await buildRoadScene(depth, locValue, loc, det, intr) : await buildUnfinishedScene(depth, intr, det);
  const lines = [
    `<b>Depth ${depth}</b> (${DEPTH_NAME(depth)}). Stretch takes 3 turns (1 on a night-horse); roll the hazard die each turn.`,
    mode === "road" ? `<b>Location</b> (${base.total}+${Math.min(depth, 6)} = ${locValue}): ${resultText(loc)}` : null,
    `<b>Detail:</b> ${resultText(det)}`,
    intr ? `<b>Interrupted:</b> ${resultText(intr)}` : null,
    mode === "unfinished" ? "Each PC: <b>CON save (target 10)</b> or a Sketched mark." : null,
    `<i>Answer before describing it: who built it, who uses it, where does it go?</i>`,
    scene ? `Scene: @UUID[${scene.uuid}]{${scene.name}}` : null,
  ].filter(Boolean);
  return say(mode === "road" ? "A stretch of the Road" : "The deeper Unfinished", lines.join("<br>"));
}

async function generatedFolder() {
  return game.folders.find(f => f.type === "Scene" && f.name === "Umberhall: improvised") ??
    Folder.create({ name: "Umberhall: improvised", type: "Scene", color: "#6b3d8f" });
}

async function buildRoadScene(depth, v, loc, det, intr) {
  const feat = FEATURES[LOCATION_FEATURE(v)]();
  const walls = [...(feat.walls ?? [])];
  const cut = (y, gaps) => { let cur = 0; for (const g of [...gaps.sort((a, b) => a.a - b.a), { a: ROAD.len, b: ROAD.len }]) { if (g.a > cur) walls.push(W(cur, y, g.a, y)); cur = Math.max(cur, g.b); } };
  cut(ROAD.y0, feat.top ?? []); cut(ROAD.y1, feat.bot ?? []);
  const drawings = [rect(0, ROAD.y0, ROAD.len, ROAD.y1, "#50565f"),
    rect(0, 9.1, ROAD.len, 9.25, "#9aa4ae"), rect(0, 10.75, ROAD.len, 10.9, "#9aa4ae"), ...(feat.drawings ?? []),
    label(1, 1, `Depth ${depth} (${DEPTH_NAME(depth)}): ${loc?.name ?? ""}`, { w: 38 }),
    label(1, 17.5, `${det?.name ?? ""}${intr ? " | INTERRUPTED: " + intr.name : ""}`, { w: 38, size: 26 })];
  const lights = [lamp(4, 10), lamp(36, 10), ...(feat.lights ?? [])];
  const n = (game.scenes.filter(s => s.name.startsWith("Road stretch")).length) + 1;
  return Scene.implementation.create({
    name: `Road stretch ${n}: Depth ${depth} (${DEPTH_NAME(depth)})`, folder: (await generatedFolder()).id,
    width: px(ROAD.len), height: px(ROAD.h), padding: 0.1, backgroundColor: "#15171b",
    grid: { size: G, distance: 5, units: "ft" }, tokenVision: true,
    environment: { darknessLevel: 1, globalLight: { enabled: false } },
    walls, drawings, lights, flags: { [MODULE]: { generated: "road", depth, location: v } },
  });
}

async function buildUnfinishedScene(depth, intr, det) {
  const rooms = [[2, 5, 12, 15], [16, 3, 26, 13], [30, 6, 38, 16]].map(r => r.map(c => c + (Math.random() - 0.5)));
  const walls = [], drawings = [];
  rooms.forEach(([x0, y0, x1, y1], i) => {
    const gaps = [];
    if (i > 0) gaps.push({ side: "W", a: (y0 + y1) / 2 - 1, b: (y0 + y1) / 2 + 1 });
    if (i < rooms.length - 1) gaps.push({ side: "E", a: (y0 + y1) / 2 - 1, b: (y0 + y1) / 2 + 1 });
    walls.push(...rectWalls(x0, y0, x1, y1, gaps));
    drawings.push(rect(x0, y0, x1, y1, "#efe6cf", { stroke: 6, strokeColor: "#5c4a30", alpha: 0.9 }));
  });
  for (let i = 0; i < rooms.length - 1; i++) {
    const a = rooms[i], b = rooms[i + 1], ya = (a[1] + a[3]) / 2, yb = (b[1] + b[3]) / 2, y = (ya + yb) / 2;
    walls.push(W(a[2], ya - 1, b[0], yb - 1), W(a[2], ya + 1, b[0], yb + 1));
    drawings.push({ shape: { type: "p", points: [px(a[2]), px(ya - 1), px(b[0]), px(yb - 1), px(b[0]), px(yb + 1), px(a[2]), px(ya + 1)] },
      x: 0, y: 0, fillType: 1, fillColor: "#e3d8bd", fillAlpha: 0.8, strokeWidth: 3, strokeColor: "#5c4a30", strokeAlpha: 1, locked: true });
  }
  drawings.push(label(1, 18, `${intr?.name ?? ""}`, { w: 38, color: "#5c4a30", size: 28 }));
  const n = (game.scenes.filter(s => s.name.startsWith("Unfinished")).length) + 1;
  return Scene.implementation.create({
    name: `Unfinished ${n}: Depth ${depth}`, folder: (await generatedFolder()).id,
    width: px(40), height: px(20), padding: 0.1, backgroundColor: "#f4efe2",
    grid: { size: G, distance: 5, units: "ft" }, tokenVision: true,
    environment: { darknessLevel: 0, globalLight: { enabled: true } },
    walls, drawings, flags: { [MODULE]: { generated: "unfinished", depth } },
  });
}

/* ---------------- Folders ---------------- */
/**
 * Core does not always honour a document's folder when importing an Adventure: the folders appear, the
 * documents land beside them. Every document this module ships carries a umberhall flag, so after an
 * import we can put the strays where they belong. Safe to run by hand at any time.
 */
const FOLDER_NAME = "Umberhall";

async function tidyFolders({ quiet = false } = {}) {
  const moved = { Actor: 0, Item: 0, JournalEntry: 0, RollTable: 0, Scene: 0, Macro: 0 };
  for (const [type, collection] of [["Actor", game.actors], ["Item", game.items], ["JournalEntry", game.journal],
                                    ["RollTable", game.tables], ["Scene", game.scenes], ["Macro", game.macros]]) {
    const mine = collection.filter(d => d.flags?.[MODULE] && !d.folder);
    if (!mine.length) continue;
    let folder = game.folders.find(f => f.type === type && f.name === FOLDER_NAME)
      ?? await Folder.create({ name: FOLDER_NAME, type, color: "#3e6a33", sorting: "m" });
    await collection.documentClass.updateDocuments(mine.map(d => ({ _id: d.id, folder: folder.id })));
    moved[type] = mine.length;
  }
  const total = Object.values(moved).reduce((a, b) => a + b, 0);
  if (!quiet) {
    const detail = Object.entries(moved).filter(([, n]) => n).map(([t, n]) => `${n} ${t}`).join(", ");
    ui.notifications.info(total ? `Umberhall: filed ${detail} into the Umberhall folders.`
                                : "Umberhall: everything is already in its folder.");
  }
  return total;
}

/**
 * Clear out stale copies this module shipped earlier.
 *
 * Re-importing the adventure leaves the previous copies behind: core creates
 * new documents rather than matching the ones already there, so a world that
 * has taken three updates holds three of every actor. Only documents carrying
 * this module's flag are ever considered -- anything the GM made, or edited
 * copies they renamed, are not ours to delete.
 *
 * The keeper is the copy whose id matches what the module currently ships,
 * read from our own compendium; where no shipped id is present (an old build,
 * a renamed pack) the newest copy wins, because that is the one the latest
 * import made.
 */
async function shippedIds(type) {
  const ids = new Set();
  for (const pack of game.packs) {
    if (!pack.collection.startsWith(`${MODULE}.`)) continue;
    if (pack.documentName === type) {
      for (const e of await pack.getIndex()) ids.add(e._id);
    } else if (pack.documentName === "Adventure") {
      for (const e of await pack.getIndex()) {
        const adv = await pack.getDocument(e._id);
        for (const d of adv?.[`${type.toLowerCase()}s`] ?? []) ids.add(d.id ?? d._id);
      }
    }
  }
  return ids;
}

const born = d => d._stats?.createdTime ?? 0;

/** The world collection that holds documents of this type. */
const COLLECTIONS = () => ({ Actor: game.actors, Item: game.items, JournalEntry: game.journal,
                             RollTable: game.tables, Scene: game.scenes, Macro: game.macros });

async function pruneDuplicates({ quiet = false, dryRun = false } = {}) {
  const report = [];

  // Folders first: two "Umberhall" folders of one type means half the
  // documents are filed where nobody looks.
  const collections = COLLECTIONS();
  for (const [type, collection] of Object.entries(collections)) {
    const byName = new Map();
    for (const f of game.folders.filter(f => f.type === type)) {
      (byName.get(f.name) ?? byName.set(f.name, []).get(f.name)).push(f);
    }
    for (const [name, folders] of byName) {
      if (folders.length < 2) continue;
      folders.sort((a, b) => born(a) - born(b));
      const [keep, ...extra] = folders;
      report.push(`${extra.length} duplicate ${type} folder "${name}"`);
      if (dryRun) continue;
      for (const f of extra) {
        const contents = collection.filter(d => d.folder?.id === f.id);
        if (contents.length) {
          await collection.documentClass.updateDocuments(contents.map(d => ({ _id: d.id, folder: keep.id })));
        }
        await f.delete();
      }
    }
  }

  // Then the documents themselves.
  for (const [type, collection] of Object.entries(collections)) {
    const ours = collection.filter(d => d.flags?.[MODULE]?.shipped);
    if (ours.length < 2) continue;

    const shipped = await shippedIds(type);
    const byName = new Map();
    for (const d of ours) (byName.get(d.name) ?? byName.set(d.name, []).get(d.name)).push(d);

    const doomed = [];
    for (const [name, docs] of byName) {
      if (docs.length < 2) continue;
      const canonical = docs.find(d => shipped.has(d.id));
      const keep = canonical ?? docs.slice().sort((a, b) => born(b) - born(a))[0];
      const extra = docs.filter(d => d.id !== keep.id);
      report.push(`${extra.length} stale ${type} "${name}"`);
      doomed.push(...extra.map(d => d.id));
    }
    if (doomed.length && !dryRun) await collection.documentClass.deleteDocuments(doomed);
  }

  if (!quiet) {
    const what = dryRun ? "would remove" : "removed";
    ui.notifications.info(report.length
      ? `Umberhall: ${what} ${report.length} duplicate${report.length === 1 ? "" : "s"}. See the console for the list.`
      : "Umberhall: no duplicates found.");
    if (report.length) console.log(`Umberhall | duplicates ${what}:`, report);
  }
  return report;
}

/* ---------------- Registration ---------------- */
export { FEATURES, LOCATION_FEATURE, rectWalls, DEPTH_NAME };
Hooks.once("init", () => {
  for (const k of ["hazardTurn", "roadDepth", "unfinishedDepth"])
    game.settings.register(MODULE, k, { scope: "world", config: false, type: Number, default: 0 });
  game.settings.register(MODULE, "clockState", { scope: "world", config: false, type: Object, default: {} });
  game.settings.register(MODULE, "quietState", { scope: "world", config: false, type: Object, default: { entries: [] } });
  game.settings.register(MODULE, "quietAutoTick", { scope: "world", config: false, type: Boolean, default: false });
  game.settings.register(MODULE, "banksGauge", { scope: "world", config: false, type: String, default: "mean" });
  game.settings.register(MODULE, "banksSluice", { scope: "world", config: false, type: Boolean, default: false });
  Hooks.on("importAdventure", async (adventure) => {
    if (!game.user.isActiveGM) return;
    if (adventure?.pack?.startsWith(`${MODULE}.`) || adventure?.name === "Umberhall") {
      await new Promise(r => setTimeout(r, 250));   // let core finish its own creates
      // Clear the copies the previous import left behind before filing this
      // one, or the folders fill up with three of everything.
      await pruneDuplicates({ quiet: true });
      await tidyFolders({ quiet: true });
    }
  });
  Hooks.on("updateCombat", (combat, changed) => {
    if (game.user.isActiveGM && ("round" in changed) && game.settings.get(MODULE, "quietAutoTick")) quietTick(1);
  });
});
Hooks.once("ready", () => {
  game.modules.get(MODULE).api = { hazardDie, mazeWalk, roadStretch, unfinished: () => roadStretch({ mode: "unfinished" }),
    clocks: openClocks, quietTimer: openQuietTimer, quietTick, tidyFolders, pruneDuplicates,
    gauge: openGauge, setGauge, sluice, banksWalk, banksHazard };
});
