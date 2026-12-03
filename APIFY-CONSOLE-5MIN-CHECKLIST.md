# Apify Console 5-Minute Fix Checklist (Unblocks Store Search & 0-Run Friction)

> **Why `0` external runs happened (Root-Cause API Audit on Dec 3, 2026):**
> Live API inspection showed all 3 actors had `categories: null/[]`, `seoTitle: null`, `seoDescription: null`, `exampleRunInput: { "helloWorld": 123 }`, `$0.01` actor-start fees (200× above Store peers), and Actor #3 had `description: null`. Code + READMEs + memory bounds are now fixed locally — push the repos and apply these exact Console fields once (`~5 mins total`).

---

## Step 0: Push All 4 Repos First (From Terminal)
*(Create empty GitHub repo `clearbrookops/apify-b2b-signal-starters` first, then run:)*
```powershell
git -C projects/apify-ats push
git -C projects/apify-pricing-diff push
git -C projects/apify-biotech-signals push
git -C projects/clearbrookops-site push
git -C projects/apify-starters remote add origin https://github.com/clearbrookops/apify-b2b-signal-starters.git
git -C projects/apify-starters push -u origin main
```

---

## Step 1: Actor #1 — `greenhouse-lever-ashby-jobs-scraper-tech-stack-diff`
1. **Source → Build** latest commit (`main`), then run **1 Test Run** with default input (auto-updates `exampleRunInput` away from `{ "helloWorld": 123 }`).
2. **Publication tab:**
   - **Title:** `Greenhouse, Lever & Ashby Jobs Scraper & Tech-Stack Diff`
   - **Categories (pick 3–4):** `JOBS`, `LEAD_GENERATION`, `BUSINESS`, `MCP_SERVER` *(or `Job Platforms`, `Lead Generation`, `AI Agents / MCP` in Console UI)*
   - **SEO Title:** `Greenhouse, Lever & Ashby Jobs Scraper & Diff API | Apify`
   - **SEO Description:** `Scrape Greenhouse, Lever & Ashby job boards via direct JSON APIs. Extract 30+ tech-stack tags, filter ghost jobs, and track NEW/REPOSTED/REMOVED roles.`
3. **Monetization tab (Pay-Per-Event):**
   - `apify-actor-start`: **`$0.00005`** *(down from `$0.01` — removes free-trial friction!)*
   - `apify-default-dataset-item` (`Job listing result`): **`$0.0015`** (`$1.50 / 1,000` jobs — matches top competitor `bovi`)

---

## Step 2: Actor #2 — `saas-pricing-plan-change-monitor`
1. **Source → Build** latest commit (`main`), then run **1 Test Run** with default input.
2. **Publication tab:**
   - **Title:** `SaaS Pricing & Plan Change Monitor — Competitor Diff Tracker`
   - **Categories:** `MARKETING`, `COMPETITOR_INTELLIGENCE`, `DEVELOPER_TOOLS`, `MCP_SERVER` *(or `Market Research`, `Automation`, `SEO & Analytics`)*
   - **SEO Title:** `SaaS Pricing & Plan Change Monitor — Competitor Tracker | Apify`
   - **SEO Description:** `Monitor competitor SaaS pricing pages automatically. Extract plan tiers, prices, and free/enterprise flags, and detect PRICE_CHANGED or TIER_CHANGED diffs.`
3. **Monetization tab (Pay-Per-Event):**
   - `apify-actor-start`: **`$0.00005`**
   - `apify-default-dataset-item` (`Pricing page checked`): **`$0.004`** (`$4.00 / 1,000` pages)

---

## Step 3: Actor #3 — `nih-clinicaltrials-biotech-funding-monitor`
1. **Source → Build** latest commit (`main`), then run **1 Test Run** with default input.
2. **Publication tab:**
   - **Title:** `NIH Grants & ClinicalTrials.gov v2 Biotech Funding Monitor` *(fixes current uncapitalized `"Nih Clinicaltrials..."`)*
   - **Short Description (currently `null`!):** `Track newly funded NIH RePORTER SBIR/STTR biotech startups and ClinicalTrials.gov v2 recruiting industry trials via official US federal JSON APIs, scored by buying intent.`
   - **Categories:** `LEAD_GENERATION`, `OPEN_DATA`, `BIOTECH` / `RESEARCH`, `MCP_SERVER` *(or `Lead Generation`, `Government & Public Data`, `AI Agents / MCP`)*
   - **SEO Title:** `NIH Grants & ClinicalTrials.gov Biotech Funding Monitor | Apify`
   - **SEO Description:** `Extract NIH RePORTER SBIR/STTR grants and ClinicalTrials.gov v2 industry trials via official JSON APIs. Score biotech buying intent for CROs, sales, and n8n.`
3. **Monetization tab (Pay-Per-Event):**
   - `apify-actor-start`: **`$0.00005`**
   - `apify-default-dataset-item` (`Biotech funding or trial signal`): **`$0.004`** (`$4.00 / 1,000` signals)
