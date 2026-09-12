/**
 * The Quiet Side timer: each living visitor has WIS rounds (RPL p.16-17). Warn at half, and at zero they are
 * permanently mad unless asleep. State lives in the world setting "umberhall.quietState".
 */
const MODULE = "umberhall";
const get = () => game.settings.get(MODULE, "quietState")?.entries ?? [];
const put = entries => game.settings.set(MODULE, "quietState", { entries });
const post = (title, text) => ChatMessage.create({ content: `<h3>${title}</h3><p>${text}</p>`,
  whisper: ChatMessage.getWhisperRecipients("GM").map(u => u.id), speaker: { alias: "The Quiet Side" } });

/** Try the usual places a system keeps WIS; returns a number or null. */
export function detectWis(actor) {
  const s = actor?.system ?? {};
  const c = [s.abilities?.wis?.value, s.abilities?.wis, s.stats?.wis?.value, s.stats?.wis, s.attributes?.wis?.value, s.attributes?.wis,
             s.wis?.value, s.wis, s.abilities?.WIS?.value, s.stats?.WIS?.value];
  const v = c.find(x => Number.isFinite(Number(x)) && Number(x) > 0);
  return v === undefined ? null : Number(v);
}

/** Pure: apply one round to every awake visitor. Returns { entries, warnings }. */
export function tickEntries(entries, n = 1) {
  const warnings = [];
  const out = entries.map(e => {
    if (e.asleep || e.left <= 0) return e;
    const left = Math.max(0, e.left - n); const half = Math.floor(e.wis / 2);
    if (e.left > half && left <= half && left > 0) warnings.push(`${e.name}: half their time is gone. Anyone looking can notice their hands shaking (save, target 8).`);
    if (left === 0) warnings.push(`<b>${e.name} has no WIS rounds left</b> and is permanently mad, unless they are asleep. (RPL: no one goes mad without warning; they were warned.)`);
    else if (left <= 2) warnings.push(`${e.name}: ${left} round(s) left.`);
    return { ...e, left };
  });
  return { entries: out, warnings };
}

export async function quietTick(n = 1) {
  const cur = get(); if (!cur.length) return;
  const { entries, warnings } = tickEntries(cur, n); await put(entries);
  if (warnings.length) await post("Quiet Side time", warnings.join("<br>"));
  foundry.applications.instances.get("umberhall-quiet")?.render();
}

export class QuietApp extends foundry.applications.api.ApplicationV2 {
  static DEFAULT_OPTIONS = {
    id: "umberhall-quiet", tag: "div", window: { title: "The Quiet Side: WIS rounds", resizable: true, icon: "fa-solid fa-mirror" },
    position: { width: 400, height: "auto" },
    actions: { add: QuietApp.onAdd, tick: QuietApp.onTick, minus: QuietApp.onMinus, sleep: QuietApp.onSleep, remove: QuietApp.onRemove, auto: QuietApp.onAuto },
  };
  async _renderHTML() {
    const es = get(); const auto = game.settings.get(MODULE, "quietAutoTick");
    const el = document.createElement("div"); el.style.padding = "8px";
    const bar = e => `<div style="background:#ddd;height:6px"><div style="background:${e.left <= e.wis / 2 ? "#b3261e" : "#46505a"};height:6px;width:${100 * e.left / e.wis}%"></div></div>`;
    el.innerHTML = `<p>Visitors merge with their twin and may stay <b>WIS rounds</b>. Falling asleep there takes a WIS save (target 7).</p>
      ${es.length ? `<table style="width:100%">${es.map((e, i) => `<tr><td><b>${e.name}</b>${e.asleep ? " (asleep)" : ""}<br>${e.left}/${e.wis}${bar(e)}</td>
        <td style="white-space:nowrap"><button type="button" data-action="minus" data-i="${i}">−1</button>
        <button type="button" data-action="sleep" data-i="${i}">${e.asleep ? "Wake" : "Asleep"}</button>
        <button type="button" data-action="remove" data-i="${i}">Back</button></td></tr>`).join("")}</table>` : "<p><i>No one is on the Quiet Side.</i></p>"}
      <p><button type="button" data-action="add">Add selected tokens</button> <button type="button" data-action="tick"><b>One round passes</b></button></p>
      <p><button type="button" data-action="auto">${auto ? "✔" : "✗"} Tick automatically each combat round</button></p>`;
    return el;
  }
  _replaceHTML(result, content) { content.replaceChildren(result); }
  static async onAdd() {
    const toks = canvas.tokens?.controlled ?? []; if (!toks.length) return ui.notifications.warn("Select the tokens stepping through the glass.");
    const es = get();
    for (const t of toks) {
      let wis = detectWis(t.actor);
      if (wis === null) {
        const f = await foundry.applications.api.DialogV2.prompt({ window: { title: `WIS for ${t.name}` }, content: `<input type="number" name="wis" value="10" min="1" max="20">`,
          ok: { callback: (ev, button) => Number(button.form.elements.wis.value) } });
        wis = f || 10;
      }
      es.push({ name: t.name, wis, left: wis, asleep: false });
    }
    await put(es); this.render();
  }
  static async onTick() { await quietTick(1); this.render(); }
  static async onMinus(ev, t) { const es = get(); const one = [es[Number(t.dataset.i)]]; const r = tickEntries(one, 1); es[Number(t.dataset.i)] = r.entries[0]; await put(es);
    if (r.warnings.length) await post("Quiet Side time", r.warnings.join("<br>")); this.render(); }
  static async onSleep(ev, t) { const es = get(); const e = es[Number(t.dataset.i)]; e.asleep = !e.asleep; await put(es); this.render(); }
  static async onRemove(ev, t) { const es = get(); es.splice(Number(t.dataset.i), 1); await put(es); this.render(); }
  static async onAuto() { await game.settings.set(MODULE, "quietAutoTick", !game.settings.get(MODULE, "quietAutoTick")); this.render(); }
}
export const openQuietTimer = () => new QuietApp().render(true);
