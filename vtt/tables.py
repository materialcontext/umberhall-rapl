"""RollTables built from the dice tables in the key (so the key stays the single source of truth)."""
import re, markdown
import keyparse as K
from ids import fid

def inline(md):
    html = markdown.markdown(md).strip()
    return re.sub(r'^<p>(.*)</p>$', r'\1', html, flags=re.S)

def plain(md):
    return re.sub(r'[*_`]', '', md).strip()

def result(tname, lo, hi, name, desc=""):
    return {"_id": fid("result", tname, lo, hi), "type": "text", "name": plain(name)[:250],
            "description": inline(desc) if desc else "", "range": [lo, hi], "weight": hi - lo + 1,
            "drawn": False, "img": "icons/svg/d20-black.svg", "flags": {}}

def table(name, formula, results, desc=""):
    return {"_id": fid("table", name), "name": name, "img": "icons/svg/d20-grey.svg", "description": desc,
            "results": results, "formula": formula, "replacement": True, "displayRoll": True,
            "ownership": {"default": 0}, "flags": {}}

def from_md(name, formula, head, rows, name_col=1, desc_cols=(), desc_labels=()):
    res = []
    for r in rows:
        rng = K.die_range(r[0])
        if not rng: continue
        desc = " ".join(f"<strong>{lab}:</strong> {inline(r[c])}" if lab else inline(r[c]) for c, lab in zip(desc_cols, desc_labels) if c < len(r) and r[c])
        res.append(result(name, rng[0], rng[1], r[name_col], "") | ({"description": desc} if desc else {}))
    return table(name, formula, res)

def inline_list(name, formula, text):
    """'1 a thing; 2 another; ...' -> table."""
    items = re.findall(r'(?:^|[;:(]\s*)(\d)\s+(.+?)(?=;\s*\d\s|\)?\.?$|\)$)', text.strip())
    def tidy(t):
        t = t.strip().rstrip('.;')
        while t.count(')') > t.count('(') and t.endswith(')'): t = t[:-1]
        if t.count('(') > t.count(')'): t += ')'
        return t
    return table(name, formula, [result(name, int(n), int(n), tidy(t)) for n, t in items])

def extra_tables():
    """The matching tables written for Umberhall (tables_extra.py)."""
    import tables_extra as TX
    out = []
    for name, formula, ref, intro, rows in TX.TABLES:
        res = [result(name, lo, hi, n, d) for lo, hi, n, d in rows]
        out.append(table(name, formula, res, f"<p>{intro}</p><p><i>Matches {ref}; entries written for Umberhall.</i></p>"))
    return out

