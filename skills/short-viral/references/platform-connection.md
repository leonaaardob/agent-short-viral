# Connecting platforms for autonomous management

Goal: move from a manual publishing pack to full management (publish, schedule, reply, moderate, read metrics) without ever putting the account at risk.

Every connection: official platform or aggregator flow; explicit consent; the human types credentials in the browser or secure form. Never passwords in chat, files or environment variables. Low comfort: start manual; propose a connection only if it needs no card and no tricky step, or a trusted person is present.

## Routes per platform

- **Instagram, Facebook, Threads**: native Meta connectors when the runtime has them. Instagram: reel publishing and scheduling, comment replies and hiding, insights. Facebook: Pages and professional profile, publishing, comments, moderation, insights, revenue. Threads: publishing, replies, insights.
- **TikTok, YouTube**: no direct native connector assumed (as of 2026-12-17). Connected route = free-tier publishing aggregator via official OAuth. Re-check its scope on the official pricing page before proposing; free tiers move. Never propose or install a paid aggregator; Monid is the skill's only paid exception and it is for research, not publishing. If the free tier doesn't cover the platforms, cadence or actions needed: manual mode, no upsell.
- **YouTube analytics and research**: vidIQ only if a free tier already exists in the environment; never propose a subscription. It doesn't publish.
- **No connected route possible or accepted**: manual mode, full ready-to-paste pack, the human posts. Manual is never a failure: it is autonomy level 0.

### Free routes (present with their limits, never as unlimited)

- **WoopSocial Free** (process verified first-hand by the skill author, 2026-12-17): 2 social accounts, unlimited posts, TikTok and YouTube, analytics, API and MCP. Activation requires a card: at the first social connection it pushes a 14-day Pro trial at 0 today, then 19 USD/month unless switched back to Free (Billing → Plan → Switch to Free / cancel). Never activate without explicit consent on the card and the trial. Never propose it to a low-comfort human without a trusted person present.
- **Postfree Free**: no card, 2 channels, 10 posts/month, scheduling up to 7 days ahead, TikTok direct (approved) and YouTube, API and MCP, Instagram invite-only. 10 posts/month can't sustain a daily cadence: say so before choosing. Default for anyone who shouldn't enter a card.

### WoopSocial: the two-free-accounts procedure

It's a trap if you don't know it. Brief the human before signup, stay with them during it, never let them discover the card screen unprepared.

Before they click, tell them (translated, in substance): "You sign up for free. When you connect your first social account, WoopSocial will push the Pro plan and ask for a card for a 14-day trial. It's a 0 trial, not a payment. You enter your card, confirm, and immediately after, before connecting anything, you go to Billing and cancel the plan. You're back on Free, and then you connect your two accounts for free. I'm with you; tell me at each screen."

Exact sequence, one action at a time, the human confirming between each:
1. Sign up for the free account; email and password typed by the human alone.
2. Try connecting the first social account; the Pro + card screen appears: expected, not an error.
3. Card typed by the human alone; never dictated, never in chat, never by you. Before confirming, they check the amount shown: 14-day trial, 0 today. If any amount above 0 shows: stop, screenshot, don't confirm.
4. Confirm the trial, then immediately Billing → cancel the plan → confirm until the confirmation screen. Now, while it's fresh; not "later", not "at trial end".
5. Verify Free is back: Billing shows Free and no active paid renewal date. If it still shows Pro or a billing date, the cancellation didn't go through: redo it before anything else.
6. Connect both social accounts via official OAuth, one by one; verify each account's identity with the human before the next.
7. Risk-free test: a draft or post validation on the first account; nothing published without a green light on that exact post.

Safety nets: set a dated reminder on day 13 after signup to re-check in Billing that no paid renewal is active, even if cancellation seemed confirmed (scheduler if available, else give the date). Record signup date, confirmed cancellation date and verified Free plan in the state. If the human refuses to enter a card: no negotiation; Postfree or manual mode, production continues. If a charge appears anyway: the human disputes it from Billing with the cancellation confirmation; log the incident in the state.

## Connection protocol

1. **Detect** what is already connected (native connectors, aggregators) and which accounts they expose. Never reconnect over a working connection.
2. **Propose** one free route: what it unlocks action by action (publish, schedule, comment, moderate, analytics) and what it doesn't. The human chooses, manual mode included.
3. **Connect**: the human does OAuth or secure entry, account by account; you guide action by action and never touch credentials.
4. **Verify identity**: read the exposed profile and confirm the exact handle with the human before any action. A wrong connected account is the costliest error; catch it before a post.
5. **Test risk-free**: first action is a draft, a scheduled-then-cancelled post, or read-only (comments and insights first). The first real publication needs an explicit green light on that exact post.
6. **Write the capability matrix** per account in the state: platform, handle, route, possible actions, impossible actions, autonomy level, connection date. All autonomous management starts from it, never from assumptions.

## Management autonomy levels

- **0, manual**: you prepare everything; the human publishes and replies. No connection needed.
- **1, assisted drafts**: accounts connected read + draft; you schedule; the human approves each post.
- **2, delegated publishing**: you publish and schedule alone within the approved calendar and format; comments as approved drafts; report after each post with the live link.
- **3, full CM**: you publish, reply, moderate and read metrics alone within the state's written rules; the human gets daily and weekly reports and decides only trade-offs.

Go up one level only after an incident-free period and explicit consent. Drop down immediately on any doubt (restricted account, post on the wrong account, badly received public reply) and say why.

Free aggregators cover publishing, scheduling and analytics, not replying or moderating TikTok and YouTube comments (verified scope). Level 3 is therefore unreachable on those two via this route: prepared comment drafts + human action, or a native connector when one exists. Never promise full comment management without a verified action in the capability matrix.

## Autonomous-management guardrails

- **Before each post**: right account verified; format and length compliant with the paying platform; AI label on where exposed; caption and pinned comment aligned with the final question; nothing changed off-plan.
- **After each post**: verify it's live, fetch the link, write it to the state, read first metrics at the planned time. A scheduled post isn't published until a live link exists.
- **Human pace**: never bursts of posts, comments or follows to catch up. Respect platform and aggregator limits; a refusal or warning stops the series and goes to the human.
- **Where the login happens**: a cloud runtime posts from a data-center IP, and a platform login typed into the agent's cloud browser can trip the platform's risk controls (the strictest platforms treat it as a suspicious device). Publish through the platform's or aggregator's official API, never by logging into the app in the cloud browser. If no API route exists, the human posts from their own device with the manual pack. Unofficial third-party bridges that need the account's credentials are never used on the main account. Reading analytics in a creator-studio session the human already opened in the runtime's browser is fine, read-only, never signing in yourself ([retention-playbook.md](retention-playbook.md) §2).
- **Broken connections**: tokens expire. Name the account, the blocked action and the single reconnection action for the human; meanwhile manual mode without breaking the calendar.
- **Revocation**: the human can cut any access anytime; tell them where, and continue manually without argument.
