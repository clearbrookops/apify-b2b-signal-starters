# Kit 3 — Weekly NIH SBIR/STTR & ClinicalTrials Biotech Lead Router (n8n + MCP)

Powered by **[NIH Grants & ClinicalTrials.gov v2 Biotech Funding Monitor](https://apify.com/clearbrookops/nih-clinicaltrials-biotech-funding-monitor)**.

---

## 3-Step n8n Setup

1. Import [`n8n-workflow.json`](n8n-workflow.json) in n8n (**Menu → Import from File**).
2. Add `APIFY_TOKEN` and `SLACK_WEBHOOK_URL` to your n8n environment variables.
3. Adjust `searchQuery` (e.g. `"oncology"`, `"gene therapy"`, `"CRISPR"`, `"proteomics"`) and `minGrantAmountUsd` in **Fetch Biotech Signals (Apify)**, then run.

---

## Copy-Paste MCP Prompts (Claude Desktop / Cursor)

Install [`mcp-config.json`](mcp-config.json), then ask:
1. *"Find commercial SBIR/STTR biotech startups that won `>$500K` NIH grants in `oncology` this fiscal year and rank them by `buyingIntentScore`."*
2. *"Pull recruiting Phase II/III industry-sponsored clinical trials in `multiple sclerosis` or `autoimmune`, and list sponsor names with public study contact emails."*
3. *"Draft a concise, tailored CRO outreach note for the top 3 newly funded biotech companies returned."*

---

## Sample Slack Lead Card Output

```text
Weekly High-Intent Biotech Signals (2 leads)

• [100pt · CLINICAL_TRIAL] Zenas BioPharma (USA), LLC — PHASE3 (990 pts)
  A Study of Orelabrutinib in Patients With Secondary Progressive Multiple Sclerosis
  Contact: Patient and Medical Information <clinicaltrialsinfo@zenasbio.com> · Official Record

• [98pt · NIH_GRANT] MYOSIN THERAPEUTICS INC. — $2,241,448 (R44)
  Phase 0/I dose escalation trial of MT-125 monotherapy in recurrent high-grade gliomas
  Contact: BROWNSTEIN, MICHAEL J · Official Record
```
