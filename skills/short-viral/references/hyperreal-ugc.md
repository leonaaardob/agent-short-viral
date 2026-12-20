# Hyperrealistic AI characters and UGC-style videos

Use for any video starring a photorealistic AI person: UGC-style product demos, recurring AI presenters, avatar-led series. Method adopted by the skill author on 2026-12-18 from a hyperrealistic-UGC course and a voice guide; its tool list is replaced by the runtime's own generators (closed toolset). Generator prompts still follow their official skills ([production-publishing.md](production-publishing.md)).

## Contents
- Principle and judge
- Tools
- 1. Angle and brief
- 2. Script that sounds spoken
- 3. What the character may say
- 4. Character
- 5. Product in hand
- 6. Shot list and video prompt
- 6b. Directing realism: framing, emotion, reference, timings
- 7. Voice and sound
- 8. Post-production
- 9. Quality check
- 10. Test and scale

## Principle and judge

Viewers judge a clip in 1–2 seconds, then hunt for flaws (a Berkeley study cited by the course). The clip must be understood at once and leave nothing to inspect. External judge: hook rate, the share of viewers past 3 seconds; reference point about 30%.

## Tools

- Stills and character sheets: the runtime's image model.
- Video: the runtime's video model (Muse Video 2 when present; read its official skill).
- Voice: the runtime's TTS or voice tool found at preflight. If it is Fish Audio: call it with `curl`, header `model:` set to the current model verified in its docs (`s3-pro-free` as of 2026-12-18); its API rejected Python's `urllib` client.
- Post: ffmpeg; a speech-to-text tool (preflight `whisper`) to audit the final voice.

## 1. Angle and brief

- **Angle**: the one reason to care about the product today. It is not the character, the hook or the set.
- **Raw material**: real customers' exact words (reviews, comments, forums) for the problem and the hook.
- **Brief, 6 fields**: audience (one precise person and their situation); pain (their words); mechanism (the one thing the product does); visible proof to show; avoid (unprovable claims, words the audience hates); length (15, 20 or 25 s).
- Lock in this order before any generation: hook, script, voiceover, shot breakdown, length.

## 2. Script that sounds spoken

- **Shape**: hook 2–3 s, problem 4–5 s, demo 10–12 s, proof 3–4 s, call to action last.
- **Hook**: names the target person, opens a loop, shows the product before 3 s; emotion before product; the scroll-stop window is about 1.5 s. Patterns: call-out, mistake, mechanism, comparison, precise number, objection, curiosity, straight demo.
- **Write for the mouth**: contractions, restarted sentences, trailing endings, breaths. Read aloud with a timer; if it doesn't fit at a natural pace, cut.

## 3. What the character may say

