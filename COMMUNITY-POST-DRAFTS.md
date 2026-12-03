# Community Breakdown Drafts (Anti-Spam, Text-First)

> **Rule:** Never drop raw external links from a `<30`-day Reddit/HN account (`r/shopify` removes `<30d` accounts; HN cooldown blocks raw promo links). Post pure technical value first — only share the GitHub starter repo / live tool URL if someone asks in comments, OR post in `community.n8n.io` once trusted.

---

## Draft 1 — `r/n8n` / `community.n8n.io` (4-Node Zero-Proxy Signal Pipeline)

**Title:** `How I replaced brittle Playwright job/pricing scrapers in n8n with 4 core nodes (JSON APIs + stateful diff)`

**Body:**
Most n8n workflows that track competitor hiring or SaaS pricing pages fail for the same two reasons:
1. Headless browser nodes time out or get blocked by cookie banners.
2. Every run re-alerts on the exact same 50 unchanged items instead of only telling you what changed.

Here's the lightweight pattern I've been using with just 4 built-in n8n nodes (zero community packages):

1. **Schedule Trigger** (Monday 8:00 AM)
2. **HTTP Request (POST)** hitting direct public JSON feeds or structured diff endpoints (e.g., Greenhouse `boards-api.greenhouse.io`, Lever `api.lever.co`, Ashby `api.ashbyhq.com`, NIH RePORTER v2, ClinicalTrials v2, or stripped HTML pricing parsers) with stateful snapshot comparison enabled.
3. **IF node** filtering out noise *before* Slack/CRM formatting:
   - For hiring: `changeType` in `["NEW", "REPOSTED"]` AND `noAgency === false` AND `evergreen === false` (skips "General Application" ghost listings).
   - For pricing: `changeType !== "UNCHANGED"` (ignores cookie/CSS changes, only fires on real price or tier shifts).
4. **Code node** grouping up to 10 changes into one clean digest message → **Slack / Discord webhook**.

Running this weekly across ~10 target companies takes <5 seconds and pennies in compute because there's no Chromium spinning up.

Happy to share the clean importable n8n JSON templates (MIT, 4 core nodes) if anyone wants them to adapt for their own targets.

---

## Draft 2 — `r/ProductMarketing` (Live Pricing Diff Methodology — Zero Link)

**Title:** `Tracked 27 B2B SaaS /pricing pages automatically — why 90% of website monitors create false-positive noise`

**Body:**
When competitive intel teams try to monitor competitor pricing pages with generic visual diff or page-hash tools, they usually turn off alerts within two weeks because of false positives:
- Cookie consent banners, A/B test script hashes, and footer copyright updates trigger alerts.
- Actual meaningful shifts (quietly dropping a `$0` tier, changing annual discount wording, adding a new `Scale` tier, or moving usage limits) get buried.

What actually works cleanly in a weekly automated pipeline:
1. Strip `<script>`, `<style>`, `<nav>`, and `<footer>` before hashing or parsing.
2. Extract normalized currency prices (`USD`/`EUR`/`GBP`), plan tier headings (`Free`, `Starter`, `Pro`, `Team`, `Enterprise`), and boolean packaging flags (`hasFreeTier`, `hasEnterpriseTier`, `hasAnnualDiscount`, `hasUsagePricing`, `hasFreeTrial`) separately from raw copy.
3. Classify diffs into 3 tiers: `PRICE_CHANGED`, `TIER_CHANGED`, or `COPY_CHANGED` (so PMMs can mute `COPY_CHANGED` if they only want headline price/tier moves).

We put together a lightweight MIT-licensed n8n + MCP workflow pattern for this. Curious how other PMMs here track competitor packaging shifts without manually screenshotting pages every month?
