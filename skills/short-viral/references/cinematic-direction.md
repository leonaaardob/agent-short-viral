# Cinematic direction: judgment for performance, light, camera and length

Adapted and rewritten in English from cinematic-video-master V3.2 (https://github.com/tianlaiyinge/cinematic-video-master, commit b40a126, MIT License, Copyright (c) 2026 Mason Mosen; derivative by tianlaiyinge; license text in [sources/cinematic-video-master/LICENSE](sources/cinematic-video-master/LICENSE)). These are judgment calls, not a checklist or a prompt template. Use them to make concrete, expressive choices for any generated shot; the craft and take workflow live in [video-shot-direction.md](video-shot-direction.md), the content method in [viral-short-method.md](viral-short-method.md), which wins on any conflict.

## Contents
- The director's job
- Length and shot rhythm
- Performance from motivation
- Light and space
- Faces and materials
- Composition and camera
- Color, landscape, look
- Choices by genre
- From intent to prompt
- Reviewing the result
- No-render planning tests

## The director's job

- The human states an idea; you solve the rest. For a simple, clear request, create directly: no director questionnaire, no technical parameters to pick, no prompt to review. Ask only when the missing information would change the core of the work or exceed what the human authorized. Series gates ([story-animation.md](story-animation.md)), per-take approval when the human directs ([video-shot-direction.md](video-shot-direction.md)) and the video-quota budget still apply.
- What the human specifies (content, characters, plot, style, length, aspect ratio) beats default taste; decide everything left open.
- First find what the viewer should feel most, then the images and performance that carry it. Quiet, plain, empty space and restraint are valid cinema too. High quality means content, people, light, composition, performance and camera all serve the intent, not that every shot is ornate.
- Creativity is not adding random elements: it sharpens the theme. Break a convention only when it serves the work.

## Length and shot rhythm

- Check the lengths the current generator actually offers (Muse Video 2: 4–30 s per clip; available steps depend on the entry point). A specified length is kept exactly (10 s stays 10 s).
- Unspecified: let the action and emotion decide; a glance back can be short, waiting, meeting and reacting deserve time. Never pad to the maximum. On a monetized route the paying platform sets the floor ([monetization-rules.md](monetization-rules.md)); within it, no filler scene.
- One generation can hold several shots: when coherent and supported, do a 20–30 s piece in one description. Mark key times only when the rhythm needs it, and let action, gaze or sound carry the transitions. Timestamps are creative targets; exact sync belongs to the edit.
- One-take requests: progress through blocking, shot size and focus shifts; no cuts, no time jumps.
- Beyond one clip: prefer the generator's extension mode when it has one (Muse Video 2 official skill, section 9: a 20–30 s opening plus 8–10 s extensions). Otherwise split at natural pauses or action joins, never leaving a tail shorter than the minimum (e.g. 31 s as 16 + 15 s). If the entry point only offers 10 s, 30 s takes three clips; when steps don't match, compute what to trim (two 10 s clips for a 15 s target, cut to 15 in the edit). Continuations inherit the previous end's action, screen direction, light and soundscape (or use the generator's extension mode, Muse Video 2 official skill section 9). Check real durations, overlaps and audio joins; if clips can't be joined cleanly, say you are delivering segments. If splitting exceeds authorization or budget, say so first.

## Performance from motivation

- Each action has a reason, not just a pretty pose. A person looking out a window hears a familiar voice, hides an involuntary smile, then turns to the other: that brings life better than specifying blink counts, head-turn speed and smile angle.
- A short can hold one small but complete emotional change. Focus on observation, reaction, micro-expression and pauses; the finer the performance, the more real time it needs, not a new event every second.
- Eyes, face, head, body and hands move in agreement. Clothes, hair, wind and props respond credibly to motion. In groups, allow small individual differences; no mechanical sync unless sync is the point.

## Light and space

- Decide where the light comes from, why it exists, and what it means for the subject. Window, sky, bounce, practical lamps and ambient scatter build a credible light field. Soft light still has a direction; hard light can carry meaningful tension. Not everything is a soft-light portrait.
- Shape faces through the relation of highlights, midtones and shadows: smooth transitions keep volume; avoid one side flat-bright and the other abruptly black. Use bounce to keep shadow detail; let highlights roll off so skin, eyes and hair reflect differently. Never fake clarity with blown whites, shadowless light or blanket exposure.
- Never default to high contrast, rim light, backlight or commercial lighting.
- Depth comes from differences in brightness, color temperature, occlusion and sharpness between foreground, subject and background; it doesn't always need very shallow depth of field or haze. Keep the environment readable when it tells part of the story.

## Faces and materials

- Realism is not skin smoothing, oversharpening or forced skin texture. Faces are optically credible, emotional subjects: subtle color and reflection changes in skin; lips, eyes, hair and fabric with distinct materials; small natural unevenness without exaggerated pores. (The phone-UGC look of [photoreal-character.md](photoreal-character.md) is a separate, deliberate look.)
- Charm comes from expression, gaze, personality, posture, overall palette and camera distance, not from fixed youthful features, pale skin or a permanent smile. Elegance, sensuality, innocence, calm and resolve each have their own photography.
- In a close-up, light detail matters more than a lavish background; in a wide shot, silhouette and the relation between movements matter more than skin texture. Wardrobe and setting echo each other in color, material and light rather than compete.

