/**
 * Umberhall's offstage clocks. Pure rules (advance/status) are separate from the window so they can be tested.
 * State lives in the world setting "umberhall.clockState".
 */
export const HOUSEHOLD = ["Wat Fennick, the groom", "Hob Tansy, the cook", "Sela Morrow, the lady's maid", "Ottoline Brack, the steward",
  "Jory Pell, the apprentice", "Livia Umber", "Aurelian Umber, the painter"];
export const FIRE_HEDGES = ["I, Wat (M7)", "II, Hob (M14)", "III, Sela (M16)", "IV, Ottoline (M11)", "V, Jory (M17)", "VI, Livia (M19)", "VII, Aurelian (M20)"];
export const CUTTING = [
  [2, "The Spades break into U5 (the Ice Cellar). Two Spades and a Club are on shift at the hole."],
  [4, "The cutting reaches U11 (the Cold Passage). Madder sets up her card table in the chamber."],
  [7, "The Spades are sounding the Undercroft floor for the vault with iron rods."],
  [10, "The Spades find the vault and begin cutting down into U14. Pale and Hearts law are about to collide."],
];
export const DEFAULT_STATE = { day: 0, cuttingDelay: 0, glassCovered: false, broodDealt: false, croquetDone: false,
  siphonUntil: null, lodgerTrigger: null, vaultOpened: false, twinsEaten: 0, hedgesLost: [], cutStage: 0, log: [] };

/** Advance one day. rng() -> [0,1). Returns { state, events } without touching Foundry. */
export function advance(prev, rng = Math.random) {
  const s = structuredClone(prev); s.day += 1; const d = s.day, ev = [];
  ev.push("Dawn: the forty-seventh hedge (M8) snaps back into Oswin's shape, with a crackle like batter frying.");
  // milestones only ever move forward: a delay postpones the next one, it never repeats an old one
  while (s.cutStage < CUTTING.length && d - s.cuttingDelay >= CUTTING[s.cutStage][0]) {
    ev.push(`<b>The Hearts' cutting:</b> ${CUTTING[s.cutStage][1]}`); s.cutStage += 1;
  }
  if (d === 5 && !s.croquetDone) ev.push("<b>The croquet party arrives</b> for the stray wicket (M21): a 4 of Diamonds with a blue lobster, a 2 of Hearts on a pony (no spells or lock-picking within 100 ft), and 1d4 Clubs.");
  if (d % 7 === 0) {
    if (!s.glassCovered && s.twinsEaten < HOUSEHOLD.length) {
      ev.push(`<b>The Red King's hunt:</b> the Red Pawns call the Quiet Twin of ${HOUSEHOLD[s.twinsEaten]} across the Hunting Glass (P19) and eat them. An empty place at the picnic (Q2).`);
      s.twinsEaten += 1;
    }
    if (!s.broodDealt) {
      const d8 = 1 + Math.floor(rng() * 8);
      if (d8 === 1) {
        const alive = FIRE_HEDGES.filter(h => !s.hedgesLost.includes(h));
        if (alive.length) {
          const h = alive[Math.floor(rng() * alive.length)]; s.hedgesLost.push(h);
          ev.push(`<b>The Grub's brood</b> kills fire-hedge ${h} from the roots (d8 = 1). Its pose withers: that step can now be learned only from the sketchbook (T3) or the Quiet Side.`);
        }
      } else ev.push(`<b>The Grub's brood</b> kills one of Vermeil's record-hedges from below (d8 = ${d8}; not a fire-hedge). Vermeil is grieving.`);
    }
  }
  if (s.siphonUntil !== null && d >= s.siphonUntil) { ev.push("<b>The Siphon (P16) drains.</b> The Pale Road is open to vampire traffic again."); s.siphonUntil = null; }
  if (s.lodgerTrigger !== null && d === s.lodgerTrigger + 1) ev.push("<b>The Lodger's home</b> is in the Sundial Court (M20) this morning, kettle warm, the Sleeper in the teapot.");
  s.log = [...s.log, { day: d, events: ev }].slice(-30);
  return { state: s, events: ev };
}

