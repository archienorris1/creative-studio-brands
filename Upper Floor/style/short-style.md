> **Brand kit 18 Dec 2026 (wins over everything below):** Archie's complete Upper Floor kit is the single source (`~/Downloads/Upper Floor Brand Kit`, Drive folder "Upper Floor Brand Kit", logos copied to `logos/kit/`). Signal Orange `#FC3401`, Black `#000000`, White, Warm Paper `#F5F2EB`, Graphite `#272727`. Inter only (`fonts/InterVariable.ttf`): 500 headlines with tight tracking, 400 body, 600 data and CTAs. Black text on orange, never small white text on orange. Logo = kit primary wordmark (`logos/uf-logo-*.png`), never under 150px wide (symbol `logos/uf-symbol-*.png` for small spots), never retyped in Inter, stretched, outlined or shadowed. Emphasis is an orange word, no slant and no serif. Bold, editorial, generous space, colour blocks; no handwritten fonts, decorative arrows, gradients or cute graphics. Read any older colour, font or slant below as these. Earlier packs: `_pre-kit-2026-12-18/`, `_old-green-2026-12-18/`.

# Upper Floor: Short style (DRAFT, measured 2026-11-30; dark stage and warm room approved by Archie 2026-11-30)

Measured from the 14 editing cards in `../references/short/cards/` (byjoeym, dash.directed, aiwithremy, kallawaymarketing) with `tools/refstudy.py`, plus the 16 ideas outliers for format and hooks. Status: DRAFT until Archie approves. Nothing here comes from AB Systems' pack.

## The numbers we're matching

- **Pace:** about 10 picture changes per 10 s on teaching posts (median of the 14), 5 to 7 on talk-to-camera opinion. Longest hold about 4 s. Full-frame cuts only about 3 per 10 s: the presenter stays one take and the graphics do the cutting.
- **Ground:** dark stage (brightness 16 to 40) for teaching and product; a real warm room (86 to 152) for talking.
- **Frame 1 shows the point:** a title plus an empty list, a document, a product, or "Day 1". Never an introduction.
- **CTA:** comment a keyword in 10 of 14. Spoken, in the caption, and as a small label on screen for the last 3 to 4 s.

## Upper Floor's pack (new branding, Archie 18 Dec 2026; reference: the content plan artifact)

The old green pack (Cream, Green #1B8A3F, Open Sauce Sans, Instrument Serif Italic, slanted UPPER / spaced FLOOR logo) is retired and kept in `_old-green-2026-12-18/`. Where a line below still names Green, Cream, Open Sauce or Instrument Serif, read it as the new pack: Orange for Green, Off-white for Cream, Inter Tight for both fonts, a skewX(-12deg) word for the serif accent.

| Role | Value |
|---|---|
| Ground (stage) | Black `#000000` |
| Ground (light cards, carousels) | Warm Paper `#F5F2EB` |
| Accent (UF5) | Signal Orange `#FC3401`: highlights, plus full colour blocks on title and end cards with black text |
| Secondary dark | Graphite `#272727` |
| Type | Inter (OFL, `fonts/InterVariable.ttf`, variable 100-900): 500 headlines tight (-0.04em), 400 body, 600 data/CTA; captions lowercase |
| Accent type | one word per line in Signal Orange, same font, no slant, no serif (italics belong to the logo) |
| Logo | kit primary wordmark: `logos/uf-logo-off.png` (white, on Black), `logos/uf-logo-ink.png` (black, on Warm Paper or Orange), `logos/uf-logo-orange.png` (on Black); 150px wide minimum, else `logos/uf-symbol-*.png` |
| Captions on video | Warm Paper Inter 600 lowercase with a soft shadow, one orange word per line (`captions.json`) |

## Sound set (18 Dec 2026)

Music: `music/` (Epidemic Sound, Archie's subscription), log and rules in `music/sound-set.json`. Modern instrumental beats/electronic, cool and confident, never cheesy corporate, no lead vocals, no whooshes. 18 LU under the voice (UF6 asks 12 or more).

## Three layouts (rotate them, about every 3 s per the studio rules)

1. **Stage** (teaching posts, from ref-12 to 14): Ink ground. Graphic in the top 70% (y 5 to 70%). Archie in a rounded inset strip at the bottom (y 72 to 96%, 24 px radius, 40 px side margins). Cut to full-face Archie for 2 to 3 s on emphasis lines, then back.
2. **Room with type** (opinion, series, concept builds, from ref-06 and 08): Archie full frame in a warm room. Kinetic type stack top left (left margin 10%, y 15 to 30%), mixed sizes, one Ovo accent word in Green. Full-screen inserts of the work.
3. **The work is the post** (spec ads, from ref-05 and 07): no presenter. 9:16 native or 16:9 letterboxed, cuts every 1 to 1.5 s, film grade, subtitle captions small at the bottom, Upper Floor logo end card only.

## Captions

- Stage and room: 1 to 3 words, Open Sauce Sans 700, Cream, centred. Stage: just above the inset (y about 68%). Room: on the chest (y about 70%), never over the mouth.
- When kinetic type is on screen it is the caption. No second caption line.
- Spec ads: subtitle style, sentence case, Open Sauce Sans 500, 1 line, bottom 12%, one key phrase in Green.

## Motion

See `motion/DIRECTION.md`. In short: blur-locked lists, write-on type with a Green leading edge, the proof flip, command-then-result, render-to-campaign. One accent colour, no glow beyond a soft Green bloom behind titles.

## Sound (to build: Upper Floor sound set in `sounds/`)

Soft UI ticks on list reveals, a low whoosh on full-face cuts, a cinematic hit on spec-ad cuts. Music bed quiet under voice. Epidemic Sound, chosen fresh for Upper Floor (nothing from AB's set).

## Who's on camera

Archie for now. Jack joins later.

## Decisions (Archie, 2026-11-30)

- All three layouts in `motion/comps/comps.jpg` approved (Archie, 14:38): dark stage with locked list, warm room with write-on type, Cream format bank. Mix both grounds: Ink stage and Cream cards both belong to Upper Floor. Video teaching posts sit on Ink; Cream is used for cards, quote cards and full-screen title beats inside videos, and for carousels. Rotating the two keeps the 3 s look-swap rule.
- Archie films in a warm room with practical lamps.
- Proof (client results): at most 1 in 5, assumed until Archie says otherwise.
- Accent font: Instrument Serif Italic (option B). Ovo stays on the website only. **Replaced 18 Dec 2026** by the new branding: Inter Tight with one skewX(-12deg) word.

## Optional review lens: the demo reel shape (Brody's reel shape, added 16 Dec 2026)

Upper Floor own-brand only (not paid, not AB, which keeps its own script method). A lens to review a script or cut that shows something built or a result, never a template to write from. Ideas only, our own words. Problem-led Shorts don't use it. The same shape is the optional "demo Short" in `.claude/skills/content-script/SKILL.md`.

1. The hook is said on frame 1: no lead-in, no logo, no breath first.
2. Proof is on screen in the first seconds, and the line points at it ("as you can see…").
3. Name it: the thing gets a short name the viewer can repeat.
4. The promise: what it does for them, in one line.
5. The pain it removes, in their words.
6. 2 to 3 steps, no more.
7. The comment-keyword CTA (cta-card treatment, keyword from the post).
8. Exact strings (URLs, prompts, prices, settings) are on screen while the voice says the gist, never read out in full.
9. About 210 words a minute (3.5 a second, a touch under our usual 4 a second estimate): time the script at that pace.
