# Explainer shorts: science, data, money, maps, how things work

Adapted from the director and retention guides of explainer-video (MIT, Crazy Mei; commit 54a75ec; [license](sources/explainer-video/LICENSE)). Their code engine, partner offers and channel-look replication are not part of this skill.

Use for any short that explains: why planes fly, where money goes, how a scam works, a ranking, a map, a before/after. The retention method in [viral-short-method.md](viral-short-method.md) still decides the hook, counters, re-hook, twist and final question; this file decides what the viewer sees while the voice explains.

## The visual brief: a physical event, not a slide

- Before any image or prompt, write one sentence per beat: "The viewer sees [physical object] do [physical action] in [believable place], revealing [idea]." A tank draining through valves, a tower piercing clouds, a paper boat on a dark sea. Never a panel of glowing cards, bullet points or a dashboard when an object can carry the tension.
- **Two-second no-text test**: hide all text. Light, scale and action alone must still show the tension. If only rectangles remain, redesign the beat around a place and an object.
- **Light is a choice per beat**: alternate bright daylight, sky, long afternoon shadows, sunset water, a spotlit model. Not every explainer in dark blue neon. Light follows [cinematic-direction.md](cinematic-direction.md).
- **Type budget**: one big phrase or number and at most one short supporting line per beat. No small labels, fake system tags or boxed subtitles unless the scene is a terminal or a broadcast screen.
- **Own look**: never copy a named channel's visual identity. Build the series' own style bible ([story-animation.md](story-animation.md)) and vary scenes for real; near-identical template videos lose monetization ([monetization-rules.md](monetization-rules.md)).
- **Approval**: production approvals follow [SKILL.md](../SKILL.md), Autonomy: the style frames count as the series bible and are approved before the first video clip is spent; explainers have no screenplay gate, so after that approval episodes follow the state's setting.

## Opening hooks (first 3 s)

Start on the paradox itself, never a title or "welcome" card.

1. **Price paradox**: the sticker price next to the hidden real cost, then the loss slams in.
2. **Divergence**: two lines start together in one year, then split hard.
3. **Myth struck out**: the common belief on screen; a bar strikes the false word and the real cause lands above it.
4. **Scale shock**: a familiar object on one side; the camera travels as the comparison towers across the frame.
5. **Chokepoint zoom**: a world map, then a fast zoom into the single strait, cable or node where most of the flow passes.

Only real, sourced numbers. Date them and keep the source in the state; a made-up figure in an explainer is a false claim.

## Turn each idea into one visual structure

| Idea | What the viewer sees |
|---|---|
| Cause → effect, pipeline | Nodes joined by a path with moving packets |
| Before / after, A vs B | Split frame or opposing bars in two colors |
| Growth or crash over time | A line drawing itself, with a live value at its tip |
| Money mechanics | Stacks, a draining tank, a receipt unrolling item by item |
| Geography, supply chain | Map, route arcs, pins, a zoom on the bottleneck |
| Layers of a system or machine | An exploded view, layers lifting apart |
| Software, a command | A window with typed text and a zoom on the cursor |
| Probability, compounding | Many dots falling and sorting into buckets |

## Pacing and build

- Change the focal state or framing every 3.5–5 s (explainer default; the outlier teardown's rate wins when there is one, [retention-playbook.md](retention-playbook.md) §4).
- Build in the order the voice speaks: the frame or grid first (about 0.3 s), then the main line, route or structure (to about 1.6 s), then the highlight exactly on the punchline word (to about 2.4 s) with one sound cue, then hold 0.8–1.2 s so the eye takes it in. Never everything at once.
- The camera moves only to reveal scale or change the viewer's relation to the object; otherwise hold.
- Time scenes to the voiceover: generate or record the voice first, get word timings (whisper when the preflight found it, otherwise the SRT built for the pack), and cut picture to them.

## Text and numbers

- Generated video invents letters. Generate the physical scene without text, then add every number, label and caption in editing; the model renders text only for words that belong to the scene itself, spelled exactly as its skill requires, and checked on frames (ffmpeg `drawtext`, or PNG overlays when `drawtext` is missing). Exact spelling is then guaranteed and the scene can be reused across languages.
- **Vertical safe zone** (1080×1920): keep text inside x 72–1008 and y 140–1700; the bottom ~220 px belongs to the platform's buttons and caption.
- **Text check before delivery**: on extracted frames at each beat, every label sits at least ~14 px inside the frame, no two labels overlap, no frame is blank or frozen. Fix positions, re-check, at most 3 passes, then name what still fails.

## Sound

- One short cue per visual event, on the exact frame: paper or whoosh for an entrance, a marker sound for a highlight, a pop or chime for a number, a stamp or low drop for a verdict, keystrokes for typing, a riser before a reveal.
- One music bed under the whole piece, lowered by about 9 dB whenever the voice speaks; final loudness per [production-publishing.md](production-publishing.md).

## Covers and thumbnails

- Pick a real moment from the cut first, then the words. Record what in the video supports each promise; no invented price, duration or result.
- Write five short hooks of different kinds: a concrete outcome, a visual mystery, a surprising contrast, an exact number if supported, an action. Don't repeat the title.
- Make three genuinely different visual ideas (different moments or shots, not one frame recolored). Keep text in editing, never baked into a generated image.
- Check each at about 168 px wide, the size it appears in a feed: subject readable, words legible, nothing cut, the lower right free of platform badges. To test a headline, change only the words.
