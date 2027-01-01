"""Cross-platform plumbing: paths, fonts, SVG rasterising (with a cache) and calling the Foundry CLI.

Works the same on Windows 11, macOS and Linux. Nothing here assumes a shell, a font location,
or that the current working directory is `vtt/`.
"""
import hashlib, io, json, os, platform, shutil, subprocess, sys, tempfile
from pathlib import Path

VTT = Path(__file__).resolve().parent
ROOT = VTT.parent                        # the pipeline folder
DIST = ROOT / "dist"
OUT = ROOT / "out"
DA_EXPORTS = ROOT / "da_exports"
CACHE = ROOT / "assets_cache"
MODULE_BUILD = ROOT / "module_build"
IS_WINDOWS = platform.system() == "Windows"

def rmtree(p):
    shutil.rmtree(Path(p), ignore_errors=True)

def ensure(*paths):
    for p in paths: Path(p).mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- fonts
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/Library/Fonts/Arial Unicode.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf",
    r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\calibri.ttf",
]
_font_cache = {}

def font(size):
    """A TrueType font at `size`, wherever this machine keeps its fonts."""
    from PIL import ImageFont
    if size in _font_cache: return _font_cache[size]
    for c in FONT_CANDIDATES:
        if Path(c).exists():
            _font_cache[size] = ImageFont.truetype(c, size); return _font_cache[size]
    for name in ("DejaVuSans.ttf", "arial.ttf", "Helvetica.ttc"):
        try:
            _font_cache[size] = ImageFont.truetype(name, size); return _font_cache[size]
        except OSError: pass
    _font_cache[size] = ImageFont.load_default()     # last resort: readable, not pretty
    return _font_cache[size]

# ---------------------------------------------------------------- SVG -> PNG
class NoRasteriser(RuntimeError):
    pass

def _try_resvg_py(svg: str, scale: float):
    """resvg via its Python binding. Supports the whole filter set, unlike Cairo."""
    import resvg_py, re
    if scale != 1.0:      # resvg-py has no scale argument: scale the root width/height instead
        def grow(m):
            return f'{m.group(1)}="{float(m.group(2)) * scale:g}"'
        head_end = svg.index(">") + 1
        head = re.sub(r'\b(width|height)="([\d.]+)(?:px)?"', grow, svg[:head_end])
        svg = head + svg[head_end:]
    return bytes(resvg_py.svg_to_bytes(svg_string=svg))

def _try_cairosvg(svg: str, scale: float):
    import cairosvg
    return cairosvg.svg2png(bytestring=svg.encode(), scale=scale)

def _try_exe(exe, args_fn, svg: str, scale: float):
    path = shutil.which(exe)
    if not path: return None
    with tempfile.TemporaryDirectory() as td:
        src, dst = Path(td) / "in.svg", Path(td) / "out.png"
        src.write_text(svg, encoding="utf-8")
        r = subprocess.run([path, *args_fn(src, dst, scale)], capture_output=True)
        if r.returncode != 0 or not dst.exists():
            return None
        return dst.read_bytes()

# Ordered best first. "filters" means the backend implements feTurbulence, the lighting primitives and
# feDisplacementMap; CairoSVG implements only feOffset, feBlend and feFlood, so texture filters are
# silently dropped there and we fall back to drawn patterns instead.
RASTERISERS = [
    ("resvg (Python)", lambda s, k: _try_resvg_py(s, k)),
    ("resvg", lambda s, k: _try_exe("resvg", lambda i, o, z: [str(i), str(o), "--zoom", str(z)], s, k)),
    ("cairosvg (Python)", lambda s, k: _try_cairosvg(s, k)),
    ("rsvg-convert", lambda s, k: _try_exe("rsvg-convert", lambda i, o, z: ["-z", str(z), "-o", str(o), str(i)], s, k)),
    ("Inkscape", lambda s, k: _try_exe("inkscape", lambda i, o, z: [str(i), "--export-type=png", f"--export-filename={o}", f"--export-dpi={96 * z:.2f}"], s, k)),
]

