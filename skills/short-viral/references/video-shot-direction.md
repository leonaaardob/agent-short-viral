# Directing generated shots: image first, prompt for motion, one take at a time

Applies to every generated route (animated story, hyperreal person, UGC ad, cinematic insert). Rewritten from a two-director team's process for a 65-second photorealistic film made in one day with Muse Video 2 (2026-12-20; 70 takes sent, 69 returned, 16 new shots kept; takes returned in 31–49 s). The generator's official skill still governs syntax ([production-publishing.md](production-publishing.md)); this file adds directing craft and the take workflow. Artistic judgment (performance, light, composition, length) is in [cinematic-direction.md](cinematic-direction.md).

## Contents
- Image first
- First line: what the image is for
- Prompt parts, in order
- Time and slow motion
- Staging words that keep people and props straight
- Performance, depth, tone
- Fixing: name the fake thing
- Take workflow (before, during, after)
- What goes wrong

## Image first

- The still carries faces, clothes, place, light and lens; the prompt carries movement.
- Make the still in the same aspect ratio as the video (9:16 for shorts).
- The model remembers nothing between takes: to keep a character identical across shots, start every shot from a still that already has the right face and clothes.
- Look at the still before reading the prompt: which hand holds what, who stands on which side, what is already in the background. If prompt and still disagree, fix it before sending.

## First line: what the image is for

The opening sentence decides how closely the clip sticks to the still (64 of 69 checked takes opened on the image; the 5 others had asked for a different opening). Pick exactly one:
- **Open on the still**: "@Image1 is the exact opening frame: identities, wardrobe, lens, lighting and blocking. Start in exactly this composition and keep it."
- **Open on the still with one change**: "Keep the original composition except [the change]." The change is present from the first frame.
- **Look only, new camera**: "Use @Image1 as a visual reference only", then describe the new camera position; the new angle holds from the first frame.

Never combine "exactly this composition" with a new element: the clip opens on the original and the new element arrives later. If it must be there at frame one, use the second wording.

## Prompt parts, in order

Leave out what the shot doesn't need:
1. REFERENCE: what the still is for (above).
2. TIME: how much real time the clip covers (below).
3. SCENE: what happens, in one or two sentences.
4. LIGHT AND COLOR: what to keep from the still.
5. CAMERA: lens, position, and how far it moves, in inches; where focus stays locked.
6. PERFORMANCE: what each person feels and which part of the face or body shows it.
7. ACTION: the one thing that happens.
8. FOREGROUND: what passes between lens and subject, and how close.
9. BACKGROUND: what stays the same behind, and what it does.
10. FULL TAKE: the whole shot again in two or three sentences, as one unbroken take with its time range.
11. RESTRICTIONS: what must not happen (see Fixing).
12. LAST LINE: the image look and the frame shape (e.g. photorealistic, anamorphic optics, halation, fine 35 mm grain, aspect ratio), only the look chosen for this piece: grain, bars or a grade are choices, never defaults ([cinematic-direction.md](cinematic-direction.md)).

Write it like the camera crew would: lens (e.g. vintage 100 mm anamorphic), camera travel ("only a few inches"), focus ("locked on the bouquet"), film texture last.

## Time and slow motion

- Tell the model how much real time the clip covers. Real seconds = clip seconds × 24 ÷ capture fps: a 6 s clip at 24 fps shot "at 1,000 fps" covers 0.144 s. Put that number in the prompt and add that everything obeys the same time scale, and "one single fragment of one action, never finish a step".
- Almost nothing completes in 0.144 s: pick one small piece of one action (a hand tightens, a head starts to turn, a petal drops an inch).
- Write distances in inches ("descends only a few inches", "advances six to eight inches", "each petal falls an inch or two").
- Say everything keeps moving: "Nothing is frozen. Nothing moves at normal speed."
- The model treats this as a strong hint, not exact math (a dog still licked its lips): write for the short time, then check the frames.
- An action that needs a wind-up gets exactly one speed change: start faster, drop to slow motion just before impact, hold it to the last frame, and rule out any other speed change.

## Staging words that keep people and props straight

- SCREEN LEFT / SCREEN RIGHT for directions in the frame.
- Which hand, anatomically ("his LEFT fist", "holds her LEFT hand with his RIGHT hand").
- Who leads and who follows.
- Count props: "exactly ONE cake and ONE cake table" removed a duplicated cake.
- Direction of forces ("pulled horizontally, never upward") when the model could pick the wrong axis.

## Performance, depth, tone

- **Ask for less acting**: expressions "restrained and deeply human"; rule out screaming and exaggerated struggling. Restraint reads as real.
- **Put something between lens and subject**: a FOREGROUND layer (petals, droplets, hands) passing very close to the lens, defocused, moving only inches, gives the frame depth.
- **Play comedy straight**: shoot the absurd subject like a luxury portrait ("focus on his face, tongue and eyes"), add "Play everything completely straight" and "No cartoon behavior".
- **End frame**: for a cut, describe the exact last frame ("the first unmistakable sign they are being pulled apart; end here, before it completes").

## Fixing: name the fake thing

- When a take looks fake, name the fake result in the next prompt. Positive description first, restrictions second.
- Write the action you want, not a bigger version of the setting: "bigger waves" gives bigger waves; "surfing down the face of the wave, cushion tilted, advancing six to eight inches" plus "No passive floating. No stationary cushion. No purely vertical bobbing." gave surfing.
- Keep the same still and settings; change the prompt. Fix the biggest problem first, one problem per revision; if a prompt asks for too much action, cut it to one beat.
- Keep every version: the newest isn't always the best (5 of the 16 kept shots went back to an earlier version).

## Take workflow (before, during, after)

**Roles.** When the human directs (they supply the still and prompt), each take needs a yes for that exact version; a yes for v2 doesn't cover v3, and one yes is one job. Run their prompt as written; if you change a word, say which and why. State a concern once, in a sentence or two, then let them decide. Otherwise production approvals decide ([SKILL.md](../SKILL.md), Autonomy).

**Fixed settings.** Same model, length, aspect ratio and input count across a shot's versions, so a difference can be traced to the still or the prompt.

**Before sending** (no generation):
- the still is the one just approved, right way up;
- the prompt is complete and not pasted twice;
- prompt and still agree on hands, sides and props;
- the first line matches what the still is for;
- one main action;
- the take has its own name and version number.
Then report what is set up, the biggest concern, and ask for the yes when required.

**Sending.** Save the job ID the moment it returns. If the connection drops, recover the saved job; never resend (it can be billed and counted against the quota twice).

**Records.** One folder per take: still, exact prompt, job ID, video. Never overwrite a version.

**Checking.** First the file (duration, frame count, resolution). Then the picture: if you can't play video, extract frames at 0, 2, 4 and 6 s (or evenly spaced) and view them side by side. Check: first frame as asked; extra people, hands or props; faces changed; which hand holds what; whether anything moved at all. Every take returns its own sound track: listen or transcribe it before using it, and say plainly what you could not check. Never trust a file check alone: on the source film the agent kept predicting clips would open on the still, and the frames proved it wrong.

## What goes wrong

- Props the prompt never asked for.
- Prompt and still disagreeing on hands or sides.
- More action than the stated time allows, so the shot plays faster than asked.
- Literal reading ("bigger waves").
- The newest version not being the best.
- Your own predictions being wrong: look at the frames.