/** One line per clock describing where it stands. */
export function status(s) {
  const nextCut = CUTTING[s.cutStage ?? 0];
  const rows = [
    ["Day", `${s.day}`],
    ["Hearts' cutting", nextCut ? `next on day ${nextCut[0] + s.cuttingDelay}: ${nextCut[1].split(".")[0]}` : "through into the vault"],
    ["Croquet party", s.croquetDone ? "resolved" : s.day < 5 ? "arrives on day 5" : "here, hunting the wicket (M21)"],
    ["Red King's hunt", s.glassCovered ? "the glass is covered or smashed: no more twins taken" :
      s.twinsEaten >= HOUSEHOLD.length ? "every household twin has been eaten" : `twins eaten: ${s.twinsEaten}/7; next on day ${7 * (Math.floor(s.day / 7) + 1)} (${HOUSEHOLD[s.twinsEaten]})`],
    ["Grub's brood", s.broodDealt ? "dealt with" : `kills a hedge every 7 days; fire-hedges lost: ${s.hedgesLost.length ? s.hedgesLost.join(", ") : "none"}`],
    ["The Siphon", s.siphonUntil !== null ? `flooded until day ${s.siphonUntil}: the Road is cut` : "dry"],
    ["The Lodger", s.vaultOpened ? "in the vault" : s.lodgerTrigger !== null ? `arrived day ${s.lodgerTrigger + 1}` : "not yet (needs Vetch's job taken publicly and Perdita's notice)"],
  ];
  return rows;
}

/* ---------------- the window ---------------- */
const MODULE = "umberhall";
const get = () => foundry.utils.mergeObject(structuredClone(DEFAULT_STATE), game.settings.get(MODULE, "clockState") ?? {}, { inplace: false });
const put = s => game.settings.set(MODULE, "clockState", s);
const post = (title, lines) => ChatMessage.create({ content: `<h3>${title}</h3><p>${lines.join("</p><p>")}</p>`,
  whisper: ChatMessage.getWhisperRecipients("GM").map(u => u.id), speaker: { alias: "Umberhall" } });

export class ClockApp extends foundry.applications.api.ApplicationV2 {
  static DEFAULT_OPTIONS = {
    id: "umberhall-clocks", tag: "div", window: { title: "Umberhall: Clocks", resizable: true, icon: "fa-solid fa-hourglass-half" },
    position: { width: 470, height: "auto" },
    actions: { advance: ClockApp.onAdvance, toggle: ClockApp.onToggle, delay: ClockApp.onDelay, siphon: ClockApp.onSiphon, reset: ClockApp.onReset },
  };
  async _renderHTML() {
    const s = get(); const el = document.createElement("div"); el.style.padding = "8px";
    const tog = (k, label) => `<button type="button" data-action="toggle" data-key="${k}">${s[k] ? "✔" : "✗"} ${label}</button>`;
    el.innerHTML = `<table style="width:100%">${status(s).map(([k, v]) => `<tr><th style="text-align:left;width:32%">${k}</th><td>${v}</td></tr>`).join("")}</table>
      <p><button type="button" data-action="advance"><b>Advance one day</b></button></p>
      <p>${tog("glassCovered", "Red King's glass covered or smashed")} ${tog("broodDealt", "Grub's brood dealt with")}</p>
      <p>${tog("croquetDone", "Croquet resolved")} ${tog("vaultOpened", "Vault opened")}</p>
      <p><button type="button" data-action="delay" data-days="2">Shoring sabotaged (+2 days)</button>
         <button type="button" data-action="delay" data-days="7">Culvert flooded across the cutting (+7)</button></p>
      <p><button type="button" data-action="siphon">Flood the Siphon (1d4 days)</button>
         <button type="button" data-action="toggle" data-key="lodgerTrigger">${s.lodgerTrigger !== null ? "✔" : "✗"} Vetch's job public + Perdita's notice</button></p>
      <p style="opacity:.7"><button type="button" data-action="reset">Reset all clocks</button></p>`;
    return el;
  }
  _replaceHTML(result, content) { content.replaceChildren(result); }
  static async onAdvance() {
    const { state, events } = advance(get()); await put(state); await post(`Umberhall: day ${state.day}`, events); this.render();
  }
  static async onToggle(event, target) {
    const s = get(); const k = target.dataset.key;
    if (k === "lodgerTrigger") s.lodgerTrigger = s.lodgerTrigger === null ? s.day : null; else s[k] = !s[k];
    await put(s); this.render();
  }
  static async onDelay(event, target) {
    const s = get(); s.cuttingDelay += Number(target.dataset.days); await put(s);
    await post("The Hearts' cutting is delayed", [`+${target.dataset.days} days (total delay ${s.cuttingDelay}).`]); this.render();
  }
  static async onSiphon() {
    const s = get(); const r = await new Roll("1d4").evaluate(); s.siphonUntil = s.day + r.total; await put(s);
    await post("The Siphon floods", [`The Pale Road is cut at the Crossroads for ${r.total} day(s), until day ${s.siphonUntil}. Hearts patrols east of it are stuck.`]); this.render();
  }
  static async onReset() {
    const ok = await foundry.applications.api.DialogV2.confirm({ window: { title: "Reset Umberhall clocks?" }, content: "<p>Back to day 0.</p>" });
    if (ok) { await put(structuredClone(DEFAULT_STATE)); this.render(); }
  }
}
export const openClocks = () => new ClockApp().render(true);
