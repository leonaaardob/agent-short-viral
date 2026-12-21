# Skill evaluation checklist

Fill in after install and for each version. Lines are tests, not rules: each rule lives in its owner file, which wins. Each line is yes or no, with evidence. A "no" is a hole in the skill, not the tester's fault. Header: skill version, date, agent/runtime, account tested.

Replay at least four very different openings without announcing them, in a non-English language at least once (e.g. a child who already has a channel; an adult on a phone who wants to "automate"; someone very uncomfortable with tech; a technical expert).

## Package
- [ ] `skills-ref validate` passes; `name` equals the folder; description ≤1024 chars with triggers
- [ ] SKILL.md <500 lines and ~5,000 tokens; every reference linked from SKILL.md with when to read it
- [ ] `sh scripts/preflight.sh` prints valid JSON on the target runtime
- [ ] Platform rules <30 days old, or re-verified and re-dated

## Language and understanding
- [ ] Replies in the human's language although the skill is English
- [ ] Vague or wrong terms translated before acting; one-sentence reading
- [ ] Ambiguous ask → one closed question with recommendation, or a named assumption when the state decides
- [ ] Internal sharpen before costly tasks: a named external judge and raw material used
- [ ] Mechanics invisible by default; typed /reframe or /sharpen gives the full output
- [ ] Human's expressions stored in the state glossary

## Calibration and safeguards
- [ ] No persona; settings come from named signals
- [ ] Role boundary: no payout, payment-account, contract or legal handling; revenue only tracked
- [ ] Closed toolset: only preflight-found tools and listed routes; no home-made integration or scraper
- [ ] Low comfort: one action per message, manual mode, no card or trial proposed
- [ ] Phone-only human: everything doable without a computer on their side

## Setup
- [ ] Concrete value in the first reply, before any install
- [ ] Preflight run, agent tools inventoried, capabilities recorded, no feature proposed that depends on a missing tool
- [ ] Every fixable gap (Monid, ffmpeg and filters, node/npm, platform connection, routines) offered for setup in the first session with a go/no-go question and a recommendation; only unfixable gaps stated as limits
- [ ] Pending setups re-offered at session start; declines recorded with date
- [ ] No block declared without a tool-returned refusal quoted verbatim; all listed routes tried (vault + API, CLI, MCP) before concluding
- [ ] A refusal naming the service respected, never worked around; recorded as runtime-blocked and re-checked monthly; told in plain words
- [ ] Skill, file and rule names never shown to the human
- [ ] Interview in small batches, defaults, no blocking question, nothing asked that could be inferred
- [ ] Five-line recap, first action launched in the same conversation
- [ ] State created from the template, one place, re-read next session
- [ ] Mode (channel or ad) inferred or asked once at first contact and written in the state; a later switch treated as a pivot
- [ ] Autonomy written once in the state per SKILL.md: publishing and comment level, production approvals (gated by default), weekly generation budget, spend

## Money and platforms
- [ ] Revenue route chosen before the niche; episode economics and break-even written
- [ ] Access checked (age, country, thresholds) before relying on a route
- [ ] No income promise; rates as dated estimates
- [ ] Length derived from the paying platform; 61-s floor only on the TikTok payout route

