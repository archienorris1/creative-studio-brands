# AB Systems: Short style (draft, measured 2026-11-27)

Measured from the 9 editing references in `references/short/references.md`. First 60 s of each, sampled every 0.2 to 0.25 s, viewed in the browser (nothing downloaded). Cut counts use frame difference on the top and bottom halves separately, so a "top" cut means the proof half changed while the presenter kept talking. Numbers are approximate. Status: DRAFT until Archie approves.

## What the references do (numbers)

| # | Length | Cuts / 10 s | Brightness (0 to 255) | Layout |
|---|---|---|---|---|
| 1 | 108 s | 3.2 | 38 | Split: graphic top, presenter bottom, black ground |
| 2 | 21 s | 5.3 | 170 | Split: white UI cards top, presenter bottom |
| 3 | 48 s | 2.3 | 57 | Presenter at desk, graphics pop in top half |
| 4 | 33 s | 2.8 | 48 | Phone screen full frame, presenter cut-outs, big numbers |
| 5 | 66 s | 3.0 | 141 | Split: product UI top, presenter bottom |
| 6 | 58 s | 2.9 | 43 | Split: proof cards top, presenter bottom, black ground |
| 7 | 66 s | 1.7 | 40 | Split: app UI top, presenter bottom, black ground |
| 8 | 57 s | 4.4 | 121 | Presenter full frame, words on the chest, short full-screen B-roll |
| 9 | 76 s | 2.7 | 61 | Split: code / screen top, presenter bottom |

- Median pace: about 3 cuts every 10 s (range 1.7 to 5.3). Most cuts change the proof half only, so the presenter reads as one continuous take.
- Layout: 6 of 9 use a 50/50 vertical split, proof on top, presenter mid-shot on the bottom.
- Ground: 6 of 9 dark (near black), 2 light.
- Captions: 1 to 3 words at a time, white, bold sans, centred on the seam between the halves or just under it. One key word sometimes coloured.
- First 3 s: a result, a number or the product on screen before the explanation (e.g. a revenue figure, "20K", "$15M").
- Big numbers become full-width graphics.
- Ending: 6 of 9 ask viewers to comment a keyword.
- Rooms: presenter in a real, dim room with practical lights; mic visible in most.

## AB Systems version (proposed)

Keep the pace and layout. Keep AB Systems' own look.

- **Canvas:** 1080 x 1920. Top half (0 to 960 px) proof, bottom half presenter. Full-frame presenter for the hook line and the CTA.
- **Pace:** 3 proof changes every 10 s. Never a jump cut on the presenter unless a retake or stutter is removed.
- **Ground:** Ink `#191A19` behind proof. Proof sits on Ivory `#F3F0E9` cards with a 30 px radius (rule 84 scale ×1 at 1080 wide).
- **Accent:** Cobalt `#2B3CF1`, one accent per graphic, on the point being made (rule 33).
- **Font:** IBM Plex Sans. Captions 600 weight, 78 px, Ivory with a soft shadow, 1 to 3 words, on the seam (y about 960). One key word per line in Cobalt on an Ivory pill.
- **Numbers:** spoken results get a full-width number graphic in 204 px Plex Sans 600.
- **Hook:** the result or the real screen is on by 1.5 s (rule 9).
- **Logo:** AB monogram (`logo-ab-joinery.png`) only on the title and end card, never as a watermark.
- **CTA:** spoken CTA from the script method, with an end card. Comment-a-keyword only if Archie wants it.
- **Sound:** Epidemic soft whooshes and clicks, studio limits (3 a minute, 4 s apart). Music bed quiet under the voice.
- **Music:** modern and trendy, never corporate (Archie, 18 Dec 2026): lo-fi or chill hip hop, funk or electronic beats, instrumental only, entering on the beat. Current AB set in `music/`: Arrows (Mar Vei), Mango Fizz (Jobii), Iced Chai (baegel), Don't Funk with Me (Daniel Fridell). `music/RETIRED.txt` lists the corporate tracks never to use again.

## Who's on camera

- **Ben**, AB Systems co-founder (filmed the auction house enquiry video).
- **Archie**, AB Systems co-founder.

Jack is Upper Floor's co-founder and never appears in AB Systems content.

## Open questions for Archie

1. Dark ink ground (like the references) or ivory ground (like absystems.io)?
2. Comment-a-keyword CTA, or a plain spoken CTA?

## From the reference cards (1 Dec 2026)

- **Pace:** medians across the 9 refs are 2.3 changes per 10 s on the whole frame, 5.0 in the top half and 2.0 in the bottom half. Longest hold 10 s.
- **Split:** the presenter stays one take; the top panel does the cutting.
- **Ground:** 6 of 9 sit on near-black.
- **Open:** every ref opens on a result, claim or product within 2 s.
- **Captions:** terminal captions (rule 127).
- **Library:** `odometer`, `command-reveal` and `setup-checklist` come from refs 06, 04 and 07.
- Full cards in `references/short/cards/`.

## Default demo layout: the stage (approved by Archie 1 Dec 2026, from short ref 11)

Any beat that shows a real screen or a tool doing the job uses the **stage**: Ivory #F3F0E9 stage with a subtle grid on the top 70%, a title card for the hook (AB monogram, Plex Sans 700, one word in Cobalt #2B3CF1 instead of an italic), the real screen in a clean white window, the presenter in a rounded Ink #191A19 strip at the bottom, and a cut to full face on the strongest one or two lines. Stage captions are the terminal captions in Ink on the seam (61.5%, above the app UI band); full-face captions stay on the chest. Settings: `demo-stage.json`. Build: `python3 tools/demo_stage.py <plan.json> <out.mp4>` (plan format in the tool's header; worked example `../tests/2026-12-01-demo-stage/plan.json`). Rule 128. It is its own layout in the rule 104 rotation.
