"""Deploy the built module to a Foundry server over SSH (e.g. an AWS EC2 instance).

Configure once in deploy.json beside this file, or pass flags:

    {
      "host": "ec2-user@1.2.3.4",
      "key": "C:/Users/you/.ssh/foundry.pem",
      "data_path": "/home/ec2-user/foundrydata",
      "restart": "sudo systemctl restart foundry"
    }

Then:  python3 deploy.py            (upload, replacing the installed module)
       python3 deploy.py --dry-run  (show what would happen)
       python3 deploy.py --no-restart
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path
import env

CFG = env.VTT / "deploy.json"

def load_cfg(args):
    cfg = json.loads(CFG.read_text(encoding="utf-8")) if CFG.exists() else {}
    for k in ("host", "key", "data_path", "restart"):
        v = getattr(args, k, None)
        if v: cfg[k] = v
    missing = [k for k in ("host", "data_path") if not cfg.get(k)]
    if missing:
        sys.exit(f"Missing {', '.join(missing)}. Put them in {CFG} or pass --host / --data-path.\n"
                 "data_path is the folder holding Foundry's Data directory, e.g. /home/ec2-user/foundrydata")
    return cfg

def ssh_base(cfg):
    a = ["-o", "StrictHostKeyChecking=accept-new"]
    if cfg.get("key"): a += ["-i", str(Path(cfg["key"]).expanduser())]
    return a

def run(cmd, dry, capture=False):
    print("  $ " + " ".join(str(c) for c in cmd))
    if dry: return ""
    r = subprocess.run(cmd, capture_output=capture, text=True)
    if r.returncode != 0:
        sys.exit(f"Command failed with exit code {r.returncode}" + (f":\n{r.stderr}" if capture else ""))
    return r.stdout if capture else ""

def main():
    ap = argparse.ArgumentParser(description="Upload the built Umberhall module to a Foundry server.")
    ap.add_argument("--host"); ap.add_argument("--key"); ap.add_argument("--data-path", dest="data_path")
    ap.add_argument("--restart"); ap.add_argument("--no-restart", action="store_true"); ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(); cfg = load_cfg(args); dry = args.dry_run
    built = env.DIST / "umberhall"
    if not (built / "module.json").exists():
        sys.exit(f"Nothing built yet. Run:  python3 build_module.py   (looked in {built})")
    ssh, scp = shutil.which("ssh"), shutil.which("scp")
    if not ssh or not scp:
        sys.exit("ssh/scp not found. On Windows 11: Settings > System > Optional features > Add > OpenSSH Client.")
    modules = f"{cfg['data_path'].rstrip('/')}/Data/modules"
    target = f"{modules}/umberhall"
    zip_path = env.DIST / "umberhall.zip"
    base = ssh_base(cfg)

    print(f"Deploying {built} -> {cfg['host']}:{target}")
    run([ssh, *base, cfg["host"], f"mkdir -p {modules} && rm -rf {target}.old && if [ -d {target} ]; then mv {target} {target}.old; fi"], dry)
    run([scp, *base, str(zip_path), f"{cfg['host']}:/tmp/umberhall.zip"], dry)
    # unzip on the server (the zip contains the umberhall/ folder), then fix ownership to the Foundry user
    run([ssh, *base, cfg["host"],
         f"cd {modules} && (command -v unzip >/dev/null && unzip -q -o /tmp/umberhall.zip || python3 -c \"import zipfile;zipfile.ZipFile('/tmp/umberhall.zip').extractall('.')\") "
         f"&& rm -f /tmp/umberhall.zip && chown -R $(stat -c '%U:%G' {modules}) {target} 2>/dev/null || true"], dry)
    if not args.no_restart and cfg.get("restart"):
        run([ssh, *base, cfg["host"], cfg["restart"]], dry)
        print("  (Foundry restarted)")
    else:
        print("  Skipped restart. Reload the world in Foundry to pick up script changes.")
    print("\nDone. In Foundry: enable Umberhall in the world, then re-import the 'Umberhall (Adventure)' compendium.\n"
          "Ids are stable, so re-importing updates the existing documents rather than duplicating them.")
    if not dry:
        run([ssh, *base, cfg["host"], f"ls -la {target} | head -20"], dry)

if __name__ == "__main__":
    main()
