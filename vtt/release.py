"""Package the built module as a Foundry release: module.json + module.zip with the manifest URLs
Foundry needs to install from a GitHub repository and to notice updates.

    python3 release.py --version 1.0.0 --repo yourname/umberhall

In CI the version comes from the git tag. Locally, `--version dev` produces an installable build whose
manifest still points at the latest release.
"""
import argparse, json, os, re, shutil, subprocess, sys, zipfile
from pathlib import Path
import env

CONFIG = env.ROOT / "project.json"

PLACEHOLDER = "CHANGE-ME"

def detect_repo():
    """owner/name from project.json, then the CI environment, then the git remote."""
    if CONFIG.exists():
        r = json.loads(CONFIG.read_text(encoding="utf-8")).get("repo")
        if r and PLACEHOLDER not in r: return r
    if os.environ.get("GITHUB_REPOSITORY"): return os.environ["GITHUB_REPOSITORY"]
    git = shutil.which("git")
    if git:
        p = subprocess.run([git, "remote", "get-url", "origin"], capture_output=True, text=True, cwd=str(env.ROOT))
        m = re.search(r"github\.com[:/]+([^/]+/[^/.]+)", p.stdout.strip())
        if m: return m.group(1)
    return None

def urls(repo, version):
    base = f"https://github.com/{repo}"
    return {"url": base,
            "manifest": f"{base}/releases/latest/download/module.json",
            "download": f"{base}/releases/download/v{version}/module.zip",
            "readme": f"{base}#readme",
            "bugs": f"{base}/issues",
            "changelog": f"{base}/releases"}

def zip_module(src: Path, dest: Path):
    """Zip with module.json at the ROOT, which is what Foundry's installer expects."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists(): dest.unlink()
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for base, _dirs, files in os.walk(src):
            for f in files:
                p = Path(base) / f
                z.write(p, str(p.relative_to(src)).replace(os.sep, "/"))
    return dest

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", default=os.environ.get("RELEASE_VERSION", "0.0.0-dev"))
    ap.add_argument("--repo", default=None)
    ap.add_argument("--skip-build", action="store_true", help="reuse dist/umberhall as already built")
    args = ap.parse_args()
    version = args.version.lstrip("v")
    repo = args.repo or detect_repo()
    if not repo:
        sys.exit("No GitHub repository known. Pass --repo owner/name, or set \"repo\" in project.json.")
    if PLACEHOLDER in repo:
        print(f"  ! project.json still says {repo}. Set it to your own owner/name, or the manifest URL will be wrong.")

    if not args.skip_build:
        import build_module
        build_module.main()

    built = env.DIST / "umberhall"
    manifest = json.loads((built / "module.json").read_text(encoding="utf-8"))
    manifest["version"] = version
    manifest.update(urls(repo, version))
    manifest.setdefault("media", []).append({"type": "cover", "url": f"https://raw.githubusercontent.com/{repo}/main/docs/cover.webp"})
    (built / "module.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    rel = env.DIST / "release"; env.rmtree(rel); rel.mkdir(parents=True)
    shutil.copy(built / "module.json", rel / "module.json")
    zip_module(built, rel / "module.zip")
    size = (rel / "module.zip").stat().st_size / 1e6
    print(f"release {version} for {repo}")
    print(f"  {rel / 'module.json'}")
    print(f"  {rel / 'module.zip'}  ({size:.1f} MB)")
    print(f"  manifest URL for Foundry: {manifest['manifest']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