def build(text, folder_id):
    S = {n: b for n, _, b in K.sections(text)}
    out = []
    t3 = K.md_tables(S[3]); t7 = K.md_tables(S[7]); t18 = K.md_tables(S[18]); t21 = K.md_tables(S[21])
    out.append(from_md("Umberhall: Hazard Die", "1d6", *t3[0], name_col=1))
    vis = next((t for t in t3 if "Who" in t[0] and any("Where" in c for c in t[0])), None)
    if vis: out.append(from_md("Umberhall: Today's Visitor", "1d8", *vis, name_col=1, desc_cols=(2,), desc_labels=("",)))
    layer_names = ["Encounters: Maze", "Encounters: Manor & Undercroft", "Encounters: Root Cisterns", "Encounters: Pale Road"]
    formulas = ["1d10", "1d8", "1d6", "1d12"]
    for nm, f, (h, rows) in zip(layer_names, formulas, t7):
        out.append(from_md("Umberhall: " + nm, f, h, rows, 1, (2,), ("Sign",)))
    # the night result for the maze (1d10+1 = 11); found by name, never by position
    maze = next(t for t in out if t["name"] == "Umberhall: Encounters: Maze")
    maze["results"].append(result("Umberhall: Encounters: Maze", 11, 11, "The Mourning Shears (night only)",
                                  "It is always the Shears at 11."))
    for nm, lab in (("Encounters: Unfinished", "The Unfinished (d6).**"), ("Encounters: Quiet Side", "The Quiet Side (d6).**")):
        seg = S[7].split(lab, 1)[1].split("\n\n", 1)[0]
        if nm.endswith("Quiet Side"): seg = seg.split(". ", 2)[-1]   # drop the two lead-in sentences
        out.append(inline_list("Umberhall: " + nm, "1d6", seg))
    out.append(from_md("Umberhall: Depthcrawl Location", "1d12", *t18[0], name_col=1))
    out.append(from_md("Umberhall: Depthcrawl Detail", "1d8", *t18[1], name_col=1))
    out.append(from_md("Umberhall: Depthcrawl Interruption", "1d6", *t18[2], name_col=1))
    t17 = K.md_tables(S[17])
    if len(t17) >= 2:
        out.append(from_md("Umberhall: The Script", "1d8", *t17[0], name_col=1))
        out.append(from_md("Umberhall: The Exits You Didn't Choose", "1d11", *t17[1], name_col=1))
    seg = S[7].split("**Oswin's Venue (d6).**", 1)
    if len(seg) > 1:
        out.append(inline_list("Umberhall: Encounters: Oswin's Venue", "1d6", seg[1].split("\n\n", 1)[0].split(". ", 1)[-1]))
    out.append(from_md("Umberhall: Rumours", "1d12", *t21[0], 1, (2,), ("True?",)))
    # the Nine Banks keeps its own tables inside its own section of the key
    t23 = K.md_tables(S[23])
    if len(t23) >= 4:
        out.append(from_md("Umberhall: The Gauge", "1d6", *t23[0], name_col=1, desc_cols=(2,), desc_labels=("",)))
        out.append(from_md("Umberhall: Hazard Die — the Nine Banks", "1d6", *t23[1], name_col=1))
        out.append(from_md("Umberhall: Encounters: the Nine Banks", "1d10", *t23[3], name_col=1,
                           desc_cols=(2,), desc_labels=("Sign",)))
        # the register is a lookup, not a die table: its first column is a date, so it gets built by hand
        head, rows = t23[2]
        name = "Umberhall: Hythe's Register"
        res = [result(name, i + 1, i + 1, r[0], f"<strong>{inline(r[1])}:</strong> {inline(r[2])}")
               for i, r in enumerate(rows) if len(r) >= 3]
        out.append(table(name, f"1d{len(res)}", res,
                         "<p>Two hundred and sixty years of water levels in four ledgers, with <i>irreg.</i> in the "
                         "margin whenever the reading was wrong. The keepers were recording otters. They were "
                         "recording every mundane person who has ever come through the Baron's square.</p>"
                         "<p><i>Look it up by name, year or bank; roll it only for what the party happens on.</i></p>"))
    # inline lists living inside room text
    cat = re.search(r'carrying something \(d6: (.+?)\)', S[7]).group(1)
    out.append(table("Umberhall: The Cat's Offering", "1d6", [result("cat", i + 1, i + 1, x) for i, x in enumerate(cat.split('; '))]))
    fig = re.search(r'Roll d6 for a figure: (.+?)\. \*\*Figure 6', S[8]).group(1)
    out.append(inline_list("Umberhall: Allée of Strangers Figure", "1d6", fig.replace('; ', '; ')))
    hoard = re.search(r'Roll d8 or choose: (.+?)\. \*\*What they fear', S[13], re.S).group(1)
    out.append(inline_list("Umberhall: The Children's Hoard", "1d8", hoard))
    sk = re.search(r'Roll d6 for which part becomes charcoal lines: (.+?)\. The part', S[6]).group(1)
    out.append(inline_list("Umberhall: Sketched Part", "1d6", sk.replace(', ', '; ')))
    out += extra_tables()
    for t in out: t["folder"] = folder_id
    return out
