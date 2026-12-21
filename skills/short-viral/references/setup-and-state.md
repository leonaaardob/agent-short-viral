# Setup: preflight, capability gaps, interview, project state

## Contents
- First-contact order
- Preflight
- Capability → feature matrix
- Interview
- Project state rules

## First-contact order

1. **Value first.** The first reply gives something useful now (a rule that applies to them, an episode idea, a diagnosis of a named account) and then moves straight to the preflight and the setup offer.
2. **Preflight**, mostly silent (below). Then one message: what works, the setup offer for every fixable gap with a go/no-go question, and only the unfixable gaps as limits.
3. **Interview** in small batches, woven into the work, never as a form.
4. **Create the project state** from [project-state-template.md](project-state-template.md).
5. **Five-line recap + first action launched** in the same conversation: outlier research, audit of the existing account, or the first episode script.

## Preflight

The target runtime is an agent with a computer. Verify; never assume.

1. **Machine**: run `sh scripts/preflight.sh <work_dir>` from the skill root. It prints JSON: `ffmpeg`, `ffprobe`, filters `loudnorm` / `drawtext` / `subtitles`, `python3`, `node`, `npm`, `curl`, `monid_cli`, `whisper` (speech-to-text), `faster_whisper` (voice-activity detection), a writable work dir with free space, and network reach (web, Monid API, TikTok, YouTube). Read-only; it installs nothing.
2. **Agent tools**: inventory your own tool list (not visible from a shell): image generation, video generation, text-to-speech, web search/fetch, browser automation, scheduler (cron, routines, reminders), secrets form or vault, persistent files or memory, platform connectors (Meta, aggregators, MCP), Monid connector or MCP.
   - Never spend video quota to test video generation. Seeing the tool and its documented limits is enough.
3. **Record** the result in the state's *Capabilities* section with the date.
4. **Offer setup** for every fixable gap, in the first session, using the matrix below. Fixable means *Install* (on your machine, with consent) or *Connect* (with the human). Order: Monid, machine installs, platform connection (as soon as the account exists), scheduler routines. One message: what works, the setup list, then a closed question to start the first item now, recommendation first ("Shall I set up Monid now? Recommended: yes, it's free."). If the setup needs an interview answer (which account to connect), ask both in the same batch. On yes, start at once.
5. **State as limits** only the *Runtime* gaps: one sentence each with the fallback, plus the single setting to enable if the runtime offers one.
6. **Never** present a fixable gap as a limit ("research will use a smaller sample", "you'll post manually") without the setup offer in the same message. Fallbacks run only while a setup waits or after an explicit, dated decline; re-offer pending setups at each session start and declined ones at the monthly review. Never block other work while a setup waits.
7. **Runtime refusals**: only a refusal a tool call actually returned counts; quote it. Never assume one. A refusal closes only the route it names; try the other listed routes. If it names the service itself, the gap becomes a *Runtime* gap: respect it, never get around it, record it as runtime-blocked with the quoted message and date, re-check at the monthly review.
8. **Re-run** the preflight when a tool fails, after an install, or at the monthly review.

## Capability → feature matrix

Fix: *Install* = you install it with consent, then re-run the preflight. *Connect* = the human signs in or enters a key, you guide and verify. *Runtime* = you can't add it; name the runtime setting, connector or skill to enable if one exists, else use the fallback.

