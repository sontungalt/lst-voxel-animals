# Critic loop (owner rule: Fable 5.2 low, ≥ 8.5/10)

- After each build round run ONE fresh, read-only critic per animal: Agent tool, `model: "fable"`, effort low, brief = `critic_brief_template.md` with `{KEY}` filled and paths pointed at this batch. Never the builder: builder self-scores run 1.5-3 points high.
- Score of record = the fresh critic's. Pass = ≥ 8.5 (silhouette 3, head/eyes 3, colours 2, traits 2).
- Send the critic's fix list (as ratios / voxel sizes) to the SAME builder agent (SendMessage), get `compare_v<N>.png`, re-critic. Name the round in every file (`compare_v7.png`), never overwrite.
- The Read tool caches images by path: copy a re-rendered image to a new name before a critic or you reviews it.
- Owner rules beat critic suggestions: reject "plus-shaped" or off-centre pupils, two glints, glow eyes on normal animals, removing studs.
- Consistency: critics flip-flop on eye details; the brief's consistency rule makes them measure the reference first and never undo what already matches.
- If scores plateau for 2 rounds, change the method (e.g. trace the head from reference crops, chamfer eye) instead of nudging numbers; show the owner the best version if stuck.

## Compare sheet (what the critic reads)
Reference views next to our renders at the same angles (front, side, 3/4, back), a posed frame, walk frames, and head close-ups (side + front + high 3/4) next to `head_side.png` / `head_front.png`.

## Before the owner sees it
- In-game test early: a style that scores well on close-up sheets can still read wrong at play distance (the owner judged two low-poly T-Rex tests "weird" and "looks like a baby"). Put one model in the game at play distance before a long loop on a new style.
- Send each passing sheet (SendUserFile); uploads and swaps only after the owner's OK.
- Offer `/gold <theme> <what>` on praise, `/reject <theme> <what>` on dislike.
