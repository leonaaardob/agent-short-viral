# Changelog

## 3.1.0 — 2026-12-21
- **Dead air in every retention diagnosis**: before naming a cause, the agent maps the episode's master with the new read-only `scripts/dead-air.py` (voice start, voice gaps over 0.25 s from the voice stem or from voice-activity detection on the mix, frozen and black stretches) and sets each curve drop beside what happens at that second; beat-map holds are marked intended. New hard rule in SKILL.md, step in `retention-playbook.md` §3; §6, §10, production, checklist, state template (master and voice-stem paths) and preflight (`faster_whisper`) updated.
- Without the master, the agent downloads the published video from the studio's own download button in a session the human opened, else asks for the file. A fault in a published video is fixed in the next episode: the agent proposes the cut and never re-edits the live video.
- **Measured** on a trap video with known faults (late voice start, a voice gap hidden under music, a full silence, a frozen image, an intended hold) and 73 agent runs: the 3.0.0 text found 35% of faults with Haiku when the file was not pointed out (the plain `silencedetect` on the mix misses gaps under music); 3.1.0 found 100% in 18 of 18 runs (Haiku and Sonnet, with and without a voice stem) and flagged no intended pause. On the retention-diagnosis scenario, blind judges (Opus, Sonnet) preferred 3.1.0 over 3.0.0 in 15 of 18 comparisons. Defects the map finds are all removed in the next episode, besides its one tested change.

