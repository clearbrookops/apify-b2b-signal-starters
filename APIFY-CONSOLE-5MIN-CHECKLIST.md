# Apify Console 5-Minute Fix Checklist (Unblocks Store Search & 0-Run Friction)

> **Why `0` external runs happened (Root-Cause API Audit on Dec 3–5, 2026):**
> 1. Live API inspection showed all 3 actors had `categories: null/[]`, `seoTitle: null`, `seoDescription: null`, `exampleRunInput: { "helloWorld": 123 }`, `$0.01` actor-start fees (200× above Store peers), and Actor #3 had `description: null`.
> 2. Console Form UI mangled raw `"editor": "json"` `targets` into `2 1 3`, causing `DEFAULT_TARGETS` fallback not to fire (`0 boards`). Fixed by switching `targets` to clean `stringList` (`+ Add` rows) + URL support + fallback on invalid inputs across `apify-ats`, `apify-pricing-diff`, and `apify-biotech-signals`.

---

## Step 0: Push All 4 Updated Repos First (From Terminal)
```powershell
git -C projects/apify-ats push
git -C projects/apify-pricing-diff push
git -C projects/apify-biotech-signals push
git -C projects/apify-starters push
```

---

## Step 1: Actor #1 — `greenhouse-lever-ashby-jobs-scraper-tech-stack-diff` (`Pi3peP1NIJrumY0CI`)
- **Direct Console Links:** [Source](https://console.apify.com/actors/Pi3peP1NIJrumY0CI/source) · [Publication](https://console.apify.com/actors/Pi3peP1NIJrumY0CI/publication) · [Monetization](https://console.apify.com/actors/Pi3peP1NIJrumY0CI/monetization)
1. **Source → Build** latest commit (`main`).
2. **Input tab (clear cached `2 1 3` form state!):**
   - Click **JSON** view, verify it matches `["greenhouse:discord", "ashby:linear", "lever:turvo"]` (or click **Reset to default**), then switch back to **Form** view and confirm 3 clean string rows appear before clicking **Save & start** (1 Test Run).
3. **Publication tab:**
   - **Title:** `Greenhouse, Lever & Ashby Jobs Scraper & Tech-Stack Diff`
   - **Categories (pick 3–4):** `JOBS`, `LEAD_GENERATION`, `BUSINESS`, `MCP_SERVER` *(or `Job Platforms`, `Lead Generation`, `AI Agents / MCP` in Console UI)*
   - **SEO Title:** `Greenhouse, Lever & Ashby Jobs Scraper & Diff API | Apify`
   - **SEO Description:** `Scrape Greenhouse, Lever & Ashby job boards via direct JSON APIs. Extract 30+ tech-stack tags, filter ghost jobs, and track NEW/REPOSTED/REMOVED roles.`
   - **Example run input** *(replaces `{ "helloWorld": 123 }`!)*:
     ```json
     {
       "targets": ["greenhouse:discord", "ashby:linear", "lever:turvo"],
       "excludeEvergreen": true
     }
     ```
4. **Monetization tab (Pay-Per-Event):**
   - `apify-actor-start`: **`$0.00005`** *(down from `$0.01` — removes free-trial friction!)*
   - `apify-default-dataset-item` (`Job listing result`): **`$0.0015`** (`$1.50 / 1,000` jobs — matches top competitor `bovi`)

---

## Step 2: Actor #2 — `saas-pricing-plan-change-monitor` (`uRGBeiD01KmfGfYRj`)
- **Direct Console Links:** [Source](https://console.apify.com/actors/uRGBeiD01KmfGfYRj/source) · [Publication](https://console.apify.com/actors/uRGBeiD01KmfGfYRj/publication) · [Monetization](https://console.apify.com/actors/uRGBeiD01KmfGfYRj/monetization)
1. **Source → Build** latest commit (`main`).
2. **Input tab:** Click **JSON** view / **Reset to default** and verify **Form** view shows the 3 clean URL rows (`https://linear.app/pricing`, `https://supabase.com/pricing`, `https://basecamp.com/pricing`) before clicking **Save & start** (1 Test Run).
3. **Publication tab:**
   - **Title:** `SaaS Pricing & Plan Change Monitor — Competitor Diff Tracker`
   - **Categories:** `MARKETING`, `COMPETITOR_INTELLIGENCE`, `DEVELOPER_TOOLS`, `MCP_SERVER` *(or `Market Research`, `Automation`, `SEO & Analytics`)*
   - **SEO Title:** `SaaS Pricing & Plan Change Monitor — Competitor Tracker | Apify`
   - **SEO Description:** `Monitor competitor SaaS pricing pages automatically. Extract plan tiers, prices, and free/enterprise flags, and detect PRICE_CHANGED or TIER_CHANGED diffs.`
   - **Example run input** *(replaces `{ "helloWorld": 123 }`!)*:
     ```json
     {
       "targets": ["https://linear.app/pricing", "https://supabase.com/pricing", "https://basecamp.com/pricing"],
       "onlyChanges": false,
       "includeCopyChanges": true
     }
     ```
4. **Monetization tab (Pay-Per-Event):**
   - `apify-actor-start`: **`$0.00005`**
   - `apify-default-dataset-item` (`Pricing page checked`): **`$0.004`** (`$4.00 / 1,000` pages)

---

## Step 3: Actor #3 — `nih-clinicaltrials-biotech-funding-monitor` (`px6aMYmfmdXU9waUx`)
- **Direct Console Links:** [Source](https://console.apify.com/actors/px6aMYmfmdXU9waUx/source) · [Publication](https://console.apify.com/actors/px6aMYmfmdXU9waUx/publication) · [Monetization](https://console.apify.com/actors/px6aMYmfmdXU9waUx/monetization)
1. **Source → Build** latest commit (`main`), then run **1 Test Run** with default input.
2. **Publication tab:**
   - **Title:** `NIH Grants & ClinicalTrials.gov v2 Biotech Funding Monitor` *(fixes current uncapitalized `"Nih Clinicaltrials..."`)*
   - **Short Description (currently `null`!):** `Track newly funded NIH RePORTER SBIR/STTR biotech startups and ClinicalTrials.gov v2 recruiting industry trials via official US federal JSON APIs, scored by buying intent.`
   - **Categories:** `LEAD_GENERATION`, `OPEN_DATA`, `BIOTECH` / `RESEARCH`, `MCP_SERVER` *(or `Lead Generation`, `Government & Public Data`, `AI Agents / MCP`)*
   - **SEO Title:** `NIH Grants & ClinicalTrials.gov Biotech Funding Monitor | Apify`
   - **SEO Description:** `Extract NIH RePORTER SBIR/STTR grants and ClinicalTrials.gov v2 industry trials via official JSON APIs. Score biotech buying intent for CROs, sales, and n8n.`
   - **Example run input** *(replaces `{ "helloWorld": 123 }`!)*:
     ```json
     {
       "sources": ["nih_grants", "clinical_trials"],
       "searchQuery": "oncology",
       "minGrantAmountUsd": 350000,
       "nihFiscalYears": [2025, 2026],
       "sbirSttrOnly": true,
       "industrySponsorsOnly": true,
       "maxResultsPerSource": 20
     }
     ```
3. **Monetization tab (Pay-Per-Event):**
   - `apify-actor-start`: **`$0.00005`**
   - `apify-default-dataset-item` (`Biotech funding or trial signal`): **`$0.004`** (`$4.00 / 1,000` signals)