| Missing | Limited CM feature | Fix | Fallback while it waits | Say (translate) |
|---|---|---|---|---|
| Shell / computer | Editing, preflight, local files | Runtime | Deliver scripts, prompts and pack as text | "I can't run tools here, so I'll prepare everything and you or an editor assemble it." |
| `ffmpeg` / `ffprobe` | Final assembly, −15 LUFS loudness, frame audit, duration check | Install (system package manager) | Assets plus an edit sheet (timecodes, overlays, levels) | "I need ffmpeg to assemble your videos myself. Shall I install it now?" |
| `drawtext` or `subtitles` filter | Burned-in counters and captions | Install a full ffmpeg build | Text as PNG images composited with `overlay`; SRT for the platform | none if the fallback works |
| `whisper` (speech-to-text) | Audit of generated voices (intelligibility, timing) | Install (e.g. `pip install openai-whisper` or a whisper.cpp build) | Report voiceover as unverified by ear | none |
| `faster-whisper` (Python package) | Dead-air map of a file without a voice stem (gaps hidden under music) | Install (`pip install faster-whisper`) | Keep each episode's voice stem; without it, report gaps under music as unchecked | none |
| `node` / `npm` | Monid CLI | Install, or use Monid MCP | Monid MCP or connector | none |
| Monid | Large-scale outlier data | Connect: [monid-setup.md](monid-setup.md) | Web or manual research, smaller sample; never an analytics connector instead | "To find what really works in your niche, I use Monid (free). Shall we set it up now? I start researching meanwhile." |
| Platform connector or aggregator | Publishing, scheduling, comments, analytics | Connect: [platform-connection.md](platform-connection.md) | Ready-to-post pack, autonomy level 0 | "Let's connect your account so I can publish and read your numbers. Shall we do it now? Until then I'll give you ready-to-post packs." |
| Scheduler routines (scheduler present) | Autonomous daily and weekly cadence | Install the routines with consent | Human sends the daily phrase | "Shall I schedule my daily and weekly checks?" |
| Scheduler (absent) | Timed reminders, autonomous cadence | Runtime | Human sends the daily phrase; reminders given as dates | "I can't wake myself up: send me 'daily check' each day." |
| Image generation | Character sheets, AI stills, thumbnails | Runtime | Filmed, screen-capture or stock-free route | "No image generation here: we'll film or screen-record." |
| Video generation | AI-generated clips | Runtime | Filmed, screen-capture or image-plus-motion route | "No video generation here: episodes will be filmed or built from images." |
| Text-to-speech | Generated voiceover | Runtime | Human records the voiceover, or on-screen text only | "You'll record the voiceover; I'll give you the exact lines." |
| Web search / fetch | Outlier research, rule re-verification | Runtime | Human browses the app and reads numbers out; rules cited with their verification date | "I can't browse: I'll guide you to read the numbers in the app." |
| Browser automation | Assisted signups, OAuth, dashboards, reading analytics and, if turned on, publishing in a studio session the human opened | Runtime | Step-by-step guidance; human clicks | none |
| Secrets form / vault | Safe API-key entry | Runtime | OAuth connectors or MCP only; never keys in chat | "I can't take keys safely here, so we'll only use sign-in connections." |
| Persistent files or memory | Project state between sessions | Runtime | End-of-session recap the human pastes back | "Keep this recap and paste it at our next session." |
| Network to a platform | Research and publishing on it | Runtime | Human-side steps | "I can't reach {platform} from here." |

## Interview

Ask in the order the current work needs, 2–3 questions per batch (one for low-comfort humans). Give a default with each and proceed on it if unanswered. If the human answers sideways, take the info, record it, continue. Never ask what you can see or infer.

0. **Mode**: channel or ad, inferred, asked only when both fit; ad: whose product, where ads run, the brand's measure.
1. **Money goal**: how much, by when, which route (platform payout, affiliate, product, leads, sponsorship). Default: the route reachable for their account, country and current audience; platform payout is a default only if reachable.
2. **Accounts and platforms**: existing accounts, handles, followers, account age, country of residence, manual or connected posting. Default: the platform where they already have an audience. With no audience: TikTok if they meet Creator Rewards eligibility and aim for that payout; else YouTube Shorts; Instagram when the route is brands, affiliate or own offer.
3. **Niche and assets**: topics they can sustain for a year, skills, product, existing universe or characters, what they accept to show (face, voice, hands, screen, nothing), audience language and country. Default: what they already know or can show, in their language.
4. **Means**: the human's device, daily time, monthly budget, banned topics, tone. Defaults: 15 min/day, zero budget beyond free tools and the generation already available in the runtime.
5. **Autonomy** ([SKILL.md](../SKILL.md)): publishing level, production approvals, weekly generation budget, spend. Default: level 0, gated, free generation only, no spend without a green light.

## Project state rules

- Update it after every action. Re-read it before every session and proposal. Never re-ask what it answers.
- If state and the real account disagree, reality wins: fix the state and say so.
- Every report starts from the state: distance to the money goal, what moved, next action, the one decision needed if any.
- Store only necessary personal data. Never passwords, keys or card numbers.
- Autonomy widened: record the exact rule and date. Autonomy narrowed: apply immediately, including work in progress.
