# GovCon recompete kit: expiring contracts, SAM.gov opportunities and federal awards

A Python toolkit for government contractors, from datasets kept by [SpecStream](https://specstream.ai/?src=gh-govcon-kit), the live web data engine: the federal prime contracts that expire soon under your NAICS code with their incumbents, the open SAM.gov solicitations you can bid today, and who won the awards in your code. Each row links to its record on USAspending.gov or SAM.gov.

| Dataset | Size on December 2, 2026 | Page |
|---|---|---|
| Federal prime contracts expiring by the end of 2028: incumbent, agency, potential value, end date, set-aside | 305,035 contracts | [/data/expiring-contracts](https://specstream.ai/data/expiring-contracts) |
| Open SAM.gov contract opportunities: title, agency, NAICS, set-aside, response deadline | 6,945 notices, read December 1 | [/data/open-contracts](https://specstream.ai/data/open-contracts) |
| Federal contract awards by NAICS, agency, state and size: recipient, obligated, potential value, end date | 16,066 lists | [/data/federal-awards](https://specstream.ai/data/federal-awards) |

Each recipe prints the list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/govcon-sam-usaspending-recompete-kit
cd govcon-sam-usaspending-recompete-kit

python recipes/expiring_contracts.py 541512                          # no key, no install
python recipes/expiring_contracts.py 541512 --window next-180-days   # ending in the next 180 days
python recipes/open_opportunities.py --naics 236220                  # open solicitations in your code
python recipes/federal_awards.py 541512                              # who wins in your code
```

On December 2, 2026, NAICS 541512 (Computer Systems Design Services) had 3,522 expiring contracts, 1,690 of them ending in the next 180 days, and 36,406 awards that name their recipient.

Without a key, each prints the 10 newest rows. Find any cut by agency, state, set-aside or value:

```bash
python find_lists.py "expiring 236220"
#     6,271  $   142.71  /data/expiring-contracts/naics/236220
#     3,743  $   117.43  /data/expiring-contracts/window/next-180-days/236220

python recipes/expiring_contracts.py --list /data/expiring-contracts/set-aside/full-and-open/virginia
```

With a key, pull the rows and write a CSV for your capture team:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/expiring_contracts.py 541512 --window next-180-days --rows --since 2026-12-01 --max-cents 0     # prices them
python recipes/expiring_contracts.py 541512 --window next-180-days --rows --since 2026-12-01 --max-cents 2000 --csv recompetes.csv
```

`--new-only` takes only the rows your key has not had, so a weekly cron run gives you each new expiring contract or notice once. SpecStream also sends them to Slack, email, a sheet or your CRM: [specstream.ai/for/govcon](https://specstream.ai/for/govcon).

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/expiring-contracts/naics/541512")                                   # rows, columns, period, last update
sample("/data/expiring-contracts/naics/541512")                                     # the 10 newest rows, free
find_lists("expiring 541512")                            # narrower lists, with row counts
rows("/data/expiring-contracts/naics/541512", max_cents=0)                          # prices the rows waiting, charges nothing
rows("/data/expiring-contracts/naics/541512", max_cents=500, since="2026-11-01")    # rows up to $5, the cursor followed for you
rows("/data/expiring-contracts/naics/541512", max_cents=500, new_only=True)         # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. Run `rows(..., new_only=True)` from cron and you have a weekly feed.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |


## Links

* For government contractors: [specstream.ai/for/govcon](https://specstream.ai/for/govcon)
* Expiring contracts: [specstream.ai/data/expiring-contracts](https://specstream.ai/data/expiring-contracts)
* Open SAM.gov opportunities: [specstream.ai/data/open-contracts](https://specstream.ai/data/open-contracts)
* Federal awards: [specstream.ai/data/federal-awards](https://specstream.ai/data/federal-awards)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Free tools and open datasets

* Free tools: [Dataset finder](https://specstream.ai/tools/dataset-finder), [VC investor finder](https://specstream.ai/tools/vc-investor-finder)
* Open datasets with a DOI on Zenodo: [US federal expiring contracts and EU UK public tenders 2026](https://zenodo.org/records/24808928)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
