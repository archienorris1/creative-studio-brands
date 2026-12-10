# AB Systems short refs: what the 13 cards agree on (29 Nov 2026, refs 10 to 13 added 1 Dec 2026)

Rolled up from `ref-01.md` to `ref-13.md`, made with `tools/refstudy.py` on the first 60 s of each. Refs 01 to 09 approved by Archie 1 Dec 2026 and rolled into `../../style/short-style.md`; from the 1 Dec creators round, ref 11 is approved (Archie 1 Dec 2026, "yeh go for it lets try it") as AB's default demo layout (the stage, `../../style/demo-stage.json`, rule 128); refs 10, 12 and 13 stay DRAFT until he approves them. Change counts are approximate (graphics animating in count as changes).

| Ref | Length | Changes / 10 s (whole) | Top half | Bottom half | Longest hold | Brightness | Shape |
|---|---|---|---|---|---|---|---|
| 01 | 108 s | 4.0 | 7.7 | 1.8 | 8.8 s | 17 | dark split, objects top |
| 02 | 21 s | 1.4 | 3.4 | 1.0 | 9.9 s | 236 | light explainer, annotated screenshots |
| 03 | 48 s | 0.8 | 1.3 | 0.6 | 18.1 s | 37 | one take, text behind head, glass cards |
| 04 | 33 s | 5.2 | 5.5 | 4.9 | 4.4 s | 27 | phone chat UI, command then reveal |
| 05 | 66 s | 1.8 | 2.0 | 2.0 | 11.9 s | 111 | split, white UI panel, seam captions |
| 06 | 58 s | 4.7 | 6.7 | 4.2 | 6.7 s | 17 | dark split, terminal captions, odometer |
| 07 | 66 s | 2.3 | 5.0 | 2.0 | 13.2 s | 17 | dark split, same system as 06 |
| 08 | 57 s | 2.7 | 3.0 | 2.8 | 10.0 s | 107 | full-frame, angle cuts, floating captions |
| 09 | 76 s | 1.2 | 5.2 | 1.0 | 21.5 s | 32 | split, live screen recordings |
| 10 | 27 s | 7.5 | 7.9 | 9.4 | 2.3 s | 128 | split, proof flips every ~1.3 s, seam captions |
| 11 | 60 s | 2.5 | 2.7 | 2.5 | 9.0 s | 132 | light grid stage, real tool typing, inset presenter strip (APPROVED: AB default demo layout) |
| 12 | 56 s | 2.0 | 1.8 | 2.7 | 13.2 s | 112 | one take in a real room, figure title, proof on top |
| 13 | 64 s | 2.7 | 4.7 | 1.2 | 10.2 s | 128 | face, then filmed screen, diagram, live run |

**Medians (all 13):** 2.5 changes per 10 s on the whole frame (was 2.3 for the first 9), 4.7 in the top half (was 5.0), 2.0 in the bottom half (unchanged), longest hold 10 s (unchanged). Ref 10 is the outlier at 7.5: fast only because it has a new real page to show every second.

## The pattern

The proof half moves about two and a half times as often as the presenter half. In 6 of the 9, the presenter shot is one continuous take and the pace comes entirely from the top panel. That's the cheapest way to look fast: one clean take of Ben, with the graphics doing the cutting.

Dark wins in the first nine: 6 of 9 sit on near-black (brightness under 40), which suits Ink #191A19. The two light ones (02, 05) are the explainer-style refs, and both put UI on white, which suits Ivory #F3F0E9 for portal screens. All four new refs are mid-bright (112 to 132): real lit rooms and light UI stages. That widens the case for Ivory stages when the proof is a light tool screen.

Every ref opens on a result, a claim or the product within 2 s (a number, a repo, the output), never on the presenter introducing himself. The new four confirm it: a product mark (10), a title card (11), a figure (12), a named promise ("Jev in <60s", 13). 4 of the first 9 end on a comment keyword in the studied minute; 3 of the new 4 do.

## Moves worth building into the AB motion kit (ranked)

1. **Odometer number** (06): dim zeros, then digits roll up to a real figure in about 0.8 s, in heavy mono. Plex Mono, Cobalt.
2. **Command, send, reveal** (04): type a command, send, result arrives blurred and a scan line wipes it sharp in about 0.5 s. Fits portal and automation demos with live screen.
3. **Terminal captions** (06, 07): captions typed after a "> " prompt with a block cursor. Very on-brand for a systems company. Needs Archie's call, since it changes the caption system from rule 97 styling.
4. **Setup checklist** (07): steps tick in one by one. Made for build-alongs.
5. **Recurring hero object as chapter marker** (01): one AB system diagram that comes back at each new section.
6. **Hand annotation on real screenshots** (02): Cobalt marker circles and labels on portal screens.

Added from refs 10 to 13 (ref 11 approved 1 Dec and built as the stage layout; the rest draft):

- **Type the command, show the result, inset strip** (11): an Ivory grid stage owns the top 70%, the real tool types one command and the result fills in, Archie in a rounded Ink strip at the bottom. Approved 1 Dec 2026 and built: `tools/demo_stage.py`, rule 128.
- **Run it live and show the receipt** (13): input, tool, output diagram first, then the real run on screen, ending on the time it took. Made for the missed-call and inbox ideas.
- **Proof flip** (10): a new real screen every 1 to 1.5 s with a 1 to 3 word seam caption. Only when there is genuinely that much real proof; otherwise it reads as stock.
- **Result title hook** (12): the real result as a 3 to 4 s title over the room before any explanation. Real AB results only, with the client's OK.

## Leave behind

Floating captions that move around the face (08) clash with rule 97 and the no-mouth rule. Text behind the head (03) needs a clean cut-out on every shot, so it's slow to make. Ref 12's long serif subtitles and ref 13's filmed-monitor shots (soft, handheld) also stay behind: AB captions are Plex and screens are captured clean. Also leave out every ref's own colours (neon red, lime, orange, gold, cyan), serif italics and condensed all-caps, since AB is IBM Plex Sans in Cobalt, Ink and Ivory.

## Shoot-day note for Ben

Ref 08's front and profile angle cuts need a second camera position. Worth adding to the recording checklist if we want full-frame Shorts.
