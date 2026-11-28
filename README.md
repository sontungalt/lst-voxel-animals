# lst-voxel-animals

A Claude Code skill for building studded voxel (LEGO-brick) animals and dinosaurs for Roblox: reference sheets, voxel build, rigging (ball-joint jaws), eyes, Idle/Walk/Attack clips, a critic loop, a showreel and an interactive orbit viewer.

## Install

```bash
git clone https://github.com/sontungalt/lst-voxel-animals ~/.claude/skills/lst-voxel-animals
```

Restart Claude Code. The skill loads when you ask for voxel or stud animal work, or by name.

## Needs
- Blender 5.x (headless) for `scripts/head_check.py` and `scripts/showreel.py`
- Python 3 with Pillow, and ffmpeg, for `head_compare.py` and `showreel_pack.py`
- The `lihfolk-stud-voxel` skill, for `brick_rig.py` (the rigged GLB export)
- An internet connection for `scripts/viewer/` (it loads three.js from unpkg)

Some paths in the references point at the author's own game folders. Change them to your own.
