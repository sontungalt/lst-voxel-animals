# Pipeline: reference → voxel model → rig → clips → Roblox

Game folder: `~/Documents/Claude/Throw a Meteor for Prehistoric Animals/Models/` (Batch folders `Batch<N>_<Biome>/<Key>/vox/`, boss tests in `TyrantRexTest/`).
Blender: `/Applications/Blender.app/Contents/MacOS/Blender` (5.x, headless `-b`). Rigging core: `~/.claude/skills/lihfolk-stud-voxel/scripts/brick_rig.py`.

## 0. References first (every batch)
1. `/4ghouls-prompter` writes a per-animal Codex prompt. Each animal block has an explicit eye line: `EYE: PROPER eye (iris + pupil + glint)` or `EYE: NO proper eye (flat / glow)`. Ask for proper eyes only on animals that need them (glow: Meteor T-Rex, Titanoboa).
2. Run it through Codex (`~/.local/bin/codex exec`) → `refs/<Key>/<Key>_sheet.png` + head close-ups `views/head_side.png`, `views/head_front.png`.
3. `/4ghouls-prompter` again → the build prompt; hand it to Sonnet subagents (`model: "sonnet"`, effort high), one per animal, each told to use the aaa-kit and this skill.

## 1a. Script-voxel route (normal animals: Tar Pits, Grassland, Jungle)
Per animal in `<Key>/vox/`: `models/<key>_vox.py` (voxtool model), `models/<key>_vox_rig.py` (rig), shared geometry helpers in `models/<key>_geom.py`.
```bash
# run_rig.sh (from vox/): model -> grid -> studded rigged GLB + renders
~/.venvs/voxtool/bin/voxtool build models/<key>_vox.py
~/.venvs/voxtool/bin/python ../../../TyrantRexTest/voxelize_rex/vox_grid.py models/<key>_vox.py output/<key>_vox_grid.npz
Blender -b --factory-startup --python ../../../TyrantRexTest/voxelize_rex/vox_rig.py -- output/<key>_vox_grid.npz models/<key>_vox_rig.py output/mesh <Key>Vox render
```
Copy a passing animal's `vox/` folder (Glyptodon, GroundSloth, DireWolf, Teratorn, ColumbianMammoth) and edit; `run_rig.sh` / `run_anim.sh` there are the exact command lists.
Voxtool axes (x right, y depth with y=0 snout, z up) become brick axes (x centred, y up, z back, front = −z) inside `vox_rig.py`.

## 1b. Brick-numpy route (bosses, the Meteor T-Rex)
One numpy script builds occupancy + colour grids and calls `brick_rig.export(...)` last: `TyrantRexTest/tyrant_rex_v6_brick.py`.
```bash
Blender -b --factory-startup --python tyrant_rex_v6_brick.py            # ~6 s: RIG_OK + <ID>_rig.glb/json in out_<file>/
Blender -b --factory-startup --python tyrant_rex_v6_brick.py -- render  # also the EEVEE preview renders
```
Grid gotchas: voxel centres sit at `lo + .5 + i`. Check which axes are integer vs half-integer before writing masks like `Y == 62` or `abs(Z - z) < .5` (T-Rex: Y integer, Z and X half-integer). A probe that matches nothing prints all −1s: that's this bug, not an empty model.
Back up the script (`_pre<change>_backup.py`) and the out folder before every structural change.

## 2. Clips
```bash
Blender -b --factory-startup --python animate.py -- <out>/anim glb=<out>/<ID>_rig.glb K=<K> name=<ID> [render]
```
- `animate.py` measures bone signs itself (`SIGNS {...}` line): rotations need no flips per rig.
- **K = root-motion scale** vs the pet rig. If you lost it, recover it from an existing anim GLB: max root translation of Charge ÷ 3.0 (T-Rex v6: 75 / 3 = **25**); Idle bob ±0.08·K is a cross-check.
- Clip lengths: Idle 60 f, Walk 48 f (heavy stomp, in place, ground-locked), Charge/Attack ~40 f. 30 fps.
- Re-run clips after every rig change: the GLB the viewer and Roblox use is `<out>/anim/<ID>_anim.glb`.

## 3. Roblox export (owner OK before any upload or swap)
```bash
python3 roblox_glb.py <ID>_rig.glb <ID>_roblox.glb                       # glow pieces re-encoded to sRGB; body stays linear (approved crimson)
Blender -b <ID>_anim.blend --python bake_anim.py -- <anim>/bake.json     # per-key rigid deltas
~/.rokit/tool-storage/lune-org/lune/0.10.5/lune run anim_to_rbxm.luau <anim> 1   # -> Idle/Walk/Attack .rbxm
```
- Upload: Roblox Studio MCP `open_cloud_invoke` POST `/assets/v1/assets`, body `{"request":{"assetType":"Model","displayName":...,"creationContext":{"creator":{"userId":"<YOUR_ROBLOX_USER_ID>"}}}}`, file `fileContent` = `_roblox.glb`, scopes `asset:read asset:write`; poll GET `/assets/v1/operations/<id>`.
- Swap into `ReplicatedStorage.Animals.Dino<Key>` with the Jungle/Grassland swap script: back up the old template to `ServerStorage._<Batch>VoxBackup.Dino<Key>_<ver>` first; re-centre RootPart to ground; rebuild Bounds + BoundsWeld; scale longest side to the old TrueSize; copy old attributes; set `Anim_`/`AnimLen_` Idle+Walk, `VoxModel=true`, **`Rigged=true`** (AnimalService only unanchors joints when set) and `RigKind`.
- **Fixing a model already in the game (same bones): swap in place, don't rebuild the template.** Upload the new `_roblox.glb`, `InsertService:LoadAsset` it into a ServerStorage staging folder (it imports at raw GLB studs), find the map raw -> template (`raw * BuildScale + small Y offset`; check it on unchanged pieces: they must land within ~0.001), back up the template, record every Motor6D joint in world space, then per part `ApplyMesh` + `Size = raw * BuildScale` + CFrame, and re-derive `C0/C1` from the recorded joints (move only the joints whose pivot changed). Shift FX attachments by the feature's measured offset. Keep `TrueSize`. Uploaded clips keep working when only pivots moved: poses are rotations about the joint. (Meteor T-Rex jaw/eye fix, 2026-11-28.)
- Verify in **Play mode** through `AnimationLibrary.PlayAnimal` and wait 2 s (Edit-mode or bare `Animator:LoadAnimation` tests show 0 movement even on good models). Report the measured part movement.
- Studio `execute_luau` needs `datamodel_type:"Edit"`; `screen_capture` needs a `capture_id`. Don't save or publish unless the owner says.

## 4. Show it
- **Showreel** (MP4 + GIF + views sheet, dark grey bg): `scripts/showreel.py` then `scripts/showreel_pack.py` (see SKILL.md).
- **Interactive viewer** (orbit like the owner's reference recordings, bg #0F1114): copy `scripts/viewer/` to `Models/viewer/`, put GLBs in `models/`, add `[label, path]` to `MODELS`, serve `python3 -m http.server 8765 --directory Models/viewer`. H hides the UI for clean screen recording; drop any `.glb` to view it; Jaw button appears when the rig has a `jaw` bone.
- Send sheets/GIFs with SendUserFile; log every change to the Obsidian note (`Projects/Throw a Meteor.md`) the same turn.
