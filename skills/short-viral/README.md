# short-viral

Agent Skill (agentskills.io format). Turns an agent with a computer and generation models into a proactive community manager and growth operator that makes money from short vertical videos, for any niche, account, age or skill level.

## Install
1. Copy `short-viral/` into the runtime's skills directory (e.g. `~/.agents/skills/`).
2. Validate: `skills-ref validate ./short-viral`.
3. On first use the agent gives value immediately, runs `scripts/preflight.sh`, inventories its own tools (image/video generation, scheduler, browser, connectors), offers to install or connect every missing tool it can (Monid, ffmpeg, platform accounts, routines), and states as limits only what the runtime cannot add.

## Layout
- `SKILL.md`: router (role, loop, reframe/sharpen, calibration, hard rules, proactivity, routing table)
- `scripts/preflight.sh`: read-only machine check, JSON output
- `references/`: one file per step, loaded on demand, including `viral-short-method.md` and `viral-series-method.md` (canonical content methods), `story-animation.md` (animated story series), `video-shot-direction.md` (directing any generated shot), `cinematic-direction.md` (creative judgment and length planning), `explainer-animation.md` (science, data and map explainers, covers), `retention-playbook.md` (analytics, curve diagnosis, outlier teardown, pace, captions, endings) and `hyperreal-ugc.md` (photorealistic AI characters, UGC-style videos)
- `references/pstack/`: unmodified sharpen and reframe (MIT)
- `references/sources/meta/`: unmodified Meta model docs

## Honest limits
- No income promised; platforms don't publish rates.
- Platform rules are dated and must be re-verified.
- Video generation quota is separate from tokens and can block production.
- The agent can't verify a generated voiceover by ear.
- Manual warmup engagement stays with the human.
