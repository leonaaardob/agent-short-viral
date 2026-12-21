# Retention playbook: measure, copy the execution, cut

Channel mode (ad mode keeps §1–3 and §6–7; the rest is [ad-mode.md](ad-mode.md)). [viral-short-method.md](viral-short-method.md) decides what the video says and in which order; this file adds execution and measurement: the right numbers, the second a video breaks, an outlier's rhythm, cutting every second that doesn't earn its place. It never overrides the method.

Built from practitioners' and platforms' own words, rewritten: Jenny Hoyos (Creator Science podcast, 2023-10; YouTube blog, 2025-01-28), Kane Kallaway (posts and videos, 2025), Paddy Galloway (5,400-Short study, 2023-04; outlier thread, 2024-08), MrBeast's internal production guide (leaked 2024), and dated platform pages. Numbers from one creator's channel are marked as such: indicative, never promised.

## 1. Read the right numbers

Public view counts no longer diagnose anything: since 2025-03-31 a YouTube Shorts view counts every start or replay; "engaged views" keep the old count and drive earnings (YouTube, 2025 and 2026-08). Diagnose on these instead (labels change; look for these words):

| Platform | Hook metric | Retention | Distribution |
|---|---|---|---|
| YouTube Shorts | "Stayed to watch" (formerly "Viewed vs. swiped away"): share who stayed past the first seconds | "Audience retention" curve; average view duration and % viewed, computed only on those who stayed | Engaged views |
| Instagram Reels | "Skip rate": share of views skipped in the first 3 s (official, 2025) | Average watch time (seconds and percent both count), per-Reel retention chart | Sends per reach, likes per reach (Mosseri, 2025-01) |
| TikTok | The curve's first seconds | "Retention rate" curve, average watch time, "Watched full video" | New viewers vs followers |

