---
name: lst-voxel-animals
description: LST Voxel Animals. The house workflow for studded voxel (LEGO-brick) animals, dinos and bosses for Roblox games like Throw a Meteor for Prehistoric Animals. Covers reference sheets, the voxel build (script-voxel and brick-numpy routes), rigging that doesn't tear (ball-joint jaws), eyes that read from every angle, Idle/Walk/Attack clips, the Fable critic loop to 8.5/10, the dark-background interactive viewer, the showreel, and the Roblox upload/swap. Use it whenever someone wants to model, remodel, fix, rig, animate, review, show or ship a voxel/stud/blocky animal or dinosaur, even if they just say "make the next dino batch", "the jaw looks off", "the eyes are weird", "show me the T-Rex walking", "turntable", "viewer" or "swap it into the game".
---

# LST Voxel Animals

Studded voxel animals for Roblox, the way this owner approves them. Builds on `lihfolk-stud-voxel` (its `brick_rig.py` does the studded, greedy-meshed, rigged GLB export). This skill adds the game's workflow, the owner's rules and the fixes for the problems that came up while shipping the Tar Pits batch and the Meteor T-Rex.

Read before work: the aaa-kit (`~/Projects/aaa-kit` CLAUDE.md, HIERARCHY.md, docs/FRAMEWORK.md), both vaults (personal Obsidian `Projects/Throw a Meteor.md` + `Projects/Game Dev Lessons/Gold Standards/Other 3D Models.md`; LihFolk is read-only), and the reference file for the step you're on:

| Step | Read |
|---|---|
| refs, build, clips, export, showing | `references/pipeline.md` |
| any bone/joint, jaw gaps, "neck is off" | `references/rigging.md` |
| any eye work, "eyes are weird / off" | `references/eyes.md` |
| scoring, review rounds | `references/critic-loop.md` + `references/critic_brief_template.md` |

## Owner rules (these win over references and critics)
- **Studs stay**: the Roblox square-stud texture on every brick. No smooth or no-stud voxel looks, no low-poly versions (both rejected: "weird", "looks like a baby").
- **Eyes**: proper eye = iris, dark pupil enclosed by iris on every side, exactly one white glint, pupil centred. Glow eyes only for the Meteor T-Rex and the Titanoboa. One eye per side visible from any angle.
- **Budget**: under ~30k tris per animal (bosses up to ~45k), every piece ≤ 20k.
- **Quality bar**: a fresh Fable-low critic scores ≥ 8.5/10 before the owner sees it as done.
- **Owner OK** before any upload, swap into the game, save or publish. Renders and local files are fine without asking.
- **Log** every model/rig/Studio change to the Obsidian note the same turn; reusable lessons go to Game Dev Lessons.

## Workflow
1. **References**: 4ghouls prompt → Codex sheets with an explicit `EYE:` line per animal → build prompt (pipeline.md §0).
2. **Build** by copying the closest passing animal, never from scratch: Glyptodon/GroundSloth/DireWolf/Mammoth (quadrupeds), Teratorn (bird), Meteor T-Rex (biped boss, brick-numpy route). Back up the script before structural edits.
3. **Rig**: copy the matching rig file. Every moving piece that meets its parent across a wide face (jaw, neck) gets a ball cut round its pivot (rigging.md). Look for `RIG_OK` and the tri count.
4. **Clips**: `animate.py` with the right `K` (pipeline.md §2). Re-run after every rig change.
5. **Check the head** before any critic: `scripts/head_check.py` (eyes from front, HIGH 3/4, 3/4, side; jaw sweep side + 3/4). Fix doubled/broken eyes and jaw seams first: they cost the most points and the owner spots them immediately.
6. **Critic loop** to ≥ 8.5 (critic-loop.md), sending each passing sheet.
7. **Show**: showreel and/or viewer (below). Test one model in the game at play distance before a long loop on a new style.
8. **Ship** with the owner's OK: roblox_glb → bake → rbxm → Open Cloud upload → swap script → Play-mode test through `AnimationLibrary.PlayAnimal` (pipeline.md §3).

## Scripts (in `scripts/`)
```bash
S=~/.claude/skills/lst-voxel-animals/scripts; B=/Applications/Blender.app/Contents/MacOS/Blender
# head QA: eyes x4 angles + jaw sweep; run on the old and new anim .blend, then compare
$B -b <out>/anim/<ID>_anim.blend --python $S/head_check.py -- <qa>/before jaw=-10,0,22,34
python3 $S/head_compare.py <qa>/before <qa>/after <qa>/head_before_after.png
# showreel: turntable (Idle) + walk side/3-4 + jaw open/close close-ups, dark grey bg -> MP4 + GIF + views sheet
JAW=-10,22 $B -b <out>/anim/<ID>_anim.blend --python $S/showreel.py -- <out>/showreel test   # 15 test frames first
JAW=-10,22 $B -b <out>/anim/<ID>_anim.blend --python $S/showreel.py -- <out>/showreel         # ~500 frames, run in background
python3 $S/showreel_pack.py <out>/showreel "Meteor T-Rex v6"
# interactive viewer (bg #0F1114, damped orbit, clip buttons, Jaw demo, H hides UI, drag-drop .glb)
cp -R $S/viewer <Models>/viewer && mkdir -p <Models>/viewer/models && cp <out>/anim/<ID>_anim.glb <Models>/viewer/models/
python3 -m http.server 8765 --directory <Models>/viewer      # add [label, 'models/<file>.glb'] to MODELS in index.html
```
- Set the jaw range from the head_check sweep: models built mouth-open are 0° at rest and only shut to about −10°.
- Look at the test frames (a contact sheet) before the full render: crop, framing and jaw direction show up there.
- The viewer loads three.js from unpkg, so it needs internet. `window.__viewer()` exposes bones, camera and controls for QA from the browser console.

## Rejected looks (don't repeat)
Low-poly studded animals · no-stud flat voxels · chibi/baby proportions on the T-Rex · flat one-colour eye slabs on normal animals · plus-shaped or off-centre pupils, two glints · front + side eyes that read as two eyes · a proud brow ledge hiding a recessed eye from above · eye moved onto a corner chamfer on a forward-facing predator (lost the glare) · jaw pieces that own throat/cheek bricks behind their pivot.

## Reporting
Say which reference files and vault notes you used, the critic score, the tri count, what changed, what you tried and dropped, and what is NOT done (not uploaded, not in game, showreel stale). Send sheets/GIFs/MP4s with SendUserFile.
