import csv
from pathlib import Path
import markdown

root = Path(__file__).parent
rows = list(csv.DictReader((root / 'Job Source Database.csv').open(encoding='utf-8-sig', newline='')))
assert len(rows) == 53

home = 'https://backdoorai.app/'
how = 'https://backdoorai.app/how-it-works'
blog = 'https://backdoorai.app/blog/most-startup-jobs-are-never-posted'
change = 'https://backdoorai.app/changelog'
privacy = 'https://backdoorai.app/privacy'
yc = 'https://backdoorai.app/yc'
dossier = 'Backdoor AI Research - Full Report.docx'

checks = {
  1: ('first-party category', home, 'Backdoor says it reads the candidate public LinkedIn profile; this does not establish a LinkedIn API integration.'),
  4: ('curated resource only', yc, 'Backdoor publishes a YC hiring sheet; its live recommendation feed and acquisition method are not established.'),
  5: ('curated resource only', yc, 'YC batch and role fields appear in Backdoor curated material; exact directory or API mechanism is unknown.'),
  11: ('suggested signal only', blog, 'Backdoor names Hacker News as a place to watch launches; no proof it queries Who Is Hiring.'),
  12: ('historical marketing claim only', 'https://backdoorai.app/list', 'An older indexed version named Crunchbase; current page does not; no API or record-level attribution.'),
  16: ('unverified provider', yc, 'YC appears in Backdoor material, but this community mirror is not identified as the source.'),
  17: ('suggested signal only', blog, 'Product Hunt is named as a launch signal; direct API integration is unproven.'),
  18: ('historical marketing claim only', 'https://backdoorai.app/list', 'An older indexed version named TechCrunch; current page does not; record-level attribution is absent.'),
  19: ('unverified provider', how, 'A funder name in a funding item does not prove scraping venture-capital portfolio pages.'),
  20: ('unverified provider', yc, 'Incubator metadata can be found through web research; no directory integration identified.'),
  28: ('first-party category', how, 'Company careers pages fit the stated hiring-news workflow; old dossier reports one match citing a careers page, raw capture missing.'),
  29: ('suggested signal only', blog, 'Founder posts are suggested as hiring signals; automated LinkedIn ingestion is unproven.'),
  30: ('user-supplied input only', change, 'Changelog confirms user-supplied X screenshots can be read; no X feed/API integration proven.'),
  32: ('suggested signal only', 'https://backdoorai.app/blog/how-to-land-interviews-at-early-stage-startups', 'GitHub appears in job-search advice; company engineering-activity ingestion is unproven.'),
  33: ('first-party category', how, 'Backdoor explicitly says it uses fresh funding news; individual publisher or news API unknown.'),
  34: ('first-party category; dataset unproven', change, 'Backdoor names US visa sponsorship records; it does not name DOL as the source.'),
  35: ('first-party category; vendor unproven', privacy, 'Backdoor names web search subprocessors; neither Google, Bing nor Serper is identified.'),
  48: ('first-party category; vendor unproven', how, 'News is a stated input; NewsAPI and GDELT are not named.'),
  53: ('historical observation; raw absent', dossier, 'Dossier reports an authorized run payload. Its raw file is absent, and no candidate UUID was retested.'),
}

api_docs = {
  21: 'https://developers.greenhouse.io/job-board.html',
  22: 'https://github.com/lever/postings-api',
  23: 'https://developers.ashbyhq.com/docs/public-job-posting-api',
  24: 'https://workable.readme.io/reference/jobs',
  27: 'https://developers.smartrecruiters.com/docs/endpoints',
  34: 'https://www.dol.gov/agencies/eta/foreign-labor/performance',
  49: 'https://api.producthunt.com/v2/docs',
  50: 'https://hn.algolia.com/api',
  51: 'https://developers.greenhouse.io/job-board.html',
  52: 'https://github.com/lever/postings-api',
}

duplicates = {42: 12, 49: 17, 50: 11, 51: 21, 52: 22}
for i, row in enumerate(rows, 1):
    verdict, evidence, reason = checks.get(i, ('no evidence of Backdoor use', '', 'The original CSV gives no direct, source-specific evidence for this integration.'))
    if i == 3:
        verdict, evidence, reason = ('historical marketing claim only', 'https://backdoorai.app/list', 'An older indexed /list page named Wellfound; current page does not. The dossier also treats it as a competitor. No feed or API use proved.')
    if i == 24:
        reason = 'No Backdoor evidence. The documented Workable account jobs API requires an authorized r_jobs scope; the original CSV overstates public access.'
    if i == 49:
        verdict, evidence, reason = ('suggested signal only', blog, 'Duplicate of Product Hunt. Official API needs a token and restricts commercial use; no Backdoor API use proven.')
    if i in (50, 51, 52):
        verdict, evidence, reason = ('duplicate; use unverified', api_docs.get(i, ''), f'Duplicate of row {duplicates[i]}; API availability does not prove Backdoor use.')
    if i == 42:
        verdict, evidence, reason = ('duplicate; historical claim only', 'https://backdoorai.app/list', 'Duplicate of Crunchbase row 12; older indexed marketing statement only.')
    if i in (21, 22, 23, 27):
        verdict, evidence, reason = ('API available; Backdoor use unverified', api_docs[i], 'Official company-scoped posting API exists; no Backdoor request or source attribution identifies it.')
    row['verification_status'] = verdict
    row['verification_reason'] = reason
    row['verification_evidence_url'] = evidence
    row['official_api_docs_checked'] = api_docs.get(i, '')
    row['duplicate_of_row'] = duplicates.get(i, '')
    row['verified_on'] = '2026-12-11'

with (root / 'source_verification.csv').open('w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f'Wrote {len(rows)} audited rows')

body = markdown.markdown((root / 'SOURCE_VERIFICATION.md').read_text(encoding='utf-8'), extensions=['tables'])
page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Backdoor AI source verification</title><style>body{font:16px/1.6 system-ui,sans-serif;max-width:960px;margin:40px auto;padding:0 20px;color:#17231f;background:#f5f5ef}h1,h2{line-height:1.2}a{color:#146c55}table{border-collapse:collapse;width:100%;background:white}th,td{border:1px solid #dce1d8;padding:10px;text-align:left;vertical-align:top}th{background:#eaf1e8}code{background:#eaf1e8;padding:2px 4px}li{margin:8px 0}</style></head><body><p><a href="index.html">← Visual findings</a> · <a href="source_verification.csv">53-row audit CSV</a></p>'''+body+'</body></html>'
(root / 'SOURCE_VERIFICATION.html').write_text(page, encoding='utf-8')
