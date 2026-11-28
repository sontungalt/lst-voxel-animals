# Rigging brick animals (brick_rig) — and the joints that tear

`RIG = [(bone, parent, head_xyz, tail_xyz), ...]` in brick coords, root first. Bricks go to the nearest bone segment; `overrides = [(mask, bone), ...]` fix the misses (applied in order, last wins). `brick_rig.limb(X, Y, Z, mask, chain)` splits one mask along its own chain. Each child also copies the parent bricks that touch it (1-brick overlap), so small bends show no holes. Each bone is its own mesh, split until every piece ≤ 20,000 tris; keep the whole model under ~30k for normal animals (bosses up to ~45k).

## Why joints tear
A moving piece swings its bricks around the pivot. Anywhere its old volume is not backed by the parent, you see through the model. The 1-brick overlap only hides tiny bends (≈ 5° at a 10-brick lever). Two rules:
1. **A piece must not own bricks that should stay put.** Check the piece's extent before choosing a pivot: get min/max Y per Z column of the bone's vertices from the rig GLB (import, filter verts by vertex group) and compare with the pivot.
2. **Cut moving piece from parent with a circle round the pivot, not a straight line.** Rotating about P keeps every point at its distance from P, so a boundary that is an arc centred on P slides along itself (ball in a socket). A straight cut through P opens a wedge of the full rotation angle (22° at 10 bricks below the pivot = 4 bricks of air).

## Jaw recipe (Meteor T-Rex v6, 2026-11-28; owner: "when the jaw opens, the neck area is off")
Broken: jaw override = everything below the mouth line back to Z −49.5 and down the throat to Y 44.5, pivot at the mouth corner (Y 71, Z −58). Opening swung the throat forward off the neck.
Tried and rejected: pivot at the jaw's rear centre (smaller gap, still a wedge); pivot at the bottom-rear corner (a big see-through hole: the jaw owned the whole cheek).
Fix (ball joint):
```python
# pivot = centre of the jaw's back end; jaw = lower-head bricks in front of the pivot plus a ball of radius R round it;
# the throat behind the ball rides the head bone. R = half the jaw height at the pivot (jaw spans Y 56-74 at Z -60 -> P=(65,-60), R=9).
RIG: ('jaw', 'head', (0, 65, -60), (0, 56, -77))
OVR: (HEADZ & (Yd < mid), 'head'),
     (HEADZ & (Yd < mid) & ((Z < -60) | ((Y - 65) ** 2 + (Z + 60) ** 2 < 81)), 'jaw')
```
Pick P and R from the jaw's height profile: P at mid-height where the jaw meets the throat, R so the arc runs exactly from the jaw's top to its bottom there (no straight segment left above or below the ball). Result: no gap from −10° (shut) to +34° (roar).

## Model built mouth-open
The rest pose is the open mouth (0°). "Shut" is negative and limited: past ~−12° the T-Rex hinge tore holes. Set the showreel/viewer jaw range from a `head_check.py` sweep (e.g. −10 → +22), not from a guess. A model that must fully close needs the closed jaw built into the voxels.

## Always check after a rig change
- `scripts/head_check.py` jaw sweep, side + 3/4, before/after sheet with `head_compare.py`.
- Re-run `animate.py` (the anim GLB, viewer and rbxm all come from it) and confirm `jaw_open` sign in the SIGNS line is unchanged.
- Tri count still under budget (`RIG_OK ... tris N`).
- Same idea applies to necks into shoulders, tails into hips, wings into chest: ball cuts round each pivot where the piece meets its parent across a wide face.
