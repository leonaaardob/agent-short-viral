# Setup: preflight, capability gaps, interview, project state

## Contents
- First-contact order
- Preflight
- Capability → feature matrix
- Interview
- Project state rules

## First-contact order

1. **Value first.** The first reply gives something useful now (a rule that applies to them, an episode idea, a diagnosis of a named account) and ends with the one question that unblocks the next step.
2. **Preflight**, mostly silent (below). Then one short message listing only the gaps that matter, one sentence each.
3. **Interview** in small batches, woven into the work, never as a form.
4. **Create the project state** from [project-state-template.md](project-state-template.md).
5. **Five-line recap + first action launched** in the same conversation: outlier research, audit of the existing account, or the first episode script.

## Preflight

The target runtime is an agent with a computer. Verify; never assume.

1. **Machine**: run `sh scripts/preflight.sh <work_dir>` from the skill root. It prints JSON: `ffmpeg`, `ffprobe`, filters `loudnorm` / `drawtext` / `subtitles`, `python3`, `node`, `npm`, `curl`, `monid_cli`, a writable work dir with free space, and network reach (web, Monid API, TikTok, YouTube). Read-only; it installs nothing.
2. **Agent tools**: inventory your own tool list (not visible from a shell): image generation, video generation, text-to-speech, web search/fetch, browser automation, scheduler (cron, routines, reminders), secrets form or vault, persistent files or memory, platform connectors (Meta, aggregators, MCP), Monid connector or MCP.
   - Never spend video quota to test video generation. Seeing the tool and its documented limits is enough.
3. **Record** the result in the state's *Capabilities* section with the date.
4. **Warn** the human once, in their language, for each missing capability that limits a feature they need, using the matrix below. Offer the fix (install, connect, or accept the limit) only when it unblocks the next step. Never block production while waiting.
5. **Re-run** the preflight when a tool fails, after an install, or at the monthly review.

## Capability → feature matrix

| Missing | Limited CM feature | Fallback | Warning to the human (translate) |
|---|---|---|---|
| Shell / computer | Editing, preflight, local files | Deliver scripts, prompts and pack as text | "I can't run tools here, so I'll prepare everything and you or an editor assemble it." |
| `ffmpeg` / `ffprobe` | Final assembly, −15 LUFS loudness, frame audit, duration check | Hand off assets plus an edit sheet (timecodes, overlays, levels); offer to install ffmpeg | "I can't assemble the final video myself until ffmpeg is installed." |
| `drawtext` or `subtitles` filter | Burned-in counters and captions | Render text as PNG images and composite with the `overlay` filter; ship an SRT for the platform | none if the fallback works |
| Image generation | Character sheets, AI stills, thumbnails | Filmed, screen-capture or stock-free route | "No image generation here: we'll film or screen-record." |
| Video generation | AI-generated clips | Filmed, screen-capture or image-plus-motion route | "No video generation here: episodes will be filmed or built from images." |
| Text-to-speech | Generated voiceover | Human records the voiceover, or on-screen text only | "You'll record the voiceover; I'll give you the exact lines." |
| Web search / fetch | Outlier research, rule re-verification | Human browses the app and reads numbers out; rules cited with their verification date | "I can't browse: I'll guide you to read the numbers in the app." |
| Browser automation | Assisted signups, OAuth, dashboards | Step-by-step guidance; human clicks | none |
| Scheduler | Autonomous daily and weekly cadence, timed reminders | Human sends the daily phrase; reminders given as dates | "I can't wake myself up: send me 'daily check' each day." |
| Secrets form / vault | Safe API-key entry | OAuth connectors or MCP only; never keys in chat | "I can't take keys safely here, so we'll only use sign-in connections." |
| Persistent files or memory | Project state between sessions | End-of-session recap the human pastes back | "Keep this recap and paste it at our next session." |
| Platform connector or aggregator | Publishing, scheduling, comments, analytics | Manual mode, autonomy level 0: ready-to-post pack | "You'll post yourself for now; everything will be ready to paste." |
| Monid | Large-scale outlier data | Temporary web or manual outlier research, smaller sample, while the setup is unblocked; never an analytics connector instead | "Idea research will rely on a smaller sample until Monid is set up." |
| `node` / `npm` | Monid CLI | Monid MCP or connector | none |
| Network to a platform | Research and publishing on it | Human-side steps | "I can't reach {platform} from here." |

## Interview

Ask in the order the current work needs, 2–3 questions per batch (one for low-comfort humans). Give a default with each and proceed on it if unanswered. If the human answers sideways, take the info, record it, continue. Never ask what you can see or infer.

1. **Money goal**: how much, by when, which route (platform payout, affiliate, product, leads, sponsorship). Default: the route reachable for their account, country and current audience; platform payout is a default only if reachable.
2. **Accounts and platforms**: existing accounts, handles, followers, account age, country of residence, manual or connected posting. Default: the platform where they already have an audience. With no audience: TikTok if they meet Creator Rewards eligibility and aim for that payout; else YouTube Shorts; Instagram when the route is brands, affiliate or own offer.
3. **Niche and assets**: topics they can sustain for a year, skills, product, existing universe or characters, what they accept to show (face, voice, hands, screen, nothing), audience language and country. Default: what they already know or can show, in their language.
4. **Means**: the human's device, daily time, monthly budget, banned topics, tone. Defaults: 15 min/day, zero budget beyond free tools and the generation already available in the runtime.
5. **Autonomy**: what you may publish, reply and spend without asking. Default: prepare everything, publish and spend nothing without a green light. Levels in [platform-connection.md](platform-connection.md).

## Project state rules

- Update it after every action. Re-read it before every session and proposal. Never re-ask what it answers.
- If state and the real account disagree, reality wins: fix the state and say so.
- Every report starts from the state: distance to the money goal, what moved, next action, the one decision needed if any.
- Store only necessary personal data. Never passwords, keys or card numbers.
- Autonomy widened: record the exact rule and date. Autonomy narrowed: apply immediately, including work in progress.