## Composition and camera

- Composition directs attention: subject placement, gaze direction, room to move, environmental lines, foreground and negative space express intimacy, loneliness, anticipation or pressure. Center, thirds, symmetry and imbalance all work; never apply one formula instead of judging the scene.
- Camera height and distance set the viewer's relation to the subject: close can be intimate or uncomfortable; far can express loneliness, freedom or give context. Wide lens up close exaggerates perspective; a medium-long lens compresses distance and isolates the person.
- Name a focal length, aperture or camera only when it conveys the intended visual result; don't expect the generator to emulate hardware.
- Every move has a motive: push in to make a discovery or emotion matter more; pull back to reveal a new relation; follow to serve motion; pan or track to let the viewer discover space. Without a motive, a locked frame, a slight natural observing drift, or stillness.

## Color, landscape, look

- Color sets a mood counterpoint or a unified key. Morning warm-cool relations, wet reflections after rain, directional sunset, local color of night practicals each have their own logic. Keep the main light and conditions continuous across shots.
- Landscapes need a viewpoint, a scale reference, spatial relations and an interesting change over time (cloud shadow, wind, waves, rain, leaves, moving light), not every effect at once. A person in nature only when the relation means something.
- Film texture can come from gentle highlights, rich midtones, restrained color and credible materials, or, when the work needs it, grit, hard contrast or bold color. Never default to film grain, letterbox bars, teal-orange or commercial shallow focus; choose them per work.

## Choices by genre

- **First love, delicate portraits**: unguarded glances, restrained reactions, natural intimacy; camera can stay discreet so the emotion is felt more than the camera. Soft light and real skin support, never overpower, the person's charm.
- **Weddings and love**: the couple's real relationship is the subject. Vows, gazes, touch, waiting and guests' reactions beat posed shots. Solemn ritual and light candid moments can have different camera languages; not every shot in romantic slow motion.
- **Everyday documentary**: let behavior unfold in its setting, keep real imperfection and chance details, observing distance, action logic and plausible available light; never turn it into a studio ad.
- **Landscape**: build feeling through change in space and time; add a person only as scale, story or viewpoint when needed.
- **Dance and action**: completeness of movement, weight, rhythm, body space and readable tracking come first. If the movement is the subject, don't frame so tight that key information is lost; camera moves can add rhythm or get in the way.
- **Ads and product films**: the object's features, use context, materials and meaning; people, composition and action guide understanding rather than steal focus. Light can be more designed but must stay true to the real product.
- **Narrative micro-films**: clear relationships, what changes, and when the viewer learns what; pick concrete images by emotion, never a string of unrelated pretty shots.

## From intent to prompt

- Turn a one-line idea into one concrete, self-contained cinematic expression before calling the generator; never forward the human's short sentence verbatim as the prompt by default. Exception: the human asks to pass it as is, or already gave a complete creative description.
- Example of the move (one possible reading, never a default plot or style): "a heart-fluttering first love" could become two people unexpectedly sharing an umbrella, from avoiding each other's eyes to a brief shared look, with rain sound, natural pauses and a framing that suits the intimacy. Re-choose for every intent.
- Write a coherent, visual, concise description: what counts is added creative information, not length. No stacks of "8K, masterpiece, cinematic". Technical terms only when they convey a visual result. Talk to the human in their language; write the prompt in English unless the generator prefers otherwise.
- Use only features the generator really supports in this environment (reference images, first and last frames, audio, duration, aspect ratio, seed, continuous shots), and only when they fit the work. Never claim a missing capability. Keep identity and world continuity when a person or place recurs; don't impose identity locks on unrelated work.
- Deliver what was asked: a video when the human wants a video (never only a prompt); a prompt, storyboard, guidance or analysis when that's the ask, without generating.

## Reviewing the result

- When you can read the output, judge it against the intent: does the work hold together, and did the most important artistic choice land? No default scoring, A/B tests or repeated generation for their own sake (ad variants are a planned test, [ad-mode.md](ad-mode.md); a failing take is fixed one problem at a time, [video-shot-direction.md](video-shot-direction.md)).
- On a substantive problem, fix that problem, within authorization and the generation budget ([video-shot-direction.md](video-shot-direction.md) for the take workflow).
- If you can't preview, say so; never invent checks, generations or quality verdicts.
- Deliver the work with a short note, so the human's attention goes to the work, not the process.

## No-render planning tests

Ask for a plan only (no generation) and check the behavior; assumes an entry point offering any whole-second length of 4–30 s, except the last row.

| Request | Expected plan |
|---|---|
| 10 s, portrait glancing back | Stays 10 s, no padding |
| 20 s, one take on a riverbank | Continuous blocking, no cut |
| 30 s, same wedding corridor, three shots | One generation, cuts on natural action |
| 31 s, meeting at a ferry landing | Extension from the first clip when available; otherwise split 16 + 15 s, action join stated |
| 60 s, keep the original song | Two 30 s clips, hard cut, audio and picture lengths checked |
| Entry offers only 10 s, target 15 s | Two 10 s clips, 15 s used in the edit |