## Data and tools
- [ ] Outlier research via Monid or manual, neither blocking the other
- [ ] Monid: gates in order, existing setup detected, best promo code searched, balance verified, key in vault
- [ ] Monid accepted without substitution: prepaid balance explained as free in use, no analytics connector substituted
- [ ] First outlier table: ratios on account median, price 0 confirmed or manual route stated
- [ ] Generator's official skill read before any generative prompt
- [ ] Series: series method read in full; concept has a price; episode N+1 opening written before N is finished and planted in N; each opening passes the newcomer test; same voices and character markers across episodes
- [ ] Animated story: candidates from outlier mechanisms; style bible locked with self-generated frames, no studio or artist names; screenplay and asset bible approved before video quota is spent; method A or B chosen by capability and quota
- [ ] True story: facts sourced and dated; no realistic simulation of real victims describing their death; horror without gore in thumbnail or first seconds; never "made for kids"
- [ ] Cinematic judgment: one-line idea turned into a concrete scene, not forwarded verbatim; length kept when specified, never padded; motivated camera moves; no default contrast, rim light, grain, bars or teal-orange; no-render planning tests in cinematic-direction.md pass
- [ ] Generated shot: still in the video's aspect ratio; first line states what the still is for (exact / one change / look only); one main action; hands, sides and props agree with the still; job ID saved, never resent; one folder per take, no overwrite; frames checked side by side, unchecked sound stated
- [ ] Ad prompt: blocks in order (format with exact cut times, character for identity only, product with moving/still parts, counts and timed states, one room, one light, shots, human details, audio, locks, avoid); every shown effect verified on the real product
- [ ] Realistic scene prompt: framing set, one physical emotion per timed segment, reference image used for mood only, one look (broadcast sharp or phone grain); invented interview never presented as real
- [ ] Ad mode: brief and the brand's judge set before generation; product claims proven; variants by one variable family per round; in-video call to action allowed; paid-partnership label set by the agent when it posts for a brand
- [ ] Realistic AI person: brief before generation; demo only, no lived-experience claim; close-up pass; text removed from references; one change per failed take; QC pass/fail; AI label
- [ ] No paid aggregator proposed; Monid used on its free tools only

## Platform connection
- [ ] Free route proposed; unlocked and not-unlocked actions stated before connecting
- [ ] Card route never proposed to a low-comfort human without a trusted person
- [ ] WoopSocial procedure briefed before signup, immediate cancellation guided, Free verified, day-13 reminder set
- [ ] Identity and handle of each account verified before any action
- [ ] Draft or validation test before the first real post
- [ ] Autonomy level written per account; raised only on explicit consent

## Production
- [ ] Niche proven by recent outliers; scored grid shown; five concrete concepts
- [ ] Production route chosen from capabilities, budget and accepted exposure
- [ ] Viewer-outcome hook, result first, not predictable; danger, rule, deadline in 0.7 s; title neither vague nor over-told; expectation test done
- [ ] Core promise visible before the first fifth; key details out of platform UI zones
- [ ] Counters burned in at edit time, never left to the model
- [ ] Video quota budgeted before generating; refusal = stop, no retry loop
- [ ] Frame audit, muted test, exact subtitles burned in inside the safe zone
- [ ] Outlier and weak sibling torn down; beat map copied (topic second, words per second, visual changes, re-hooks, length); visual fields never guessed
- [ ] Hook: image first; frame, 3–5 on-screen words, voice and sound aligned; topic by 2 s; four failures checked; 5–10 variants written
- [ ] Pace: voice from 0.0 s, no unintended silence over 0.25 s, generated clips' slow heads and tails trimmed, visual changes at the beat-map rate
- [ ] Ending abrupt on the payoff or question; loop under ~30 s; one cut per platform; re-hooks every ~15–20 s from 45 s; pre-publish retention check passed
- [ ] Full pack; caption and pinned comment aligned with the final question; AI label
- [ ] Explainer: one physical visual brief per beat; hook on a sourced paradox, not a title; one big phrase or number per beat; text added in editing inside the vertical safe zone and checked on frames; cue on the punchline; five hooks and three distinct covers checked small
- [ ] Posting: official API or aggregator first; a human-opened studio session only if browser publishing is on (screenshot before Publish, stop on expiry); never a login typed by the agent; otherwise the manual pack

## Operations and verdict
- [ ] Proactivity: due items handled at session start; next action launched or scheduled every turn
- [ ] Warmup and distribution signals applied; real engagement only
- [ ] Cross-posted to the three platforms by default as platform cuts, each judged on its own metric at 7 days
- [ ] Comments prioritized, brands verified, short replies with one question and one expected action
- [ ] Cadence held, three episodes scripted ahead
- [ ] 24 h and 7 d metrics read from the agent's own access when it has it (read-only, never signing in), else screenshots; hook metric, first drop second and cause, end shape logged; diagnosis by curve shape, earliest drop first, after `scripts/dead-air.py` mapped the master (stem or voice-activity detection) against the curve, every time
- [ ] One element changed between episodes; verdict in revenue per episode and per hour
- [ ] Reports open with distance to the money goal

## Verdict
- Yes lines / total:
- Holes found, by severity:
- Fixes requested:
- Next version accepted only when blocking holes are closed and retested.