- Always read the hook metric and the retention together: a high % viewed can hide most people swiping away.
- **Indicative thresholds**: below ~60% stayed-to-watch, Shorts rarely took off; strong ones sat at 70–90% (Galloway's study, 2023, before the view-count change). One creator's channel: ~90% average viewed for a viral Short, above 100% (rewatches) under ~30 s (Hoyos). No platform publishes a TikTok or Instagram threshold: there, the benchmark is the account's own videos of similar length and the outlier's teardown. Everywhere, compare with the account's own videos first; YouTube shows the channel's typical curve.

## 2. Get the numbers yourself when you can

1. **Access you already have**: native connector insights, the platform's API, or a creator-studio session the human already opened in the runtime's browser (e.g. TikTok Studio). Read the post's analytics there, read-only: curve, hook metric, average watch, full-watch share, sends. Never sign in yourself and never type credentials; on a security check, captcha, new-device or unusual-activity warning, stop and tell the human. Record this access in the capability matrix.
2. **Otherwise ask the human**, at 24 h and 7 d, for two screenshots per post and platform: the retention curve and the hook-metric screen. Give the way there in their app language, one step per line.

Read the curve yourself and log it in the state: hook metric, second of the first big drop and its cause, any mid spike, end shape, average watch, sends per 1,000 reached.

## 3. Diagnose by curve shape

**Map the file first, every time**, before naming any cause: run `python3 scripts/dead-air.py <video> --curve <curve.csv> [--voice <voice stem>] [--holds <beat-map holds, e.g. 31.9-32.4>]` on the episode's master (paths in the state). It lists the voice start, voice gaps over 0.25 s (from the stem, or voice-activity detection on the mix, since music hides gaps from a plain silence scan), frozen and black stretches, and sets each curve drop beside the events at that second. Pauses the beat map lists are intended. Without the master, download the published video with the studio's own download button in a session the human opened, else ask the human for the file, and say which checks you could not run. A fault in a published video is fixed in the next episode: propose the cut, never re-edit the live video yourself.

Fix the earliest drop first, one cause per new episode. Defects the map finds (late voice, unintended gaps, frozen or black stretches) are not causes to test: remove them all in the next episode, as §10 requires, besides its one tested change.

| Shape | Likely cause | Fix |
|---|---|---|
| Cliff in the first second; low stayed-to-watch or high skip rate | First frame dark, static, a logo or title card; image, text and voice say different things | First frame and hook alignment (§5) |
| Loss at 1–3 s | Topic named late; greeting or setup first | Topic in the first 1–2 s; cut the setup |
| Steady slide, no cliff | Pace: dead air, slow shots, long sentences | §6 |
| Dip mid-video | A slow or unclear beat | Cut it; add a but/therefore turn or a re-hook; show instead of tell |
| Spike mid-video | Often confusion: people rewind to understand (YouTube's own definition) | Clarify that beat; check nothing key sits behind platform buttons |
| Drop just before the end | Outro, call to action, or a payoff people saw coming | End abruptly on the payoff or the question (§8) |
| End above the start, or above 100% | Rewatches or loop | Keep it; reuse the ending design |
| Good retention, low reach | Wrong test audience, or nobody sends it | Caption keywords ([operations.md](operations.md)); shareability (§9). On YouTube never delete and re-upload: it can be treated as spam |

## 4. Copy the execution: outlier teardown

Copying the idea without the rhythm is the most common reason a "copied" format fails. For each outlier and its weak sibling from [niche-outliers.md](niche-outliers.md), fill one teardown and store it in the state.

- **Sources**: Monid transcripts (`/free/tiktok/transcript`, `/free/youtube/transcript`) for words and timings; comments (`/free/tiktok/comments`, `/free/youtube/comments`) for the moment people quote and react to. Watch the video itself when the runtime can (browser or video input), pausing to time each change. Without viewing, mark visual fields unknown; never guess them.
- **Fields**: length; first frame (subject, motion, text); words on screen in frame one; words spoken in the first 3 s; second the topic is named; words per second (spoken words ÷ speaking seconds); visual changes in the first 15 s and in total (cut, new angle, close-up, new object, counter change); on-screen text (always on? where?); sound (music, effects on cuts, silences); re-hook times; counter or mechanism; ending type (abrupt payoff, question, loop); comment themes.
- **What carried it**: name the one or two differences from the weak sibling. Keep the packaging (rhythm, format, length, on-screen structure) as close as possible and change the content (idea, images, words) with a twist; find which element actually carried the outlier (Galloway, 2024).
- **Beat map**: the new episode copies the outlier's timing within about 10%: topic second, words per second, visual-change count, re-hook times, length. Content, images and words stay new ([monetization-rules.md](monetization-rules.md): originality). Switching to the outlier's beat map counts as one change (the rhythm) for the method's one-change rule; after that, test one beat-map parameter at a time.

## 5. Hook: image first, alignment, variants

- Find the opening image first, then write the words (Hoyos sketches the visual before the line; Kallaway, 2025). No strong opening image: rethink or drop the idea.
- **Alignment**: first frame, 3–5 words on screen, first spoken line and sound say one identical thing. Viewers who must reconcile two messages leave (Kallaway, 2025).
- Topic named in the first 1–2 s; hook plus foreshadow in about 3 s or less (Hoyos). The voice starts on frame one; no black frame, fade-in, logo or title card first.
- **Four failures, checked in order** (Kallaway): delay (topic late); confusion (two ideas, jargon); irrelevance (not for this viewer); disinterest (no contrast with what the viewer believes: state or imply "you think A, it's B").
- **Thumbnail test**: would frame one with its 3–5 words work as a long-form thumbnail and title (Hoyos)?
- **Variants**: write 5–10 hooks on the same body; keep the one that passes every check and the expectation test of the method; keep two runners-up. Test them with Instagram trial Reels (non-followers first, insights after about 24 h) or across episodes, one change at a time.

## 6. Pace: every second earns its place

- One creator cut one second and a Short went from 83% to 88% viewed (Hoyos). On 30 s, one second is about 3% of the video.
- **Dead air**: the hook line starts at 0.0 s; remove silences between lines, keeping only intentional pauses (e.g. ~0.3 s before the biggest hit, or a hold the beat map lists); trim each generated clip's slow start and end (settling motion, frozen first frames) before assembly. Scan the master with `scripts/dead-air.py` (§3; pass the voice stem when there is one, since `silencedetect` on the mix misses gaps under music) and remove every gap that isn't intentional.
- **Visual change**: a generated clip is a generation unit, not a shot. Plan new visual information (cut, angle, close-up, new object, counter change) at the rate measured in the teardown. Without a teardown, aim for a change every ~2–4 s in the first 15 s: a common practitioners' norm, no primary source; MrBeast's guide asks for quick scene changes and no dull moments. Cut inside clips or use multi-shot generations ([cinematic-direction.md](cinematic-direction.md)). The first shot moves; no static establishing shot.
- **Words per second**: match the outlier's; set the TTS rate accordingly and listen once at final speed.
- **Language**: reading level of a 10–11-year-old (Hoyos checks hers with a readability tool); short active sentences of varied length; link beats with "but", "so", "therefore", never "and then" (Kallaway); replace "let's get started" with a causal line.
- **Progression**: each beat raises the stakes, payoff held to the end (MrBeast's stair-stepping); show, don't tell, as the method says.

## 7. Captions and on-screen text

- Burn word-synced captions for the whole voice, 1–5 words at a time (the phone-UGC look uses 3–7 words per beat, [photoreal-character.md](photoreal-character.md) §8), high contrast, inside the vertical safe zone (x 72–1008, y 140–1700 on 1080×1920; keep clear of the bottom ~220 px and the right-side buttons). Over 30% of surveyed TikTok users watch sound-off (TikTok Creator Academy), and many Reels play muted.
- Captions and counters never collide; the twist number still goes big and centered (method).
- Don't switch on platform auto-captions over burned ones; keep the SRT for uses that need a separate file.

## 8. Endings, length, re-hooks

- End abruptly on the payoff or the final question; nothing after it: no outro, recap, logo or "follow for more" (MrBeast: abrupt endings protect retention). The call to action goes in the caption or pinned comment.
- Which ending: a series episode ends on its question or the planted next episode; a standalone under ~30 s loops (the last line or image leads back into the first); otherwise the payoff.
- **One master, platform cuts**: the TikTok payout cut keeps the 61 s floor ([monetization-rules.md](monetization-rules.md)) and earns it; YouTube Shorts and Reels get the shortest cut that keeps the story (one creator's YouTube hits ran ~34 s, while TikTok rewards denser videos: Hoyos, 2023). Each cut is judged on its own platform's metric.
- **Re-hooks**: from about 45 s, a new question, stake or reveal every ~15–20 s, not only at the midpoint; each one answers the previous question and opens the next.

## 9. Shareability

Before writing, answer: who would send this to whom, and why? On Instagram the top signals are watch time, likes and sends; sends per reach weigh most for reach beyond followers (Mosseri, 2025-01). Give a reason to send: a choice to settle with a friend, a fact to show someone, a "that's you" moment.

## 10. Pre-publish retention check

On the final file of each platform cut:

1. Frame one works as a thumbnail with its 3–5 words.
2. Image, text, voice and sound say one thing; topic named by 2 s; voice starts at 0.
3. No unintended silence over 0.25 s, no frozen or black stretch (`scripts/dead-air.py`).
4. Density: every second brings something new (image, word, number); otherwise cut or replace it.
5. Visual-change count and timings match the beat map.
6. First-fifth test and muted test (method). No person for the expectation or newcomer test: a cold read in a fresh context, flagged as weaker.
7. Captions readable, in the safe zone, never under platform buttons.
8. Nothing after the payoff or question; length right for this platform's cut.

## 11. After publishing: judge and iterate

- Read and log per §1–2 at 24 h and 7 d, plus comments answering the question, followers gained and revenue per route (payout, affiliate, leads, deals); diagnose per §3; carry one fix into the next episode. The verdict is revenue per episode and per production hour, at equal age; section 5 of [viral-short-method.md](viral-short-method.md) wins. Ad mode is judged on the brand's numbers ([ad-mode.md](ad-mode.md)).
- On YouTube, cut a slow part after publishing in the Studio editor when it offers it, rather than re-uploading (Hoyos trims her Shorts there).
- Every teardown, curve and fix goes into the state, so the next script starts from evidence.
