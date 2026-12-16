# Style card: ref-15

**Brand:** Upper Floor (short form reference). Borrow pace, structure and moves; never this video's footage, words, logos, fonts as files or people.
**Source:** https://www.instagram.com/reel/Dg3QnUqN3W1/, studied 0 s to 53 s (landscape, 960x720).
**Best 10 s:** 11 to 21 s: the breakdown run. A plain cream line card per phrase, then a green grid bench where photo cards drop in, a hand-drawn arrow and the result card.
**Take from it:** graphics + pacing (the "how it's made" breakdown beats between the finished shots)
**In one sentence:** finished AI footage first, then the making-of laid out like a desk: one phrase per card, inputs to output with an arrow, held on twos.

## Measured (refstudy + hf measure, see ref-15.json "hf")

| | |
|---|---|
| Cuts per 10 s (whole frame) | 2.84 (average shot 3.3 s, longest hold 10.4 s) |
| Cuts per 10 s, top half / bottom half | 3.79 / 3.22 |
| Brightness median (0 to 255) | 114 (dark 29.4%, light 9.8%) |
| Main colours | #181818 28.0%, #C8C8B8 23.3%, #888858 17.7%, #387858 8.1%, #484848 7.4%, #78A8D8 5.2% |
| Small saturated accents | #6A99E4, #71A6EB, #668FD9, #5594E7 |

## The look

- **Canvas:** the finished footage; breakdown beats on a flat warm cream card or a green cutting-mat grid; tool screens on near-black.
- **Palette roles:** cream ground with one small dark-red phrase; green grid bench; yellow-cream captions on footage. (Ours: UF Cream / Ink / Green only.)
- **Type:** small lowercase serif-ish phrase in the middle of an empty card (about 4% of frame height): the emptiness does the work.
- **Shapes and surfaces:** printed photo cards with a white border, a slight tilt and a soft shadow; no UI chrome.

## The motion (from 12 fps burst sheets, timings in seconds)

- **How things arrive:** photo cards rise about 7% of the frame and settle in 0.53 s, scale 97 to 100%, ease close to circ.out, animated on twos (measured with tools/copymove.py and hf measure curve).
- **How things leave:** hard cut to the next beat.
- **The camera:** still on the cards; handheld in the footage.
- **Between shots:** hard cuts (hf measure: 22 cuts, no flashes in 53 s).

## The rhythm

- **How long a graphic stays up:** 1 to 2.5 s per card; holds median 0.63 s, longest 1.5 s (hf measure events).
- **How busy:** one thing at a time; the bench builds up to 3 cards + arrow + result.
- **First 3 s:** the finished footage with the hook in captions.
- **Ending:** the tool and its offer on screen while the person talks.

## The layout

- **Where things sit:** cards centred; bench inputs left, arrow, result right.
- **Captions:** 2 to 6 words, lower third (about 80% down), on footage only, never on the cards.
- **The person:** full frame in the footage; never on the breakdown cards.

## Signature moves (three at most)

1. **Line card:** one phrase alone on cream, on the word, 1 to 2 s, hard cut out.
2. **Photo-card drop + arrow:** inputs drop in on twos, 0.48 s apart, a hand-drawn arrow draws, the result card lands.
3. **Proof cut:** straight from the bench to the finished shot it made.

## What this editor never does

No transitions, no zooms on the cards, no glow, no more than one colour accent per card.

## For Upper Floor

Built as the UF breakdown set in the motion library (uf-line-card, uf-workbench, uf-takes, uf-prompt-scroll), in Open Sauce Sans with an Instrument Serif Italic accent, Cream / Ink / Green. The photo-card drop was rebuilt as a copied move (timings only). Leave behind: their red phrase colour, their footage, people, captions and the tool screen.
