# Kit 2 — Weekly Competitor SaaS Pricing Diff Alerts (n8n + MCP)

Powered by **[SaaS Pricing & Plan Change Monitor](https://apify.com/clearbrookops/saas-pricing-plan-change-monitor)**.
Live public 27-vendor example: **[clearbrookops.com/pricing-radar.html](https://clearbrookops.com/pricing-radar.html)**.

---

## 3-Step n8n Setup

1. Import [`n8n-workflow.json`](n8n-workflow.json) in n8n (**Menu → Import from File**).
2. Add `APIFY_TOKEN` and `SLACK_WEBHOOK_URL` to your n8n environment variables.
3. Replace `targets` in **Fetch Pricing Diffs (Apify)** with your competitors' `/pricing` URLs and run once to capture the baseline.

---

## Copy-Paste MCP Prompts (Claude Desktop / Cursor)

Install [`mcp-config.json`](mcp-config.json), then ask:
1. *"Run the SaaS pricing monitor against `linear.app/pricing`, `supabase.com/pricing`, and `basecamp.com/pricing` and build a comparison table of free tiers, visible prices, and enterprise gates."*
2. *"Check these 5 competitor pricing URLs with `onlyChanges: true` and draft sales battlecard talking points for any price hikes."*
3. *"Which of these competitors advertise an annual discount vs. pure usage-based pricing?"*

---

## Sample Slack Digest Output

```text
Competitor SaaS Pricing Alert (1 vendor)

• [PRICE_CHANGED] Acme CRM
  Pricing updated: added [$19/mo, $49/mo], removed [$16/mo]; new tier [Scale].
  + Prices: $19/mo, $49/mo
  - Prices: $16/mo
  + Tiers: Scale
  Inspect Pricing Page
```
