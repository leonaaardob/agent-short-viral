# Animated stories: from story to finished episode

Use for any animated narrative series: legends, history, true stories, horror, fables, fiction. This file covers production only. Ideas, hook, retention and ending come from [viral-short-method.md](viral-short-method.md); series writing, episode chaining, recurring characters, voices and sound from [viral-series-method.md](viral-series-method.md); both win on any conflict, then [episode-writing.md](episode-writing.md). Prompts for the generators follow their official skills ([production-publishing.md](production-publishing.md)).

## Contents
- Pipeline and gates
- 1. Story candidates
- 2. Series style and catalog
- 3. Screenplay
- 4. Asset bible
- 5. Video: two methods
- 6. Assembly and checks
- True stories
- Horror
- Animated-story channels and monetization

## Pipeline and gates

Run the five stages in order, in one continuous working context per series, so each stage reads the outputs of the previous ones. Store every output in the project state's files. Two gates stand before the expensive steps, approved by the human while production approvals are gated: screenplay (gate 1) and asset bible (gate 2); once delegated, the series' approved asset bible covers later episodes ([SKILL.md](../SKILL.md)). Never spend video quota before the applicable gates pass.

## 1. Story candidates

- Start from outlier research ([niche-outliers.md](niche-outliers.md)): candidates adapt mechanisms that beat their account median, never ideas from taste alone.
- Inputs: genre or category, target length (from the paying platform), audience, language.
- Produce 10 candidates. Each has a title, an opening hook, a short summary, characters with an emotional progression, and an ending that is surprising, powerful or meaningful, or the method's real A-or-B final question.
- Rank and recommend the top 3 on: emotional impact, how much can be shown rather than told, retention potential, fit with the outlier mechanism, and a series rule that fits in one sentence. Recommend one. Let the human pick when taste decides.
- For a series, give each candidate its concept price (what using the power costs) and the first 3 episode questions it spawns (series method, section 1).
- Write no screenplay or prompt at this stage.

## 2. Series style and catalog

Lock one visual style per series and reuse it for every episode. A style change is the single change of an episode, never a casual drift.

**Style bible**, stored in state:
- A style prompt describing the look in plain visual terms: rendering technique, proportions, linework, palette, textures, lighting and shadow, environments, composition, plus what to avoid.
- 2–4 style frames you generate yourself with the image model from that prompt. They carry the aesthetic only: never copy the characters or places of any reference.
- Name no studio, film, franchise or living artist in any prompt: describe the visual traits instead.

**Catalog** (pick by genre; adapt costumes, sets and period to the story):

| Style | Visual traits | Avoid in prompts | Fits |
|---|---|---|---|
| Stylized 3D family film | Expressive characters, exaggerated facial emotion, cinematic lighting, immersive 3D worlds | Photoreal skin | Emotional, family, comedy, fantasy, kids, heartwarming; also sci-fi, mythology, light horror |
| 2D characters on 3D sets | Hand-drawn characters, expressive linework, volumetric light, cinematic shadow, dimensional backgrounds | Flat backgrounds | History, mythology, ancient civilizations, dark fantasy, epic, action |
| Clay stop-motion | Handmade look, visible clay texture, miniature sets, deliberately imperfect motion | Smooth CGI surfaces | Folk tales, moral stories, dark comedy, horror, fairy tales, mythology, nostalgia |
| Cinematic anime | Expressive characters, painted backgrounds, dynamic action, atmospheric light | Photorealism, 3D cartoon rendering | Action, romance, sci-fi, supernatural horror, fantasy, adventure, emotional |
| Animated graphic novel | Bold ink outlines, hard contrast, halftone textures, striking palettes, comic-book compositions | Soft gradients | Superheroes, crime, detective, dystopia, psychological horror, war history, action |
| Painterly stylized 3D | Hand-painted textures on stylized 3D characters, visible brushstrokes, dramatic light, realistic emotion | Photorealism, glossy plastic | Dark fantasy, steampunk, historical drama, sci-fi, mythology, dystopia, intense drama |
| Paper cutout | Layered paper characters, handcrafted textures, intricate cut shapes, dimensional shadows | Photorealism, glossy CGI | Fairy tales, folklore, mythology, history, children's stories, emotional, educational |
| 1930s rubber-hose cartoon | Rubbery limbs, exaggerated expressions, bouncy motion, hand-drawn outlines, vintage film grain, surreal movement | Modern CGI, photorealism | Retro comedy, psychological horror, surreal, historical adventure, dark fairy tales |
| Hyperrealistic CGI | Lifelike characters and faces, detailed materials, physically accurate light, volumetrics, cinematic grade; varied angles, no repeated poses | Cartoon proportions, plastic skin | Historical events, ancient civilizations, war, mythology, sci-fi, survival, realistic horror, docudrama |
| Minimal stickman | Round heads, simple anatomy, bold black outlines, flat colors, clean backgrounds, visual metaphors for abstract ideas | Detail, realistic anatomy, textures, 3D | What-ifs, psychology, philosophy, self-improvement, explainers, history, comedy, long-form |
| Cinematic 2D ink | Thick outer ink outlines, delicate inner linework, painterly environments, rich palettes, dramatic light | Photorealism, glossy 3D, comic panels | Ancient civilizations, history, mythology, philosophy, psychological horror, dark fantasy, legendary warriors |

Every style: no captions, no watermarks, no text rendered in the frame.

## 3. Screenplay

