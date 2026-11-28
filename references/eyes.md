# Eyes (the owner's #1 complaint: "the eyes are weird and don't look like the reference")

## Which eye
- **Proper eye** (default, every animal): coloured iris, dark pupil enclosed by iris on every side, exactly ONE white glint, pupil centred. Set in the dark eye mask / socket from the reference.
- **Glow eye** (only the red Meteor T-Rex and the Titanoboa, or animals the owner names): ONE flat glow colour (Neon in Roblox), no pupil, no glint, no hot centre, black rim. In-game halo/embers are Studio-side (see the vault note).

## Grid rules for proper eyes
- Centring needs matching parity: an even pupil (2x2) in an even iris (4x4 or 6x6); an odd pupil (3x3) in an odd iris (7x7). Mixed parity pushes the pupil off-centre.
- Iris is most of the eye with a thin rim; a 13-voxel rounded pupil in a 7x7 iris read best on the Mammoth.
- Measure the eye on `views/head_side.png` / `head_front.png` as ratios of head size (iris size, socket thickness, pupil size, tilt, brow) and build to those numbers. Stamp eyes as a fixed pattern AFTER painting/projecting the head (later `put()` wins).

## Corners: one eye, never two
An eye that sits on a head corner, or a front eye plus a separate side eye, shows as TWO broken eyes from 3/4 and from above.
- **Proper eye on a corner** (Teratorn, 7.6 → 8.7): put ONE eye on a stepped 45° chamfer of the head corner (1-2-1 steps), one 2x2 pupil, one glint.
- **Glow slit on a boxy skull** (Meteor T-Rex, 2026-11-28; owner: "eye also is off"): the old front slit + separate side slit + a black brow ledge 1 brick proud broke into amber chunks from a high 3/4 camera.
  Fix: delete the side slit and the proud ledge (brow stays flush black), and wrap the front slit's outer, high end ~6 bricks round the corner onto the side, still rising toward the back, with a black rim above/below. One slit from front, high 3/4, 3/4 and side.
  Tried and rejected: moving the eye onto a 45° chamfer facet. The eyes slid to the far corners as small patches and the face lost its forward angry glare. For forward-facing predators keep the front slit and wrap it.

## Checks
- Run `scripts/head_check.py`: front, **high 3/4 (az −25, el 32)**, 3/4, side. The owner orbits from above in the viewer; a straight side view hides eye breakage.
- Compare against the reference head close-ups at the same angles before calling it done; the critic scores head/eyes /3.
- No covered or protruding eyes (recessed and flush); no brow ledge that hides the eye from above.
