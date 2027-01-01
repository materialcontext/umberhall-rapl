/**
 * The Nine Banks: the gauge, and the pointcrawl over the banks.
 *
 * The maze changes shape with the water. The gauge is the single piece of state that does it: setting it
 * opens or shuts every ford on the scene, and tells the GM what else just became true. The walk table is
 * generated from the same carve that drew the map, so the two can never disagree.
 */
const MODULE = "umberhall";
const SCENE = "Umberhall: The Nine Banks";
const gm = () => ChatMessage.getWhisperRecipients("GM").map(u => u.id);
const say = (title, body) =>
  ChatMessage.create({ content: `<h3>${title}</h3>${body}`, whisper: gm(), speaker: { alias: "The Nine Banks" } });
const T = name => game.tables.getName(name);

let DATA = null;
async function data() {
  if (!DATA) DATA = (await (await fetch(`modules/${MODULE}/scripts/umberhall-data.json`)).json()).banks ?? null;
  return DATA;
}

async function choose(title, fields) {
  const { DialogV2 } = foundry.applications.api;
  return DialogV2.wait({
    window: { title }, content: fields, rejectClose: false,
    buttons: [{ action: "ok", label: "Go", default: true, callback: (ev, button) => Object.fromEntries(new FormData(button.form)) }],
  });
}
const select = (name, opts, label) =>
  `<div class="form-group"><label>${label}</label><select name="${name}">${Object.entries(opts).map(([k, v]) => `<option value="${k}">${v}</option>`).join("")}</select></div>`;

/* ---------------- the gauge ---------------- */
export const LEVELS = {
  low:  { label: "Low — under 3 ft (drought)", fords: true,
          note: "Every ford is open. Any channel may be crossed anywhere with a DEX save (10), filthy and audible. "
                + "The culvert at W15 is dry if the sluice is down. Stranded eels everywhere, and furious." },
  mean: { label: "Mean — 3 to 6 ft (the map as drawn)", fords: false,
          note: "Fords shut, channels full. The maze is a maze." },
  high: { label: "High — 6 to 8 ft (spate)", fords: false,
          note: "Low banks are an inch under and slick: DEX save (10) on any bank the GM marks low, or in. "
                + "Anything dropped is gone downstream and surfaces at W8 in a day or two." },
  full: { label: "Bank-full — over 8 ft", fords: false,
          note: "The plank bridge at W7 is under. Treat the east half as cut off without a boat. Hythe will not "
                + "let anyone past the Gauge House, and he is right." },
};

const banksScene = () => game.scenes.getName(SCENE);
const doorsOfKind = (scene, kind) =>
  (scene?.walls ?? []).filter(w => w.flags?.[MODULE]?.banks === kind);

export async function setGauge(level, { quiet = false } = {}) {
  const L = LEVELS[level] ?? LEVELS.mean;
  await game.settings.set(MODULE, "banksGauge", level);
  const scene = banksScene();
  let opened = 0;
  if (scene) {
    const fords = doorsOfKind(scene, "ford");
    await scene.updateEmbeddedDocuments("Wall", fords.map(w => ({ _id: w.id, ds: L.fords ? 1 : 0 })));
    opened = L.fords ? fords.length : 0;
  }
  if (!quiet) {
    const extra = scene ? `<p>${L.fords ? `${opened} ford(s) opened` : "fords shut"} on the scene.</p>`
                        : `<p><i>The scene "${SCENE}" is not in this world, so no gates were changed.</i></p>`;
    await say(`The gauge reads ${L.label}`, `<p>${L.note}</p>${extra}`);
  }
  return level;
}

export async function openGauge() {
  const cur = game.settings.get(MODULE, "banksGauge") ?? "mean";
  const f = await choose("The Nine Banks: the gauge", select("level",
      Object.fromEntries(Object.entries(LEVELS).map(([k, v]) => [k, (k === cur ? "● " : "") + v.label])), "Set the gauge to")
    + `<div class="form-group"><label>Or roll 1d6 for it</label><input type="checkbox" name="roll"></div>`);
  if (!f) return;
  let level = f.level;
  if (f.roll) {
    const r = await new Roll("1d6").evaluate();
    level = r.total === 1 ? "low" : r.total <= 4 ? "mean" : r.total === 5 ? "high" : "full";
    await say("The gauge", `<p>Rolled <b>${r.total}</b>.</p>`);
  }
  return setGauge(level);
}

/** The sluice at W15: winding it down dries the culvert and takes the square's wall down with it. */
export async function sluice() {
  const scene = banksScene();
  const culvert = doorsOfKind(scene, "culvert");
  const down = !(game.settings.get(MODULE, "banksSluice") ?? false);
  await game.settings.set(MODULE, "banksSluice", down);
  const gauge = game.settings.get(MODULE, "banksGauge") ?? "mean";
  const dry = down && gauge === "low";
  if (scene && culvert.length) {
    await scene.updateEmbeddedDocuments("Wall", culvert.map(w => ({ _id: w.id, ds: dry ? 1 : 0, door: 2 })));
  }
  await say(down ? "The sluice is wound down" : "The sluice is wound back up",
    down
      ? `<p>The Main Drain backs up into the maze. The culvert runs dry in about an hour${dry ? " — <b>it is open now</b>" : ", but the gauge is not low enough for it to clear"}.</p>`
        + `<p>While it stays down: the Dead Arm (W10) fills and spreads, every ford opens, and there is a dry hole through the only wall this square has. Nothing says what comes through it, or when.</p>`
        + `<p>Hythe will know inside twelve hours.</p>`
      : `<p>The water goes back to the Drain and the culvert fills. Whoever is in it has about a minute.</p>`);
  return down;
}

