"""Journal entries built from the key: a 'Running' journal plus one journal per layer,
one page per area, with every area/section reference turned into a Foundry @UUID link."""
import re, markdown
import keyparse as K
from ids import fid

LAYERS = {  # key section -> (journal name, sort)
    8: ("Umberhall 1: Surface (M1-M27)", 1), 9: ("Umberhall 2: Tower (T1-T7)", 2),
    10: ("Umberhall 3: Undercroft (U1-U20)", 3), 11: ("Umberhall 4: The Vault (U12-U14)", 4),
    12: ("Umberhall 5: Mouse-size (Z1-Z3)", 5), 13: ("Umberhall 6: Root Cisterns (R1-R11)", 6),
    14: ("Umberhall 7: Pale Road (P1-P19)", 7), 15: ("Umberhall 8: The Unfinished (X1-X7)", 8),
    16: ("Umberhall 9: The Quiet Side (Q1-Q6)", 9),
    17: ("Umberhall 10: Oswin's Venue (O1-O8)", 10),
    23: ("Umberhall 15: The Nine Banks (W1-W19)", 15),
}
RUNNING = "Umberhall 0: Running the Dungeon"
ID_RE = re.compile(r'(?<![A-Za-z0-9\[.{])([MTURPXZQOW]\d{1,2})(?![0-9A-Za-z])')
SEC_RE = re.compile(r'§(\d{1,2})')

def plan(text):
    """Assign ids to every journal and page before rendering, so links can resolve."""
    idx = {"areas": {}, "sections": {}, "journals": []}
    run_id = fid("journal", RUNNING); run_pages = []
    for n, title, body in K.sections(text):
        if n in LAYERS:
            jname, sort = LAYERS[n]; jid = fid("journal", jname)
            intro, areas = K.split_section(body)
            pages = [("intro", f"{n}. {title}", intro, fid("page", jname, "intro"))]
            idx["sections"][n] = (jid, pages[0][3])
            for aid, atitle, abody in areas:
                pid = fid("page", aid)
                pages.append((aid, f"{aid}. {atitle}", abody, pid))
                idx["areas"][aid] = (jid, pid)
            idx["journals"].append((jid, jname, sort, pages))
        else:
            pid = fid("page", RUNNING, n)
            run_pages.append((f"s{n}", f"{n}. {title}", body, pid))
            idx["sections"][n] = (run_id, pid)
    idx["journals"].insert(0, (run_id, RUNNING, 0, run_pages))
    return idx

TOKEN_RE = re.compile(r'(@UUID\[[^\]]*\]\{[^}]*\})|' + ID_RE.pattern)

def link_refs(md, idx, self_id=None):
    """Rewrite area ids (M26) and section marks (§3) as @UUID links; leaves existing links alone."""
    def area(a):
        if a == self_id or a not in idx["areas"]: return a
        j, p = idx["areas"][a]; return f"@UUID[JournalEntry.{j}.JournalEntryPage.{p}]{{{a}}}"
    def sec(m):
        n = int(m.group(1))
        if n not in idx["sections"]: return m.group(0)
        j, p = idx["sections"][n]; return f"@UUID[JournalEntry.{j}.JournalEntryPage.{p}]{{§{n}}}"
    md = SEC_RE.sub(sec, md)
    return TOKEN_RE.sub(lambda m: m.group(1) or area(m.group(2)), md)

def to_html(md):
    return markdown.markdown(md, extensions=["tables", "sane_lists"])

def page_doc(name, html, pid, sort):
    return {"_id": pid, "name": name, "type": "text", "title": {"show": True, "level": 1},
            "text": {"format": 1, "content": html}, "sort": sort,
            "ownership": {"default": -1}, "flags": {}}

def build(text, folder_id):
    idx = plan(text); docs = []
    for jid, jname, sort, pages in idx["journals"]:
        pdocs = []
        for k, (key, pname, md, pid) in enumerate(pages):
            self_id = key if key[0] in "MTURPXZQ" and key[1:].isdigit() else None
            pdocs.append(page_doc(pname, to_html(link_refs(md, idx, self_id)), pid, (k + 1) * 100000))
        docs.append({"_id": jid, "name": jname, "pages": pdocs, "folder": folder_id, "sort": sort * 100000,
                     "ownership": {"default": 0}, "flags": {}, "categories": []})
    return docs, idx
