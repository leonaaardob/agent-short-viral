# short-viral

Agent Skill (agentskills.io format). Turns an agent with a computer and generation models into a proactive community manager and growth operator that makes money from short vertical videos, for any niche, account, age or skill level.

## Install
1. Copy `short-viral/` into the runtime's skills directory (e.g. `~/.agents/skills/`).
2. Validate: `skills-ref validate ./short-viral`.
3. On first use the agent gives value immediately, runs `scripts/preflight.sh`, inventories its own tools (image/video generation, scheduler, browser, connectors), offers to install or connect every missing tool it can (Monid, ffmpeg, platform accounts, routines), and states as limits only what the runtime cannot add.

## Modes
- **Channel**: grow and monetize the human's account (viral shorts, animated series, explainers, AI presenter are genres and crafts inside it).
- **Ad**: UGC-style videos that sell the human's product or a brand's, judged on the brand's numbers.
The agent infers the mode at first contact, asks one closed question only when both fit, and records it in the project state.

## Layout
- `SKILL.md`: router (role, loop, reframe/sharpen, calibration, first contact with mode choice, hard rules with the single autonomy definition, proactivity, routing table grouped by core, channel mode, ad mode and shared crafts)
- `scripts/preflight.sh`: read-only machine check, JSON output
- `scripts/dead-air.py`: read-only dead-air map of a video (voice start and gaps, frozen and black stretches) set against the retention curve, JSON output
- `references/`: one file per step, loaded on demand, including `viral-short-method.md` and `viral-series-method.md` (canonical content methods), `story-animation.md` (animated story series), `video-shot-direction.md` (directing any generated shot), `cinematic-direction.md` (creative judgment and length planning), `explainer-animation.md` (science, data and map explainers, covers), `retention-playbook.md` (analytics, curve diagnosis, outlier teardown, pace, captions, endings, judging episodes), `photoreal-character.md` (photorealistic AI characters, both modes) and `ad-mode.md` (UGC ads for the human's product or a brand: brief, script, formats, tests, the brand's judge)
- `references/pstack/`: unmodified sharpen and reframe (MIT)
- `references/sources/meta/`: unmodified Meta model docs

## Honest limits
- No income promised; platforms don't publish rates.
- Platform rules are dated and must be re-verified.
- Video generation quota is separate from tokens and can block production.
- The agent can't verify a generated voiceover by ear.
- Manual warmup engagement stays with the human.
