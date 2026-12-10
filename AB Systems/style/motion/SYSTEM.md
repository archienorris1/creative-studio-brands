# AB Systems motion design system v2 (2026-11-28)

Built from the reference comparison (`../../references/short/compare-2026-11-27.html`), on Archie's instruction to action every lesson. Rules 98 to 104 in `styles/rules.json` are the enforceable version. AB Systems only.

## Files

- `brand.css`: the tokens (Ink #191A19, Ivory #F3F0E9, Cobalt #2B3CF1, IBM Plex Sans).
- `kit/ab-kit.css`, `kit/ab-kit.js`: the lit ground, cards, type voices and chain motif. Copy them next to a comp with `tests/2026-11-28-v5/prep.sh <comp dir>`.
- Worked examples: `tests/2026-11-28-v5/comps/` (status, reviews-s3, inbox, hero819, depts, flow-s3) and `build_v5.py` (block list, FULL layout).

## The seven rules, in numbers

1. **Real content only (rule 98).** Every label and figure comes from a screenshot, the footage or the script. Rebuild the real UI (the portal's Status overview, Department breakdown, 30-day volume). No grey bars. Remove client names and logos.
2. **A new picture every 2.5 s or less (rule 99).** References change every 1 to 2 s. Ben's Miro board appears for 2.5 s at most, then cuts to a rebuilt piece of it.
3. **One hero number per Short (rule 100).** Plex Sans 600, 240 to 400 px, counted up with expo.out over 1.0 to 1.1 s, a mono kicker above it saying what it counts, and a serif italic line under it. Never "+100%" against an empty previous period.
4. **Light and depth (rule 101).** `AB.ground()` gives ink plus one cobalt light (rgba(43,60,241,.75), blurred, follows the hero), four seeded grain plates at 7% cycled at 15 fps, and a vignette. Cards have a layered shadow and a light top edge. One light per frame. No flares, no hue-shifting gradients.
5. **Three type voices, one family (rule 102).** Plex Sans for all text. IBM Plex Serif Italic for the one accent line or word. IBM Plex Mono for kickers, statuses and field values (26 px, tracking .14em, uppercase). Big numbers on cards use Plex Serif upright, as the real portal does.
6. **Owned motif (rule 103).** Interlocking chain links (`AB.chain`, `AB.chainDraw`): links draw, then slide together. Use it where two things connect (an enquiry and its reply, the end card). Once per graphic.
7. **Rotate layouts (rule 104).** Split (comp 1080 x 960 on top, Ben below), FULL (comp 1080 x 1920, Ben in a 330 px circle at 700, 1180) and PROOF (real screen full height, same circle), plus full-frame Ben. Never three in a row the same. Since 1 Dec 2026 STAGE (ref 11: Ivory grid stage, real screen in a window, presenter in a rounded Ink strip, `tools/demo_stage.py` + `../demo-stage.json`) is the default for screen and demo beats (rule 128).

## Library treatments for AB beats (1 Dec 2026)

Three treatments in `motion/library` come from the short reference cards: `odometer` for a real figure (ref 06), `command-reveal` for a command and its real result (ref 04) and `setup-checklist` for setup steps (ref 07). `command-reveal` needs the real screen capture as its result; never a mock.

## Motion numbers

- Cards land power3.out 0.55 s from 60 px down at 0.92 scale, stagger 0.05 to 0.07 s. Start the first element up to 0.3 s before 0 so a run never opens empty.
- Counters expo.out 1.0 s. Bars fill expo.out 0.7 s, stagger 0.07 s. Status chips flip with back.out(1.6) 0.3 s, about 0.25 s apart.
- One pulse per arrival: 0.18 s sine.out up, 0.6 s power2.inOut down, 1.8% scale (the faster back.out pulse fails the pacing flash check).
- Self-check: `frames.mjs still`, then `pacing_check.py`, then the content-cut-review pre-check on the full cut.