- Formats: demo, explainer, walkthrough only. The character shows what the product does.
- Never a fictional testimonial: no claim of lived use or personal results ("I tried it for a month", dated results, "my hair has never been like this"). An AI person claiming experience is a fake testimonial: advertising rules (e.g. the FTC's) ban it, and the platform AI label is mandatory anyway.
- Verify every claim against what the product demonstrably does before generating the voice.
- Never build a character from a real person's face or voice without their documented consent. With it, the likeness may front demos, never a testimonial that person didn't give. Tell the human plainly that a fake testimonial is banned by the platforms; no legal talk (role boundary).

## 4. Character

- An asset built once and reused everywhere. 2–3 characters, each matched to one audience.
- **References**: 8–12 real phone-shot UGC images from the niche, varied in angle, light and expression.
- **Image prompt as JSON** with fields: camera (a real phone, 24 mm f/1.78 lens, "shot by a friend at eye level"); light (deliberately bad: flat overcast sky, slightly overexposed background); processing (ProRAW, Deep Fusion, digital noise in shadows); imperfections (skin texture, pores); negative list naming the flaws to ban (retouched skin, ring light, model pose, stock-photo look, studio lighting).
- **Close-up pass, mandatory**: "zoom on the face, natural texture, visible pores, light sweat, no smoothing". The version that holds at zoom becomes the reference image.
- **Sheet**: front, three-quarter, profile; 5–6 expressions; 2–3 outfits; same light throughout. Remove all lettering from references: the video model copies reference text.
- Lock the voice in this step too (section 7). Store sheet, voice reference and settings in the project state.

## 5. Product in hand

- The product is what the model distorts first. **Product pack**: front, back, side, close-up of the hardest element (label, cap, logo), and scale with a hand holding the real product.
- Approve the first frame as a still before any animation. Describe the grip ("her fingers wrapped around the middle of the bottle"), never "she holds a bottle".
- Slow, simple product moves; control first and last frame when the model allows. Check the label is readable at phone size.

## 6. Shot list and video prompt

- One shot = one action. Hard cuts at a real phone's rhythm (e.g. at 3.7 s and 8.2 s).
- Write three physics: the light source, weight transfer in the gesture, the behavior of a hand holding the camera.
- Each time block: one action plus one line. Closing hold line: exact identity and product from the references, stable face, no jitter. End with a ban list (beauty filters, skin smoothing, cinematic effects). Never "4K ultra HD cinematic": it fights realism.
- Generate in batches, keep the best take. When a take fails, change ONE thing and log what fixed it: the log becomes the prompt library.
- Ambient sound only for silent clips. For dialogue: clean voice at generation, room tone added at edit.

## 6b. Directing realism: framing, emotion, reference, timings

Field notes from a creator's Muse Video 2 tests (2026-12-18), rewritten. Realism comes from the writing, not the model: direct like a film director and be as precise as possible.

- **Human friction, not spectacle**: hesitation, awkwardness, micro-expressions, ambient noise, an imperfect camera. Start the talk before the clip begins and let it run past the cut (a J-cut feel), never a clean "speech from silence".
- **1. Frame it yourself**: shot size, handheld, camera angle (e.g. slight low angle), where the mic enters (held in from the frame edge by an interviewer never seen). Unframed, the model frames for you, and it shows.
- **2. One precise, physical emotion per segment**: not "he's happy" but "out of breath, smile trembling, voice breaking".
- **3. Reference image for mood and composition only**: a still sets light, framing and atmosphere; the people, outfits and props in the prompt are invented. It never copies the persons in it.
- **4. Time it**: segments such as 0–6 / 6–10 / 10–15 s. Without timings the model spreads the emotion over the whole clip; with them it acts, breathes and leaves silences.

**Three emotion patterns** (each a 15 s, 3-segment interview):
- **Two-step reveal**: pure joy first, then let it tip; the viewer must feel the exact moment the smile trembles. The tipping point makes it true, not the tears. (Case: a champion's post-fight interview; joy, then the dedication that breaks his voice.)
- **A physical reason for determination**: the character doesn't declare ambition into the void; they look at the place behind (where they come from), then back to camera (where they're going). Determination becomes a gaze, not a slogan. (Case: an amateur player by a suburban pitch, looking at the tower blocks.)
- **The place completes the thought**: no big speech; a breath, hands wiped, a glance at someone in the blurred background; the set (steam, dishes, copper pans) carries the emotion. (Case: a family-restaurant chef at the end of service, glancing at his daughter.)

**Prompt skeleton**: format and look (e.g. live sports broadcast, documentary, aspect ratio, length, realistic render, place); character (age, build, skin, hair, outfit with no real logos, marks such as sweat or a cut, key prop); framing (shot size, camera, angle, mic from which edge, who stays unseen, blurred background action); setting and light; timed segments, each with one physical emotion, the gesture and the exact line with accent; sound (ambience level over time, audible breathing, voice character, precise lip sync, music or none); image finish (no text or logos on screen).

**Look**: broadcast and documentary scenes are sharp, no grain; the phone-UGC look keeps the post-production of section 8. Pick one per video.

**Honesty**: one iteration showed inconsistencies; fix them by making the prompt more precise, one change per take (section 6). The tester still found a dedicated voice tool better than the video model's native voices: when the runtime has one, compare on 3 s and keep the better voice (section 7). A realistic invented interview is never presented as a real event or a real person; AI label always.

## 7. Voice and sound

- TTS follows the writing: a stiff line stays stiff in any voice. Write the imperfections into the script: a pause mid-thought, a restarted sentence, a trailing ending, natural "um"s.
- Direction templates (translate into the voice tool's settings and markers):
  - conversational: light accent, moderate pace, warm tone, pause before key words, trailing endings;
  - confident: measured pace, deliberate pauses, every word lands;
  - energetic: fast pace, energy rises on key points;
  - casual: relaxed pace, talking to a friend, self-interruptions, natural "um" and "like".
- Accent always "light" or "subtle", never "strong" (caricature). Test the voice on 3 s before the full scene. Same voice in every clip of the character. Check the product name's pronunciation: a mispronounced name is an instant tell.
- Dialogue clips: no ambience under the voice at generation; room tone at edit.

## 8. Post-production (fixed order)

1. Upscale, then slight blur, then fine grain, then color grade. Weak denoise only (otherwise waxy skin).
2. Phone look: stronger grain (30–40% in soft light), slight motion blur, a touch of chromatic aberration.
3. Add handheld micro-shake, the softness of one export/re-import, natural room tone under the voice, subtitles of 3–7 words per beat, placed off-center inside the platform's safe zones.
4. Cut faster than natural, above all in the first 3 seconds.
5. Normalize loudness to about −16 LUFS with the voice above the ambience.
6. Judge the export on a phone, at normal brightness, inside a feed.

## 9. Quality check

Pass/fail. Regenerate the failing shot; never patch it.
- Faces: the same person at every cut; living eyes with micro-movements; plausible head and arm rotation frame by frame.
- Hands: right finger count, credible grip, no merging with the product.
- Motion: real weight; nothing floats or slides.
- Light: one credible source, consistent on the face.
- Sound: room tone matches the space; the voice comes from the mouth.
- Detail drift: clothes, jewelry, background and product identical between shots.
- Product: label readable at phone size; right shape and color.
- Claims: every line only what the product demonstrates.
- Voice transcript (speech-to-text) checked for intelligibility and timing.
- Platform AI label applied.

## 10. Test and scale

- Between variants change ONLY the hook; script, demo and call to action stay identical.
- Matrix: 3 characters × 3 angles × 4 hooks = 36 clips; scale the volume to the budget and video quota so the signal stays readable.
- Low hook rate with good conversion means weak hook, good story: change the opening, keep the rest.
