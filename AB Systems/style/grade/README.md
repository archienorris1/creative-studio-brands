# AB Systems colour SOP (organic, AB only)

Two layers, always in this order:

1. **Person fix** (`people/<name>.json` -> `luts/<name>.cube`): makes that person's camera sit like Ben's.
   - Archie: `luts/archie.cube` -> `grade.py --source archie`
   - Ben: none needed (the look was fitted on Ben's camera)
2. **AB look** (`look.json` -> `luts/brand.cube`): deep blacks, warm skin, room left bright. Applied to every AB face shot.

Screens, graphics and captions are never graded.

Why two layers: the AB look alone over-saturates and crushes contrasty footage (Archie, 2026-12-01: "too much saturation in the AB look, no fix").

Commands (from the Creative Studio folder):

    python3 tools/grade.py face.mp4 out.mp4 --brand "AB Systems" --source archie
    .runtime/venv/bin/python tools/lumetri.py fit <clip> patches.json people/<name>.json --finish "workspaces/AB Systems/style/grade/look.json"
    .runtime/venv/bin/python tools/lumetri.py cube people/<name>.json "workspaces/AB Systems/style/luts/<name>.cube"

New person or new camera: fit a fix on 3 to 5 frames (skin, dark clothes, a wall), show Archie before/after, then bake.
