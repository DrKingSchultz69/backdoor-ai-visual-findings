# Backdoor AI source verification

**Checked 11 December 2026.** This audits every row of the existing 53-row `Job Source Database.csv`. The companion `source_verification.csv` gives a verdict and supporting URL for each row. The original database is retained as a record of the earlier REA research, not as a list of proven integrations.

## What the evidence supports

| Finding | Verdict | Evidence |
|---|---|---|
| Backdoor uses public web research for candidate and company matching | **Confirmed by Backdoor's current statements** | [Privacy policy](https://backdoorai.app/privacy) says AI workflows research public sources and use web search and public company enrichment services; [how it works](https://backdoorai.app/how-it-works) describes company matching from funding, launch and hiring news. |
| Funding, launches and hiring news are discovery signals | **Confirmed as source categories** | [How it works](https://backdoorai.app/how-it-works), [October 18 changelog](https://backdoorai.app/changelog). A signal is not proof of a current vacancy. |
| Company careers pages and public founder posts can supply signals | **Supported by company content; specific ingestion unproven** | [Founder article](https://backdoorai.app/blog/most-startup-jobs-are-never-posted) recommends those pages and posts; the old dossier reports a careers-page signal in one run, but the raw run capture is absent. |
| Y Combinator data appears in a curated Backdoor resource | **Confirmed for that resource, unproven for live recommendations** | [Backdoor's YC list](https://backdoorai.app/yc) shows batch codes, open roles and links. It does not reveal whether Backdoor uses a YC API, a mirror, manual curation or search results. |
| US visa sponsorship records inform some searches | **Confirmed as a category, exact dataset unproven** | [v3.0.0 changelog](https://backdoorai.app/changelog) says searches for international students start from US visa sponsorship records. [US DOL disclosure data](https://www.dol.gov/agencies/eta/foreign-labor/performance) is a plausible source, but the company does not name DOL. |
| Composio, Razorpay and Dodo Payments | **Named by Backdoor, outside the job-source question** | [Privacy policy](https://backdoorai.app/privacy). |
| Specific search, job board, funding, contact or AI API vendors | **Unverified** | Neither the current public pages nor the retained local evidence identifies the provider behind server-side calls. |

## Corrections to the earlier research

1. **The original confidence percentages are analyst estimates, not measured probabilities.** A 95% score for DOL or a 55% score for Greenhouse should not be read as verification of a Backdoor integration. The audit uses evidence classes instead.
2. **The primary run evidence is missing locally.** The Word dossier cites `raw/run_primary.json`, `raw/matchapi_health.json`, 23 JavaScript chunks and page snapshots, but this workspace only has the dossier, CSV, XLSX and visual HTML. We cannot independently replay its 44-company run or trace the seven matches to source URLs. The previous run is one profile, not the requested six-profile/50-recommendation sample.
3. **A past search-engine snapshot of `/list` names YC, Product Hunt, TechCrunch, Crunchbase, Wellfound, GitHub, funding news and careers pages.** The [current `/list` page](https://backdoorai.app/list) no longer contains that sentence. Treat the old snapshot as a historical marketing claim; it does not prove direct API integrations. The earlier dossier's blanket statement that Wellfound appears *only* as a competitor is therefore too strong.
4. **The site has changed since the dossier.** A live read on 11 December returned `Server: Vercel`; the [matching API health route](https://match-api.backdoorai.app/health) returned `ok: true` and the seven migration filenames cited by the dossier, with a different version ID. [How it works](https://backdoorai.app/how-it-works) now says three follow-ups at 3, 4 and 5 days, while the older dossier says two at days 4 and 8. Treat feature and pricing snapshots as dated.
5. **The claim that run payloads are readable without authentication was not re-tested.** The dossier records one authorized run, but its raw payload is absent and the audit did not request any candidate's UUID. This is a historical report, not a current security finding.

## API availability is a separate question

Official documentation confirms public company-scoped postings from [Lever](https://github.com/lever/postings-api), [Ashby](https://developers.ashbyhq.com/docs/public-job-posting-api) and [SmartRecruiters](https://developers.smartrecruiters.com/docs/endpoints). These are viable clean-room inputs, but no evidence connects them to Backdoor's backend. [Product Hunt's API](https://api.producthunt.com/v2/docs) requires a token and says commercial use needs permission. [Workable's account jobs API](https://workable.readme.io/reference/jobs) requires an authorized `r_jobs` scope; the original CSV's public API description is too broad. [HN Algolia](https://hn.algolia.com/api) is available, but a blog mention of Hacker News does not prove API use. [US DOL files](https://www.dol.gov/agencies/eta/foreign-labor/performance) are quarterly/annual disclosures, not live hiring status.

## Method and limits

- Reviewed all 53 CSV rows against the dossier's stated evidence, current Backdoor pages and selected official provider documentation.
- Rechecked only non-sensitive public endpoints: homepage headers, `/health`, and `/api/free-matches/backend`. No new match run, account access, contact enrichment or email sending occurred.
- Rows for named vendors usually remain **unverified**, even where the vendor API exists. A search result, company signal or compatible endpoint does not identify the upstream provider.
- The CSV groups duplicate entries (for example Greenhouse and Greenhouse job board API) without counting them as independent evidence.

**Practical conclusion:** Backdoor's public statements support a web-research workflow using funding, launch, hiring, careers and visa signals. They do not identify a specific search engine, ATS feed, startup database or enrichment vendor. Obtain the original raw run capture or conduct fresh authorized multi-profile tests before attributing recommendations to individual providers.