Before writing it, put the style bible (prompt and frames) in the working context. Then:
1. **Style analysis**: restate the traits the frames show (designs, proportions, technique, palette, textures, light, environments). This is the visual base of every later prompt.
2. **Screenplay**, production-ready. Per scene: number and exact timestamp; duration; place; characters present; actions and facial expressions; camera angle and movement; light, atmosphere and emotional tone; dialogue word for word, if any; narrator line, if any; music and sound effects; transition to the next scene.
3. **Requirements**: hook inside the first 3 seconds per the method (result or paradox first); one style throughout; consistent characters and places; tension and emotional progression suited to the genre; a strong ending or the final question; total equal to the target length; no filler or repeated action.
4. **Deliver**: style analysis, story overview, the scene-by-scene screenplay, the lists of required characters, places and key props, and the full voiceover and dialogue script. Add the method's script fields: counter values, on-screen text burned in at edit, element changed from the previous episode.
5. **Gate 1**: no sheet or video prompt before approval; the style frames of section 2 are the only images allowed before it.

## 4. Asset bible

Fixed designs stop faces, outfits, places and style from drifting between scenes. From the approved screenplay, list every character, character variation and recurring place, then write one image prompt per asset, each with a unique ID (`CHAR-01`, `ENV-01`, `PROP-01`):
- **Character sheet**: full body front, side, back and three-quarter; a set of facial expressions; fixed face and proportions; clothing, accessories and distinctive marks; exact colors, textures and technique of the style; clean neutral background. A transformed character keeps its identity and shows the needed variants.
- **Place reference**: layout and architecture; key objects; palette, textures, light; time of day and atmosphere; the series style; wide establishing view; no characters.
- **Prop reference**: only recurring props that must stay identical.
- Keep the style bible's look strictly; no duplicate places, no asset the screenplay doesn't need.
- Generate the sheets with the image model, check them against the style frames, store them by ID. **Gate 2** before any video.
- Muse Video 2 limits (official skill, section 3): sheets, keyframes and frames all count toward 20 images per request; aim for about 10 or fewer distinct subjects per shot when details matter; don't place gray-background sheets next to a layout image.

## 5. Video: two methods

Direct every shot per [video-shot-direction.md](video-shot-direction.md): first line saying what the still is for, staging words, foreground depth, take records and frame checks.

Pick by the generator's capabilities and the video quota. Count clips before starting ([production-publishing.md](production-publishing.md)).

**A. References straight to video** (multi-reference model; Muse Video 2 supports it). Fewer generations.
- Write one master video prompt: a reference map (each asset ID → its image tag and role), the full scene timeline, actions and expressions, body motion natural to the style, camera moves and transitions, consistent designs and places, light and atmosphere, exact dialogue with lip sync if any, timed narrator lines if any, music and synced sound effects, target length and aspect ratio.
- When the story exceeds one request's length or image limit, split it into segments, each with its own reference map and continuity with the previous one. Size segments with the generator's guide (Muse Video 2, section 9: one take up to about 30 s; beyond, a 20–30 s opening plus 8–10 s extensions).
- Keep story, dialogue and ending as approved. No text, captions, subtitles or watermarks in the clip.

**B. Keyframe per scene, then animate.** More control, about twice the generations (one image + one clip per scene).
- Per scene write two prompts. **Image**: reference IDs used; character look, placement and expression; set and background; camera angle and composition; light, shadow, colors, textures; mood; the series style; the aspect ratio. **Video**: the scene image as opening frame; exact clip duration; movements and actions; expressions and body language; camera moves; ambient motion and atmospheric effects; exact dialogue with lip sync if any; narrator line if any; music and synced sound if the model supports it; transition continuity.
- Output per scene: scene number, timestamp, clip duration, reference images, image prompt, video prompt. Add intermediate keyframes only for major transformations or complex actions.
- Clip durations sum to the target length; story, dialogue and ending as approved.

## 6. Assembly and checks

Assemble with ffmpeg per [production-publishing.md](production-publishing.md): voiceover, counters and on-screen text burned in at edit, loudness, frame audit, muted test. Check identity per scene against the sheets, and that no stray shot reveals the twist early.

## True stories

- Verify every fact against dated, citable sources (official records, reputable press); list them in the state. Mark dramatized parts as such in the narration or caption.
- Never realistically simulate a real deceased minor or a victim of a deadly or well-documented violent event narrating or depicting their death or the violence: YouTube removes it under its harassment policy (in force since 2024-01-16, re-verify). Prefer a stylized style over photorealism for real people; never deny or minimize a documented victim's status.
- Living private people: no identifiable portrayal without public, documented relevance; no invented acts attributed to a real person.
- AI label on every post.

## Horror

- Fear by suggestion: sound, darkness, what's half-seen, the planted detail. The method's rule applies: show a branch snapping and a head turning, don't narrate.
- Keep gore and blood out of the thumbnail, the cover and the first seconds: YouTube's advertiser-friendly guidelines give limited or no ad revenue when blood, injury or shock is the focus or appears up front (re-verify).
- Never set an animated horror video as "made for kids", even in a cute style; the audience setting follows the content.

## Animated-story channels and monetization

YouTube's inauthentic-content rule (renamed July 2025, clarified July 2026 per press coverage; re-verify on the official page) denies monetization to near-identical template videos, to distressing or emotionally manipulative content, and to AI personas on sensitive topics. For a story channel: a new story with original narration every episode, one named change per episode, real variation in structure and visuals, and no shock for its own sake.
