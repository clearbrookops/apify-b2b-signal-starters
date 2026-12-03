# Apify B2B Signal Starters (n8n + MCP Kits)

Plug-and-play **n8n automation workflows** and **Claude Desktop / Cursor MCP configs** for all 3 zero-proxy B2B signal monitors by **[Clearbrook Ops](https://clearbrookops.com/tools.html)**.

Each starter kit uses **only 4 core built-in n8n nodes** (`Schedule Trigger` → `HTTP Request` → `IF` → `Code` → `HTTP Request` Slack/CRM webhook) — zero community plugins, zero headless browsers, and zero proxy costs.

---

## Included Kits

| # | Kit | Apify Store Actor | What It Automates | Est. Cost |
| :-: | :--- | :--- | :--- | :---: |
| 1 | [`1-ats-hiring-stack-alerts/`](1-ats-hiring-stack-alerts/) | [Greenhouse, Lever & Ashby Jobs Scraper & Tech-Stack Diff](https://apify.com/clearbrookops/greenhouse-lever-ashby-jobs-scraper-tech-stack-diff) | Weekly Slack alerts for **NEW / REPOSTED** roles matching your tech stack (excluding evergreen/ghost & `noAgency` posts). | **~$0.15/mo** |
| 2 | [`2-saas-pricing-diff-alerts/`](2-saas-pricing-diff-alerts/) | [SaaS Pricing & Plan Change Monitor](https://apify.com/clearbrookops/saas-pricing-plan-change-monitor) | Weekly PMM Slack battlecard alerts whenever a competitor changes plan prices, tiers, or packaging copy. | **~$0.16/mo** |
| 3 | [`3-biotech-nih-trials-lead-router/`](3-biotech-nih-trials-lead-router/) | [NIH Grants & ClinicalTrials.gov v2 Biotech Monitor](https://apify.com/clearbrookops/nih-clinicaltrials-biotech-funding-monitor) | Weekly BD lead router for newly funded commercial **NIH SBIR/STTR startups** and **Phase II/III industry trials** (`buyingIntentScore >= 70`). | **~$0.16/mo** |

---

## 60-Second n8n Import Guide

1. Open your n8n canvas → click **⋮ (Menu) → Import from File** and select any `n8n-workflow.json` from the folders above.
2. Set two environment variables in n8n (or swap directly into the HTTP Request headers/URL):
   - `APIFY_TOKEN` — your Apify API token (`Settings → Integrations` in Apify Console)
   - `SLACK_WEBHOOK_URL` — your Slack/Discord incoming webhook URL
3. Edit the target list inside the **Fetch Signals (Apify)** node (`targets` or `searchQuery`) and click **Execute Workflow**.

---

## 30-Second Apify MCP Setup (Claude Desktop / Cursor)

Paste the `mcp-config.json` from any folder into:
- **Claude Desktop (Windows):** `%APPDATA%\Claude\claude_desktop_config.json`
- **Claude Desktop (macOS):** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Cursor:** `~/.cursor/mcp.json` or `.cursor/mcp.json`

Or mount all 3 monitors at once via Apify's remote MCP server:

```json
{
  "mcpServers": {
    "clearbrook-b2b-signals": {
      "url": "https://mcp.apify.com/?tools=clearbrookops/greenhouse-lever-ashby-jobs-scraper-tech-stack-diff,clearbrookops/saas-pricing-plan-change-monitor,clearbrookops/nih-clinicaltrials-biotech-funding-monitor"
    }
  }
}
```

Restart Claude Desktop / Cursor and sign in via browser OAuth (or add `"headers": { "Authorization": "Bearer YOUR_APIFY_TOKEN" }`).

---

## Live Showcase & Support

- **Live Weekly SaaS Pricing Radar (27+ tools):** [clearbrookops.com/pricing-radar.html](https://clearbrookops.com/pricing-radar.html)
- **All Clearbrook Ops Tools:** [clearbrookops.com/tools.html](https://clearbrookops.com/tools.html)
- **Support / Custom Workflows:** [clearbrookops.com/support.html](https://clearbrookops.com/support.html) · `harsh@clearbrookops.com`
