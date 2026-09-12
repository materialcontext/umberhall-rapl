# Running the pipeline on Windows 11, with Foundry on an AWS EC2 Linux box

The build runs on your Windows machine. It produces a folder and a zip, and `deploy.py` uploads that to the server over SSH. Foundry itself never needs Python or Node.

## One-time setup on Windows

1. **Python 3.11 or later** from python.org, with "Add python.exe to PATH" ticked. Then, in PowerShell:

       py -m pip install pillow numpy scipy markdown

   Note that **cairosvg is not in that list**. On Windows, `pip install cairosvg` doesn't work on its own, because it needs the Cairo DLLs. Use resvg instead, below.

2. **Node.js 18 or later** from nodejs.org. Then:

       cd <pipeline folder>\module_build
       npm install

3. **An SVG rasteriser**, for the surface and Quiet Side maps only. Download the `resvg` release for Windows, unzip it, and put `resvg.exe` somewhere on your PATH. It's a single executable with no dependencies.

   You can skip this. The pipeline ships with those two maps pre-rendered in `assets_cache/`, and falls back to them automatically. You only need resvg if you change the maze or the surface art.

4. **OpenSSH client**, for deploying: Settings → System → Optional features → Add → OpenSSH Client. Windows 11 usually has it already.

Then check everything at once:

    cd <pipeline folder>\vtt
    py check_env.py

It prints a pass or fail line per item, with the exact fix for anything missing.

## Everyday use

    cd <pipeline folder>\vtt
    py build_module.py      # builds dist\umberhall\ and dist\umberhall.zip
    py validate.py          # checks ids, pins, links, teleports, assets
    py deploy.py            # uploads to the server and restarts Foundry

## Setting up the deploy

Create `vtt\deploy.json`:

    {
      "host": "ec2-user@your-ec2-ip-or-dns",
      "key": "C:/Users/you/.ssh/foundry.pem",
      "data_path": "/home/ec2-user/foundrydata",
      "restart": "sudo systemctl restart foundry"
    }

- **host:** your SSH login. Amazon Linux uses `ec2-user`, Ubuntu images use `ubuntu`.
- **key:** your `.pem` file. Forward slashes work fine in JSON, and so do escaped backslashes.
- **data_path:** the folder that *contains* Foundry's `Data` directory, which is what Foundry calls the user data path. Find it under Configuration in the Foundry admin screen. The module goes to `<data_path>/Data/modules/umberhall`.
- **restart:** whatever restarts Foundry on your box. If you don't run it under systemd, leave it out and restart it yourself, or just reload the world.

Check it without changing anything:

    py deploy.py --dry-run

It prints every command it would run. When you're happy, drop the flag.

On each deploy the script moves the installed copy to `umberhall.old` before unpacking the new one, so a bad build is one `mv` away from being undone on the server.

## After deploying

In Foundry: enable Umberhall in the world, then import the "Umberhall (Adventure)" compendium again. Every document id is derived from its name, so re-importing **updates** what's there instead of creating duplicates. Anything you've edited by hand inside Foundry will be overwritten, so make changes in the pipeline, not in the world.

## Why this matters for the two machines

The pipeline was Linux-only in a few places, all now fixed:

- fonts were read from a hard-coded Linux path, and are now found on any OS;
- SVG rendering required cairosvg, and now tries cairosvg, resvg, rsvg-convert and Inkscape in turn, falling back to cached renders;
- it shelled out to `rm -rf` and passed file paths inside JavaScript, which broke on Windows backslashes. It now uses Python's own file handling and passes paths as JSON;
- it assumed you ran it from the `vtt` folder. It now works from anywhere, including paths with spaces, which matters because Windows user folders usually have them;
- **zip entries are forced to forward slashes**, since a zip built on Windows with backslash paths will not unpack correctly on the Linux server;
- **asset filename case is checked**, because Windows ignores case and Linux doesn't, so a mismatch would work locally and break on EC2.

## If something goes wrong

| Symptom | Cause and fix |
|---|---|
| `No SVG rasteriser available and nothing cached` | Install resvg, or restore `assets_cache/`. |
| `The Foundry CLI is not installed` | `cd module_build` then `npm install`. |
| `ssh/scp not found` | Add the OpenSSH Client Windows feature. |
| Permission denied on the server | Check the `.pem` path, and that the Foundry user owns `Data/modules`. |
| Module appears but scenes are blank | Assets didn't upload; check `ls Data/modules/umberhall/assets/scenes` on the server. |
| Changes don't show after deploy | Restart Foundry (script changes) and re-import the compendium (content changes). |
