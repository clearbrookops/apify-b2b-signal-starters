# Kit 1 — Weekly ATS Hiring & Tech-Stack Diff Alerts (n8n + MCP)

Powered by **[Greenhouse, Lever & Ashby Jobs Scraper & Tech-Stack Diff](https://apify.com/clearbrookops/greenhouse-lever-ashby-jobs-scraper-tech-stack-diff)**.

---

## 3-Step n8n Setup

1. Import [`n8n-workflow.json`](n8n-workflow.json) in n8n (**Menu → Import from File**).
2. Add `APIFY_TOKEN` and `SLACK_WEBHOOK_URL` to your n8n environment variables.
3. Edit `targets` (e.g. `"greenhouse:stripe"`, `"ashby:linear"`, `"lever:turvo"`) and `stackFilter` in **Fetch ATS Diffs (Apify)**, then run.

---

## Copy-Paste MCP Prompts (Claude Desktop / Cursor)

Install [`mcp-config.json`](mcp-config.json), then ask:
1. *"Run the ATS hiring diff actor on `ashby:linear` and `greenhouse:discord`, filter out evergreen and no-agency roles, and summarize which teams are hiring `TypeScript` or `LLM/GenAI` engineers."*
2. *"Check `lever:turvo` and list any roles with exposed compensation ranges and `daysOpen > 30`."*
3. *"Compare the tech stacks between these 3 target accounts and draft a 2-sentence outreach angle for each."*

---

## Sample Slack Digest Output

```text
Weekly ATS Hiring & Tech-Stack Diff (3 signals)

• [NEW] Linear — Senior Product Engineer (Remote - US / Europe)
  Stack: TypeScript, React, GraphQL, PostgreSQL
  View Role
```
