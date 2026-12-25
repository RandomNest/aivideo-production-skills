# Opening Hours

A nine-second paper edit. All costs, observations and scores are invented test data. There are no rendered frames or viewer results.

**Creative choice.** The first draft had Inez open the shop. It gave her the last action and left Rae waiting for orders. In [the revision](scene.fountain), Inez treats the promotion like an ordinary morning. Try her line while she is still sorting polish tins. Rae understands when she sees the empty hook. Leave the bell off screen.

**Test references.** The brass key has a blue cord. Rae wears a white apron and opens her right hand. Inez keeps a fingertip on the cord until the last frame of the wide. The empty hook sits camera left of the frosted door. Keep the shop sign closed in both visible shots. Inez speaks quietly with her attention on the next repair. Use a cleared scratch voice for a future read.

**Draft package for S01_SH02.** Frame Rae waist up with the empty hook visible over her shoulder. Hold a fixed camera. Keep the blue cord in her right hand. She looks up and takes one step out. Do not reveal Inez in the reflection. Use 120 frames at 24 fps for the plan. No render workflow has been selected.

## Rehearse the handoff

Run from the repository root.

```sh
python3 studio.py check examples/demo_short_film
python3 studio.py budget examples/demo_short_film/budget.json
```

1. The rejected door change leaves version 1 intact. The accepted key transfer produces version 2. The final recorded fact still says locked because the bell is a sound cue and the opening is unseen.
2. The wide uses the entry state. The reverse called `wrong` scores perfectly on every visible category but still fails because the key stayed with Inez. The cut selects `wide` and `look` for 216 frames. The human review remains pending.
3. In a copy, move the bell to frame 120. Both selected shots still pass. The cut fails because the bell now precedes the look. Move the cue back before requesting another render.
4. The proposed second attempt projects 820 cents and 410 GPU seconds. Change `attempts_used` to 2 and the next attempt stops. The budget check is a calculation only.

**Blind viewing question.** Who opens tomorrow, and when did you decide? If viewers answer only after the bell, try holding the empty hook longer. Record their actual words separately from these predictions.