FILTER_CAPABLE = {"resvg (Python)", "resvg", "rsvg-convert", "Inkscape"}

def _present(name):
    if name == "resvg (Python)":
        try:
            import resvg_py  # noqa: F401
            return True
        except Exception: return False
    if name == "cairosvg (Python)":
        try:
            import cairosvg  # noqa: F401
            return True
        except Exception: return False
    return bool(shutil.which("inkscape" if name == "Inkscape" else name))

def available_rasterisers():
    return [name for name, _ in RASTERISERS if _present(name)]

def filters_supported():
    """True when the best available backend can run feTurbulence and the lighting primitives."""
    return any(n in FILTER_CAPABLE for n in available_rasterisers())

def rasterise(svg: str, scale: float, cache_key: str | None = None):
    """SVG string -> PIL image. Uses whichever backend exists; caches by content hash so a machine
    without any SVG tooling can still build from `assets_cache/`."""
    from PIL import Image
    key = None
    if cache_key:
        h = hashlib.sha1(f"{cache_key}|{scale}|{svg}".encode()).hexdigest()[:16]
        key = CACHE / f"{cache_key}-{h}.png"
        if key.exists(): return Image.open(key).convert("RGB")
    last = None
    for name, fn in RASTERISERS:
        try:
            png = fn(svg, scale)
        except ImportError:
            continue
        except Exception as e:
            last = f"{name}: {e}"; continue
        if png:
            if key:
                ensure(CACHE); key.write_bytes(png)
                for old in CACHE.glob(f"{cache_key}-*.png"):
                    if old != key: old.unlink(missing_ok=True)
            return Image.open(io.BytesIO(png)).convert("RGB")
    stale = sorted(CACHE.glob(f"{cache_key}-*.png")) if cache_key else []
    if stale:
        print(f"  ! no SVG rasteriser found; reusing cached art {stale[-1].name} (it may be out of date)")
        return Image.open(stale[-1]).convert("RGB")
    raise NoRasteriser(
        "No SVG rasteriser available and nothing cached.\n"
        "Install ONE of these:\n"
        "  - resvg  (a single .exe, easiest on Windows: https://github.com/linebender/resvg/releases)\n"
        "  - Inkscape (add it to PATH)\n"
        "  - cairosvg + the Cairo DLLs (GTK3 runtime) on Windows; `pip install cairosvg` alone is not enough\n"
        f"Last error: {last}")

# ---------------------------------------------------------------- Foundry CLI
def node_cli(fn: str, *args):
    """Call @foundryvtt/foundryvtt-cli without a shell. Paths go through JSON, so Windows
    backslashes and spaces are safe."""
    node = shutil.which("node") or shutil.which("node.exe")
    if not node: raise RuntimeError("Node.js was not found on PATH. Install Node 18 or later.")
    if not (MODULE_BUILD / "node_modules" / "@foundryvtt" / "foundryvtt-cli").exists():
        raise RuntimeError(f"The Foundry CLI is not installed. Run:  cd {MODULE_BUILD}  &&  npm install")
    script = ("const [fn, ...a] = JSON.parse(process.argv[2]);\n"
              "const cli = await import('@foundryvtt/foundryvtt-cli');\n"
              "await cli[fn](...a);\n")
    # the runner must live beside node_modules so Node resolves the package
    p = MODULE_BUILD / ".fvtt-run.mjs"; p.write_text(script, encoding="utf-8")
    try:
        r = subprocess.run([node, str(p), json.dumps([fn, *[str(a) for a in args], {"log": False}])],
                           cwd=str(MODULE_BUILD), capture_output=True, text=True)
    finally:
        p.unlink(missing_ok=True)
    if r.returncode != 0:
        raise RuntimeError(f"foundryvtt-cli {fn} failed:\n{r.stdout}\n{r.stderr}")
    return r.stdout

def compile_pack(src, dest): return node_cli("compilePack", src, dest)
def extract_pack(src, dest): return node_cli("extractPack", src, dest)
