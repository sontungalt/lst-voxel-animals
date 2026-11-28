# Critic brief: voxel animal vs its reference  (fill {KEY} and {BATCH_DIR}, e.g. ~/Documents/Claude/Throw a Meteor for Prehistoric Animals/Models/Batch4_TarPits)

You are an independent art critic. You did not build this model. Be strict and specific. Do not edit any files.

Animal: {KEY}
- Reference (the spec): `{BATCH_DIR}/refs/{KEY}/{KEY}_sheet.png`, `{KEY}_top_head.png`, and crops in `views/` (`head_side.png`, `head_front.png` are the eye spec).
- Build to judge: `{BATCH_DIR}/{KEY}/vox/compare.png` (reference views next to our voxel renders, a posed frame, walk frames, head close-ups if present). Also look at any `output/mesh/render/*_rigrest.png` and `output/anim/*_34.gif` first frames in that folder if useful.
- Style bar: blocky voxel build with stud texture, flat colours, clear silhouette at phone size. It will never be as smooth as the drawing; judge how well it captures the drawing's shapes, proportions, colours, markings and especially the FACE.

Score out of 10 on: silhouette and proportions (3), head and face incl. EYES (3), colours and markings (2), species signature traits (2). The owner says some eyes look weird and unlike the reference: compare the eye shape, size, position, angle, brow and iris/pupil/glint against `head_side.png` and `head_front.png` and call out every mismatch.

Reply with:
1. Score X/10 with the 4 sub-scores.
2. Up to 6 fixes, most important first. Each fix must be concrete enough for a voxel builder: which part, what is wrong, what to change, with approximate voxel sizes/positions or proportions relative to the head/body (e.g. "eye: make it an almond 5 wide x 3 tall, outer corner 1 voxel higher, top 2 rows covered by the brow; pupil 1x2 vertical, centred; glint 1x1 upper-front").
3. One line: what already matches well and must not be lost.

## Consistency rule (added round 5+)
Earlier critics flip-flopped on eye details (dark socket vs none, tilted vs level). Before you list fixes:
- Measure each eye feature on `views/head_side.png` and `head_front.png` as a ratio of head size: iris size, socket thickness, pupil size, tilt and brow.
- Give each fix against that measured number, and state the number.
- Don't ask to undo something that already matches the reference.
- Owner rules always win over the reference: a proper eye has a pupil with iris on every side and exactly one white glint. Glow eyes are only for the Meteor T-Rex and the Titanoboa.