/* ---------------- the hazard die, and the walk ---------------- */
export async function banksHazard() {
  const t = T("Umberhall: Hazard Die — the Nine Banks");
  if (!t) return say("The Nine Banks", "<p>The Banks hazard table is not in this world.</p>");
  const r = await t.draw({ displayChat: false });
  const res = r.results[0];
  const face = res?.range?.[0] ?? 0;
  const lines = [`<b>${res?.name ?? "—"}</b>`];
  if (face === 1) {
    const d = await new Roll("1d6").evaluate();
    const order = ["low", "mean", "high", "full"];
    const cur = order.indexOf(game.settings.get(MODULE, "banksGauge") ?? "mean");
    const next = Math.max(0, Math.min(3, cur + (d.total % 2 ? -1 : 1)));
    lines.push(`Shift ${d.total % 2 ? "down" : "up"} a step.`);
    await setGauge(order[next], { quiet: true });
    lines.push(`The gauge now reads <b>${LEVELS[order[next]].label}</b>. ${LEVELS[order[next]].note}`);
  } else if (face === 2) {
    const e = T("Umberhall: Encounters: the Nine Banks");
    if (e) {
      const er = await e.draw({ displayChat: false });
      lines.push(`<b>Who:</b> ${er.results[0]?.name}`);
    }
  } else if (face === 3) {
    const n = T("Umberhall Noise: Nine Banks");
    if (n) {
      const nr = await n.draw({ displayChat: false });
      lines.push(`<b>Noise:</b> ${nr.results[0]?.name}`);
    }
  }
  return say("Hazard die: the Nine Banks", lines.join("<br>"));
}

export async function banksWalk() {
  const D = await data();
  if (!D) return say("The Nine Banks", "<p>The Banks walk data is missing from the module.</p>");
  const gauge = game.settings.get(MODULE, "banksGauge") ?? "mean";
  const dry = gauge === "low";
  const names = D.areas;
  const banks = Object.fromEntries(Object.keys(names).sort((x, y) => x.localeCompare(y, undefined, { numeric: true }))
    .map(k => [k, `${k}. ${names[k]}`]));
  const f1 = await choose("The Nine Banks: walk", select("from", banks, "From"));
  if (!f1) return;
  const out = D.walks
    .filter(w => w.a === f1.from || w.b === f1.from)
    .filter(w => dry || !w.fords.length)
    .sort((a, b) => a.ft - b.ft);
  if (!out.length) {
    return say(`From ${f1.from}`, `<p>Nothing leaves ${f1.from} at this gauge. ${names[f1.from]} is cut off until the water drops.</p>`);
  }
  const f2 = await choose(`From ${f1.from}. ${names[f1.from]}`,
    select("i", Object.fromEntries(out.map((w, i) => {
      const to = w.a === f1.from ? w.b : w.a;
      return [i, `to ${to}. ${names[to]} — ${w.ft} ft, ${w.j} junction(s)${w.fords.length ? ", over " + w.fords.join(" and ") : ""}`];
    })), "Walk")
    + `<div class="form-group"><label>Guided by Hythe, or working from Nye's lens?</label><input type="checkbox" name="guided"></div>`);
  if (!f2) return;
  const w = out[Number(f2.i)], to = w.a === f1.from ? w.b : w.a;
  const turns = Math.max(1, Math.round(w.ft / 120));
  const guided = !!f2.guided;
  const lines = [`<b>${f1.from} → ${to}. ${names[to]}</b>: ${w.ft} ft along the crowns, ${w.j} junction(s), ${turns} turn(s).`];
  if (w.fords.length) lines.push(`Over <b>${w.fords.join("</b> and <b>")}</b>: one pace wide, water both sides, and only there while the gauge is low.`);
  if (w.j >= 2 && !guided) {
    const others = out.filter(x => x !== w).map(x => (x.a === f1.from ? x.b : x.a));
    const alt = others.length ? others[Math.floor(Math.random() * others.length)] : null;
    lines.push(`Leader makes a <b>WIS save (target 8)</b>. On a failure they come out at <b>${alt ? `${alt}. ${names[alt]}` : "the same bank they started on"}</b> instead, having walked the wrong crown at a junction that looks like every other junction.`);
  }
  if (gauge === "high" || gauge === "full") lines.push(`<i>The gauge is ${LEVELS[gauge].label}.</i> ${LEVELS[gauge].note}`);
  await say("Walking the banks", lines.join("<br>"));
  const rolls = guided ? Math.ceil(turns / 2) : turns;
  for (let i = 0; i < rolls; i++) await banksHazard();
}
