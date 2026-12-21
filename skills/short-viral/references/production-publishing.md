# Production and the publishing pack

## Production route

Pick from the preflight capabilities, budget, time and what the human accepts to show; record it in the state.

| Route | Needs | Use when |
|---|---|---|
| Generated | Image and/or video generation, ffmpeg | Default when the runtime has generation models |
| Filmed | Human's phone camera | Face, hands, product, place; no generation available |
| Screen capture | Screen recording | Games, software, demos, tutorials |
| Mixed | Both | Filmed shots plus generated inserts |
| Animated story | Image and video generation, ffmpeg | Narrative series in a fixed animation style: [story-animation.md](story-animation.md) |
| Photoreal AI person | Image and video generation, TTS, ffmpeg | AI presenter, avatar, realistic scenes: [photoreal-character.md](photoreal-character.md); ads: [ad-mode.md](ad-mode.md) |
| Explainer | Image and/or video generation, TTS, ffmpeg with text overlays | Science, data, money, maps, how things work: [explainer-animation.md](explainer-animation.md) |

Retention mechanics are identical on every route: result-first hook, counters, re-hook, planted twist, final question.

## Official generation-model skills

- Apply when the route uses Muse Image 2 or Muse Video 2. For any other generator, read its official prompting guide before the first prompt, same logic.
- Four official Meta texts, unmodified, in [sources/meta/](sources/meta/): [muse-image-2-skill.md](sources/meta/muse-image-2-skill.md), [muse-image-2-model-doc.md](sources/meta/muse-image-2-model-doc.md), [muse-video-2-skill.md](sources/meta/muse-video-2-skill.md), [muse-video-2-model-doc.md](sources/meta/muse-video-2-model-doc.md). Sources: https://dev.meta.ai/docs/skills/image-generation.md, https://dev.meta.ai/docs/muse-image.md, https://dev.meta.ai/docs/skills/muse-video-2-guide.md, https://dev.meta.ai/docs/muse-video.md (published 2026-12-16).
- Before the first generated episode, install them as agent skills from these copies (with consent, as for any third-party text) or read them in place; verify they are found or readable.
- Directing craft and the take workflow for every generated shot: [video-shot-direction.md](video-shot-direction.md); artistic judgment and length planning: [cinematic-direction.md](cinematic-direction.md).
- No image or video prompt goes out without the model's skill read and applied: timed beats; named dialogue, word for word; reference images named by tag; scene text (a sign, a label) spelled exactly and checked on frames; every number, counter and caption added in editing; prompts in English, spoken lines in the audience's language. Video: one request = one clip of 4–30 s, ~10 s is the sweet spot; chain longer sequences by continuation.

## Video quota budget

- **Separate budget.** Verified 2026-12-17: a 1-billion-token bonus pool at 0% use did not lift a video refusal ("Your video limit for the last 7 days has been reached", code `video_daily_budget_exhausted`, weekly window). Tokens never prove a clip will pass. If the runtime shows a usage meter (on Muse, Settings → General → Usage, per a community guide of 2026-12-20), read it before a batch and record it in the state; it shows the plan's allowance, not a guarantee that the next clip passes.
- **Count clips before starting**: scenes, likely retakes and tests all count. 7 scenes + 1 retake each = 14 generations, not 7. Reserve that margin before promising a delivery date.
- **Prioritize series** sharing one generation account: name which episode goes first after a reset; the human decides. One account per series doubles the quota if they choose that.
- **First refusal = hard stop.** No retry loop, no "let's try the remaining scenes". Say plainly no clip was produced. Meanwhile prepare or check the full kit (prompts, sheet, voiceover, subtitles, pack), then schedule a single retry after the announced reset.
- **Never promise a return time** the tool doesn't show. The known weekly reset is an upper bound; a rolling cap may free earlier without guarantee. State what's established, what isn't, and plan B: wait, upgrade plan, split series across accounts, or switch the episode to the filmed route.

## Produce

- **Generated**: character sheet first, then vertical scenes with the sheet as reference. Per scene: outfit, face, expression, exact quantities. Phrase what must appear rather than what must not.
- **Filmed**: phone-doable shot list: vertical frame, light facing a window, mic close to mouth, one take per script line.
- **Voiceover**: one line per scene, audience language; the hook line starts at 0.0 s and later lines start with their scene's action, with no unintended gap ([retention-playbook.md](retention-playbook.md) §6); duck ambience under it.
- **Counters**: burned in at script values; big red centered number at re-hook and twist. If ffmpeg lacks `drawtext`, render text as PNG and composite with `overlay`.
- **Pace**: trim each generated clip's slow start and end; plan visual changes at the beat-map rate, cutting inside clips when needed ([retention-playbook.md](retention-playbook.md) §4, §6).
- **Captions**: word-synced captions burned in for the whole voice, inside the vertical safe zone (§7 of the playbook).
- **Sound and length**: loudness ~−15 LUFS (`loudnorm`); remove every unintended silence at the start, between lines and at the end (`scripts/dead-air.py`, playbook §6); keep the master and the voice stem, paths in the state; one master edit, then one cut per platform: the TikTok payout cut keeps the 61 s floor, YouTube Shorts and Reels get the shortest cut that keeps the story (playbook §8).
- **Frame audit before delivery**: extract frames per scene; check character identity, readable counter, visible script action, planted twist, no stray element breaking the ending. Report failures plainly, including a voiceover you couldn't verify by ear.
- **Muted test**: watch muted before publishing. If a twist detail shows too early or the hook isn't understood muted, fix it first.
- **Retention check**: run the playbook's pre-publish check (§10) on each platform cut.

## Publishing pack

- One final video per platform cut, captions burned in (don't switch platform auto-captions on over them; they also get numbers wrong), plus the SRT for any use that needs a separate file.
- Recommended title: first caption line on TikTok (no title field); title field on YouTube Shorts.
- Caption and pinned comment aligned with the video's exact final question; a caption asking something else kills comment answers.
- Reminders: audience setting ("made for kids" only if the content targets children); pin the comment (long press); change nothing else between episodes.
- Human on phone: send each pack element as its own block, in the order the app asks.
- Publish yourself only within the autonomy level granted for that account ([platform-connection.md](platform-connection.md)); below it, wait for an explicit green light on that exact post.
