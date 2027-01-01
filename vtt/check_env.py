"""Preflight: tells you what this machine can and cannot do, with the exact fix for each gap.
Run:  python3 check_env.py     (Windows:  py check_env.py)"""
import importlib, platform, shutil, sys
import env

def line(ok, label, detail=""):
    print(f"  [{'OK ' if ok else 'XX '}] {label}{('  -> ' + detail) if (detail and not ok) else ''}")
    return ok

def main():
    print(f"Umberhall pipeline check on {platform.system()} {platform.release()}, Python {sys.version.split()[0]}")
    print(f"  pipeline folder: {env.ROOT}")
    ok = True
    print("\nPython packages")
    for mod, why, fix in [("PIL", "image work", "pip install pillow"), ("numpy", "alignment maths", "pip install numpy"),
                          ("scipy", "wall matching for Dungeon Alchemist imports", "pip install scipy"),
                          ("markdown", "the key -> journal HTML", "pip install markdown"),
                          ("shapely", "room geometry: shaped floors, insets, hatching", "pip install shapely")]:
        try: importlib.import_module(mod); line(True, f"{mod} ({why})")
        except ImportError: ok = line(False, f"{mod} ({why})", fix) and ok

    print("\nNode and the Foundry CLI")
    node = shutil.which("node") or shutil.which("node.exe")
    ok = line(bool(node), "Node.js", "install Node 18+ from nodejs.org") and ok
    cli = (env.MODULE_BUILD / "node_modules" / "@foundryvtt" / "foundryvtt-cli").exists()
    ok = line(cli, "@foundryvtt/foundryvtt-cli", f"cd {env.MODULE_BUILD} && npm install") and ok

    print("\nSVG rasteriser (needed for every painted map)")
    rs = env.available_rasterisers()
    cached = sorted(env.CACHE.glob("*.png")) if env.CACHE.exists() else []
    if rs:
        line(True, "found: " + ", ".join(rs))
        line(env.filters_supported(), "runs texture filters (feTurbulence, lighting, displacement)",
             "only resvg/rsvg-convert/Inkscape can; CairoSVG falls back to plain drawn patterns. pip install resvg-py")
    elif cached: line(True, f"none installed, but {len(cached)} cached render(s) will be reused")
    else:
        ok = line(False, "none, and nothing cached",
                  "pip install resvg-py  (or put resvg.exe on PATH)") and ok

    print("\nOptional, for deploying to a Foundry server")
    for exe, why in (("ssh", "deploy.py"), ("scp", "deploy.py"), ("rsync", "faster repeat deploys")):
        line(bool(shutil.which(exe)), f"{exe} ({why})", "Windows 10/11 ship OpenSSH: Settings > Optional features > OpenSSH Client")

    print("\nData files")
    for p in (env.ROOT / "umberhall_key_v2.md", env.ROOT / "nooks.json", env.ROOT / "maze.py", env.VTT / "module_src" / "scripts" / "umberhall.mjs"):
        ok = line(p.exists(), p.name, "missing from the pipeline folder") and ok
    da = sorted([d.name for d in env.DA_EXPORTS.iterdir() if d.is_dir()]) if env.DA_EXPORTS.exists() else []
    line(True, f"Dungeon Alchemist exports present: {', '.join(da) if da else 'none yet (placeholder art will be used)'}")

    print("\n" + ("Ready: run  python3 build_module.py" if ok else "Fix the XX lines above, then run this again."))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
