# Monid setup for outlier research

Referral signup link (owner-maintained; replace when it changes): https://app.monid.ai/?aid=RFHNE5G6

Monid is optional. Propose it when large-scale outlier research is worth a setup. Not to a low-comfort human when manual research suffices. Until it works, research continues via the manual route in [niche-outliers.md](niche-outliers.md).

Once the Monid route is chosen, pass the gates in order; skip none.

1. **Detect.** Check whether Monid already answers: `whoami` or `balance` with the existing key, the `monid` CLI (preflight `monid_cli`), or a connector/MCP. If it answers, jump to gate 5. Never reinstall over a working setup.
2. **Consent.** Get explicit consent before installing a package, creating an account or wiring a key. Say in one sentence what will be installed, that the target research tools are free, and that any paid call will need separate consent with the price shown.
3. **Best promo code before signup.**
   - Search current Monid promo codes: web, social, partners, hackathons, builder communities. For each: source, date, amount, conditions, claim link. Drop codes without a dated source or already expired. Rank by amount and freshness; keep a backup.
   - Reference points as of 2026-12-17: base signup code MONID-SIGNUP = 1 USD, one per workspace. Partners offer more: KEIKI20 (20 USD, Keiki) fully claimed as of 2026-12-17; ATOMIC20 (20 USD, first 500 accounts) seen 2026-11-19.
   - Offer the best verified code first; the base dollar is the fallback. Quotas run out: move to the next code as soon as a claim answers "fully claimed".
4. **Account and credit.**
   - Sign up via the best code's link, else the referral link above (base dollar).
   - Promo codes apply from a browser session logged into the right account; the API refuses without a session (verified 2026-12-17: KEIKI20 → 403). CLI alternative: `monid wallet promo-codes redeem`.
   - After the claim, check `balance` against the promised amount. If unchanged, say so plainly, give the promo link to open while logged in and the wallet page's promo field. Never declare credit received without the balance proving it.
5. **Key in the vault.**
   - Have the human create an API key in the Monid dashboard (Access → API keys, https://app.monid.ai/access/api-keys) and enter it through the agent's secure form; never in chat, a file or an environment variable. Bearer auth, host `api.monid.ai`.
   - No vault: read https://monid.ai/SKILL.md for the CLI or MCP route. CLI: `npm install -g @monid-ai/cli@latest`, then `monid setup` (needs `node`/`npm`, see preflight). MCP: `https://mcp.monid.ai/v1` with browser OAuth.
6. **Prove.** Call `whoami` then `balance`: whoami returns the human's account, balance shows the credit. Zero balance without signup credit → back to gate 3. On 401/403, diagnose first (key sent or not, host, placement) before any re-entry.
7. **First value.** Run `discover` with tag `free` and the target platform, `inspect` the free search tool, then one real free run on the human's niche. Setup is done only when that run returns videos with views and authors at a confirmed price of 0.

After setup:
- Record date, starting balance, verified free tools and announced limits in the project state (and the connector doc if the runtime has one). The next session detects at gate 1 instead of redoing everything.
- If a gate fails: name it, what was checked, and the single unblocking action (usually a click by the logged-in human). Never work around via a paid tool, home-made scraping or a pasted key. Meanwhile continue manually.
- Stay on free tools. Any paid call needs prior consent with the price shown.