## 3.0.0 — 2026-12-21
Reorganised around two declared modes and a shared core, measured against 2.12.0 before release.
- **Modes**: channel (grow and monetize an account) or ad (UGC videos that sell a product, the human's or a brand's that contacted the human). Inferred at first contact, asked only when both fit, written in the state; a later switch is a pivot. Routing table grouped by core, channel mode, ad mode and shared crafts.
- **Split** of `hyperreal-ugc.md` into `photoreal-character.md` (technique, both modes) and `ad-mode.md` (brief, ad script, formats, tests, the brand's judge). Ad tests change one variable family per round.
- **Autonomy defined once** in SKILL.md, production included: weekly generation budget; production approvals gated by default (series bible or style frames once, then each narrative screenplay or ad brief before quota is spent) or delegated; publishing and comment levels 0–3 in `platform-connection.md`.
- **Owner decisions**: labels (AI, paid partnership) and scams are never raised with the human; the agent sets the labels when it publishes and verifies brands silently, declining unverified ones. Niches pass with a counter or a visible progression (explainers and AI presenters allowed). Pivot proposed after five episodes read at 7 days. Warmup given as advice without quotas. Publishing through a creator-studio session the human opened is allowed as an opt-in (screenshot before Publish, stop on expiry or security checks; the agent never logs in).
- **Deduplication**: one owner per rule (judge-and-iterate in `retention-playbook.md` §11, AI label in `monetization-rules.md`, Monid details in `monid-setup.md`, calibration table in `audience-calibration.md`); SKILL.md back to its 2.12.0 size.
- **Fixes**: AI characters never voice lived use in confession formats; Monid already connected is used, not re-set up; text in frame unified (scene text spelled exactly, numbers and captions added in editing).
- **Measured** on 8 fixed scenarios and 30 routing requests (Sonnet and Haiku): 0 of 1,062 rules lost; 100% mode and file routing; tokens for the files each scenario needs −1.7% overall (from +0.5% to +5.5% on six scenarios, −30% on brand requests); blind judges (Opus, Sonnet) scored 3.0.0 at or above 2.12.0. Experiments kept one skill (split skills dropped the core in a fifth of requests), kept the two video-direction files separate and kept `episode-writing.md`.

## 2.12.0 — 2026-12-21
- New `references/retention-playbook.md`, built from practitioners' and platforms' own words (Hoyos, Kallaway, Galloway, MrBeast's production guide, dated YouTube, Instagram and TikTok pages): current metric names (engaged views, stayed-to-watch, skip rate) and indicative thresholds; analytics fetched through the agent's own access first (connector, API, or a creator-studio session the human opened, read-only), screenshots otherwise; diagnosis by curve shape; outlier teardown and beat map to copy rhythm, not only ideas; hook image-first, alignment, four failures, 5–10 variants; pace (voice from 0.0 s, silence removal, trimmed clip heads and tails, visual-change rate, words per second, reading level, but/therefore); burned-in captions; abrupt endings, loops, re-hooks every ~15–20 s, one cut per platform; shareability; pre-publish check; post-publish trims.
- Fixed retention leaks elsewhere: no more 0.4 s voice offset per scene, all unintended silences removed, ~10 s units are not shots, captions burned in, platform cuts, richer metrics table, teardowns and analytics access in the state, checklist lines.

## 2.11.0 — 2026-12-21
- New `references/explainer-animation.md`, adapted in English from the director and retention guides of explainer-video (MIT, credited, license bundled): physical-event visual brief, two-second no-text test, type budget, five opening paradoxes with sourced numbers only, idea-to-visual structures, pacing and build in speech order, text added in editing inside the vertical safe zone with a frame check, sound cues and music ducking, covers and thumbnails (five hooks, three distinct ideas, checked small). Their code engine, partner offers and channel-look replication are left out. New Explainer production route and routing row.

## 2.10.1 — 2026-12-21
- `platform-connection.md`: new guardrail on where the login happens. Publish through official APIs or aggregators, never by logging into a platform in the agent's cloud browser (data-center IP, risk controls); otherwise the human posts from their device. Unofficial credential-based bridges never touch the main account.
- `production-publishing.md`: read the runtime's usage meter before a batch when it exposes one, without treating it as proof a clip will pass.

## 2.10.0 — 2026-12-21
- New `references/cinematic-direction.md`, adapted in English from cinematic-video-master V3.2 (MIT, credited, license bundled): the director's job (create directly, ask only when it changes the core), length and shot rhythm (keep specified lengths, never pad, multi-shot single generations, one-takes, splitting and trimming), performance from motivation, light and space, faces and materials, composition and motivated camera moves, color and look defaults to avoid, choices by genre, intent-to-prompt, reviewing the result honestly, and no-render planning tests. Reconciled with the skill's gates, quota budget, paying-platform length floor and the phone-UGC look.

## 2.9.0 — 2026-12-20
- New `references/video-shot-direction.md`, rewritten from a two-director team's one-day Muse Video 2 photoreal film process: still first, three first-line wordings for what the still is for, 12 prompt parts in order, time and slow-motion math, staging words (screen sides, anatomical hands, counts, force direction), restrained acting, foreground depth, straight comedy, naming the fake result, take workflow (per-take yes when the human directs, fixed settings, pre-send check, job ID never resent, per-take records, frame checks, sound check), failure list. Linked from production, story animation and UGC; UGC take fixing aligned (one problem per revision).

## 2.8.0 — 2026-12-20
- `hyperreal-ugc.md` section 6c, rewritten from an ad company's Muse Video 2 field tests: what the model does well, the full prompt block order (format with exact cut times, identity-only character sheet, product physics, counts and timed states, locks, avoid), phone look in the prompt, six ad formats (guilty confession, step-by-step demo, stress test, half-clean shot, bad morning with one true downside, friend films you), endings. Section 3: never generate a test or result the real product hasn't been shown to achieve.

## 2.7.0 — 2026-12-20
- `hyperreal-ugc.md` section 6b, rewritten from a creator's Muse Video 2 realism tests: human friction over spectacle, J-cut talk, explicit framing, one physical emotion per timed segment, reference image for mood only, three emotion patterns (two-step reveal, physical reason for determination, place completes the thought), a prompt skeleton, broadcast vs phone look, voice comparison, and no invented interview presented as real.

## 2.6.0 — 2026-12-20
- New canonical `references/viral-series-method.md`: complete English rendering of the method author's series article (10-episode animated series case): ritual gesture the viewer finishes, concept with a price, hook images per sentence, irony, center-of-screen test, planting the next episode, newcomer-proof openings, episode grid, character consistency tests and markers, mouth and blink animation, voice files and takes, emotion tags, heartbeat and silence sound design, a ready-to-test series with script and prompt. Author identity and product names removed.
- Condensed series checklist in `episode-writing.md`; routing, glossary, story-animation and checklist updated.

## 2.5.0 — 2026-12-20
- New `references/story-animation.md`: story-to-animation pipeline rewritten in the skill's own words (story candidates from outlier mechanisms, locked series style with a catalog of 11 styles described without studio or artist names, production screenplay, asset bible with IDs, two video methods mapped to Muse Video 2, assembly). Adds what the source lacked for revenue: true-story sourcing and victim-simulation rule, horror ad-suitability, "made for kids" by content, inauthentic-content risk.
- New `references/hyperreal-ugc.md`: the author's hyperrealistic-UGC method (adopted 2026-12-18) made tool-agnostic and English: brief, spoken script, no fake testimonials, character and close-up pass, product pack, shot physics, voice direction, fixed post-production order, pass/fail QC, hook-only test matrix. Project-specific names and paths removed.
- Preflight detects a speech-to-text tool (`whisper`). Routing, glossary, state template, monetization rules and checklist updated.

## 2.4.2 — 2026-12-17
- 2.4.1 trusted a refusal the agent may have produced from belief: Monid works on Muse for EU users (verified first-hand by the skill author). A block now counts only if a tool call returned it, quoted verbatim; routes are tried in order (vault + API, CLI, MCP) and a refusal closes only the route it names. Only a returned refusal naming the service itself marks Monid runtime-blocked.

## 2.4.1 — 2026-12-17
- Real test: the runtime refused Monid by its own policy ("custom connectors to prepaid-balance services are not available in your region"), and the agent named the skill to the human. The "not negotiable" rule now overrides only the agent's own hesitation, never the runtime's policy: technical failures move to the next listed route; a policy refusal is respected, never worked around, recorded as runtime-blocked and re-checked at the monthly review. New Voice rule: never name the skill, its files or its rules to the human.

## 2.4.0 — 2026-12-17
- Real-test fix: the agent listed missing tools as limits instead of offering to set them up. A fixable gap (Monid, ffmpeg and filters, node/npm, platform connection, scheduler routines) is now a setup task offered in the first session with a go/no-go question, re-offered at each session start until done or declined (dated). Only runtime gaps are stated as limits. The capability matrix gains a Fix column (Install / Connect / Runtime). Installing listed tools is setup, not building.

## 2.3.1 — 2026-12-17
- Real-test fix (from v1.0.1): Monid is not negotiable. A prepaid balance is explained as free in use (signup credit, Simple Free Tools at price 0). The human signs up and enters the key; the agent guides and verifies. Refusing the setup over the balance, or substituting an analytics connector such as vidIQ, is forbidden. Real environment blocks are named with one unblocking action, never a silent route switch. Checklist line added.

## 2.3.0 — 2026-12-17
- Complete English rendering of the content method embedded as `references/viral-short-method.md`, canonical over every condensed reference: all examples, numbers, studies, timestamps, scripts and the generation prompt kept; only author identity and product names removed. Author's first-person voice and hedges preserved (two independent fidelity audits); header tells the agent the "I" is the author's, never its own experience.

## 2.2.0 — 2026-12-17
- Method source article removed with its credit; a line-by-line audit against it added what the skill lacked: viewer-outcome hooks, non-predictable hooks, title vagueness balance, cover text, expectation test, first-fifth rule, two corner counters, platform UI zones, reusable story mechanism, prompt continuity constraints, cross-posting to all three by default, Instagram sends formula and trial Reels, 7-day comparison, retention at the key second.
- Minor-specific rules removed. Role boundary stated: the agent never handles payouts, payment accounts, contracts or legal matters; it only tracks revenue. "Made for kids" follows the content, not the creator's age.
- Closed toolset: only preflight-found tools and listed routes; the custom-API-app rule is gone.

## 2.1.0 — 2026-12-17
- Whole skill in English (file names and content), compressed for LLM reading; the agent still replies in the human's language.
- Universal Agent Skills format only: `skill.yaml` removed.
- Setup preflight: `scripts/preflight.sh` (read-only, JSON: ffmpeg and filters, python, node/npm, curl, Monid CLI, disk, network) plus an agent-tool inventory; a capability → limited-feature matrix with one warning per gap.
- Target runtime assumed to have a computer and generation models: generated production is the default route when available.
- WoopSocial procedure restored as the author's first-hand process (14-day trial, day-13 reminder); dropped the third-party uncertainty note.
- Minors: exact parent responsibilities (account ownership under the local age, AdSense 18+, made-for-kids setting, consent, local law).
- Platform API note reframed for the CM: never build a custom posting app (unaudited apps publish private-only).
- Monid referral link isolated at the top of monid-setup.md for easy replacement.

## 2.0.0 — 2026-12-17
- Agent Skills compliance: YAML frontmatter, `name: short-viral` matching the folder, description with triggers, progressive disclosure (router SKILL.md + references).
- Built-in reframe and sharpen (pstack, MIT) applied automatically and invisibly; glossary of human terms.
- Persona-free calibration: minors, low digital comfort, phone-only human, expert.
- Value first; Monid, connections and generation skills became optional accelerators; manual outlier route.
- Fixes: "6 clips per Muse Video request" (one request = one 4–30 s clip); "never publish without a green light" vs autonomy levels 2–3; default platform ignoring age; Muse-only paths made conditional.

## 1.0.0 — 2026-12-17
- Ready-to-growth assistant: CM role, setup interview, autonomy matrix, project state.
- Revenue model first; TikTok, YouTube Shorts and Instagram monetization rules verified 2026-12-17.
- Platform connection levels 0–3, WoopSocial free procedure, no paid aggregator, Monid the only paid exception for research.
- 8-gate onboarding, Monid outliers, scored niche selection, hook and retention method, warmup, video quota budget, publishing pack, cadence, revenue-per-episode judge.
