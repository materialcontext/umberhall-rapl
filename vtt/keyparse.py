"""Parse the Umberhall key (markdown) into sections, area entries and dice tables."""
import re
import env
KEY = str(env.ROOT / "umberhall_key_v2.md")

def load(path=KEY):
    return open(path, encoding="utf-8").read()

def sections(text):
    """[(number, title, body)] for every '## N. Title' section."""
    parts = re.split(r'^## (\d+)\. (.+)$', text, flags=re.M)
    out = []
    for i in range(1, len(parts), 3):
        out.append((int(parts[i]), parts[i + 1].strip(), parts[i + 2].strip().rstrip('-').strip()))
    return out

AREA = re.compile(r'^### ((?:[MTURPXZQOW])\d{1,2})\. (.+?)\n(.*?)(?=^### |\Z)', re.M | re.S)

def split_section(body):
    """Return (intro_markdown, [(id, title, markdown)]) for a key section."""
    m = re.search(r'^### [MTURPXZQOW]\d', body, re.M)
    intro = body[:m.start()].strip() if m else body.strip()
    areas = [(a, t.strip(), b.strip().rstrip('-').strip()) for a, t, b in AREA.findall(body)]
    return intro, areas

def md_tables(md):
    """Every markdown table in md as (header_cells, [row_cells])."""
    out, lines = [], md.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s\-|:]+\|$', lines[i + 1]):
            head = [c.strip() for c in lines[i].strip('|').split('|')]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].startswith('|'):
                rows.append([c.strip() for c in lines[j].strip('|').split('|')]); j += 1
            out.append((head, rows)); i = j
        else:
            i += 1
    return out

def die_range(cell):
    """'2 to 3' -> (2,3); '7' -> (7,7); '18' -> (18,18)."""
    nums = [int(n) for n in re.findall(r'\d+', cell)]
    return (nums[0], nums[-1]) if nums else None
