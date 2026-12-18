> **Brand kit 18 Dec 2026 (wins over everything below):** Archie's complete Upper Floor kit is the single source (`~/Downloads/Upper Floor Brand Kit`, Drive folder "Upper Floor Brand Kit", logos copied to `logos/kit/`). Signal Orange `#FC3401`, Black `#000000`, White, Warm Paper `#F5F2EB`, Graphite `#272727`. Inter only (`fonts/InterVariable.ttf`): 500 headlines with tight tracking, 400 body, 600 data and CTAs. Black text on orange, never small white text on orange. Logo = kit primary wordmark (`logos/uf-logo-*.png`), never under 150px wide (symbol `logos/uf-symbol-*.png` for small spots), never retyped in Inter, stretched, outlined or shadowed. Emphasis is an orange word, no slant and no serif. Bold, editorial, generous space, colour blocks; no handwritten fonts, decorative arrows, gradients or cute graphics. Read any older colour, font or slant below as these. Earlier packs: `_pre-kit-2026-12-18/`, `_old-green-2026-12-18/`.

> **New branding 18 Dec 2026:** Ink `#0E0E0E`, Off-white `#EDEEEE`, Orange `#EA340E` (highlights only), Inter Tight heavy lowercase with one skewX(-12deg) word. Read Green below as Orange, Cream as Off-white, Open Sauce / Instrument Serif as Inter Tight. Old pack in `../_old-green-2026-12-18/`.

# Upper Floor: motion direction (DRAFT proposal, 2026-11-30)

Built from the measured moves in `../../references/short/cards/` (timings counted from 12 fps bursts). Upper Floor's own pack only: Ink `#0A0A0A`, Cream `#F3EEE1`, Green `#1B8A3F`, Dark Green `#0F5E29`, Open Sauce Sans, Instrument Serif Italic for accent words. Stills of the first three: `comps/` (open `comps/index.html`). Status: DRAFT until Archie approves. Nothing renders or spends credits before his yes.

## Principles

1. **The work is the graphic.** Real Upper Floor ads, renders and campaign frames sit inside the motion. Grey placeholder bars only in comps.
2. **One accent.** Green marks the point being made. Never a second colour.
3. **New picture about every second on teaching posts**, presenter one take underneath.
4. **Sans for the sentence, serif for the feeling.** Open Sauce Sans 700 carries the line; one word in Instrument Serif Italic carries the twist (approved 2026-11-30).
5. **Locked layouts.** Graphics always land in the same slot for a layout, so the eye knows where to look.

## The moves

### 1. Locked list (from ref-12, kallawaymarketing)
All steps are on screen from the first beat but blurred (8 px blur, 40% opacity). Each step sharpens and turns Cream when Archie reaches it; the active row gets a 4 px Green bar on its left.
- Title: blurs in left to right in 0.42 s (5 frames at 12 fps) with a soft Green bloom behind it (radius 140 px, 25% opacity) that fades by 0.6 s.
- Rows: rise 24 px and unblur, staggered 0.08 s (1 frame each). Ease out cubic.
- Unlock: 0.25 s blur to sharp.

### 2. Write-on stack (from ref-08, dash.directed)
Letters write on left to right; the three leading letters are Green and settle to Cream behind them. Measured: 14 capitals in 0.5 s (about 28 letters a second). Small connector words (Open Sauce Sans 500, 44 px) sit above and below one big line (Open Sauce Sans 700 caps, 96 px). The twist word in Instrument Serif Italic, Green, 88 px. Stack sits top left, 10% margin, y 15 to 30%. Lines fade out together in 0.2 s when the thought ends.

### 3. Proof flip (from ref-01, byjoeym)
One fixed card slot (about 36% of frame width, centred, y 52 to 78%). A real ad swaps every 1.0 s with a hard cut and a 4% scale settle (0.12 s). Above it a numbered list fills as Archie names each format. Cream title pill at the top with Ink type.

### 4. Command, then result (from ref-02, byjoeym)
Ink command bar with a Cream mono slash command and a blinking cursor types on at 18 characters a second. Enter: the bar collapses (0.15 s) and the outputs pop in as 1 to 3 Cream-framed cards (0.18 s each, staggered 0.1 s). Made for Upper Floor's own skills and workflows.

### 5. Render to campaign (from ref-08)
Product render turns on Ink with a slow 3% push over 2.5 s, Green rim light only. Hard cut to the photographed campaign frames, full screen, 1 to 1.5 s each, then back to Archie. Shows the creative ladder: concept, product, campaign.

### 6. Full-face punch (from ref-12 and ref-06)
On emphasis lines the inset jumps to full-frame Archie for 2 to 3 s (hard cut, no zoom animation), captions move to the chest. In room shots, alternate two crops (100% and 115%) on sentence breaks instead.

## End card and title

Slanted UPPER / spaced FLOOR logo, Cream on Ink, centred, 0.5 s scale from 96% to 100% with a 0.3 s fade, held 1.2 s. The comment keyword sits above it in a Cream pill: `Comment WORKFLOW`.

## What we leave behind

Meme stickers and comment piles, red or lime accents, script fonts, glowing neon, fake 3D text, stock footage, more than one graphic layer on top of the presenter.

## Building it

The motion library (`creative-studio/motion/`) and the content-motion skill restyle a look to a brand pack. Upper Floor tokens go in `brand.css` next to this file once Archie picks the accent font.
