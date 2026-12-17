# agent-short-viral

`short-viral` is an [Agent Skill](https://agentskills.io) that turns an agent with a computer and image/video generation models into a proactive community manager and growth operator for short vertical videos (TikTok, YouTube Shorts, Instagram Reels, Facebook, Threads).

## Install

Copy `skills/short-viral/` into your agent's skills directory (for example `~/.agents/skills/short-viral`). Keep the folder name `short-viral`: the spec requires it to match the skill's `name`.

Validate with `skills-ref validate skills/short-viral`.

On first use the agent gives value immediately, runs `scripts/preflight.sh`, inventories its own tools and tells the user which features are limited by anything missing.

See [skills/short-viral/README.md](skills/short-viral/README.md) for the layout and [skills/short-viral/LICENSE.md](skills/short-viral/LICENSE.md) for the license.
