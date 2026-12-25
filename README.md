# SECBIOTECH
Question: If US companies could skip first and third quarter reports, which warnings would investors get? Late or never? 

## Sample
- US drug and biotech companies (SIC 2834 and 2836), filings from 2022 to 2025.
- SEC full-text search found 228 new "substantial doubt" warnings. 62 of them were in first or third quarter reports.
- "New" means none of the company's four previous quarterly or annual reports matched the search. It does not mean first ever: 10 of the final 33 used the words in an earlier report since 2020 (Capricor, Immunic, Forte, Viracta, AIM, CervoMed, Agenus, Omeros, Quoin, Cadrenal).
- Each of the 62 was then screened for earlier mentions and read. 33 passed.

## Results
| Measure | Result |
|---|---|
| Confirmed new warnings in a first- or third-quarter report | 33 |
| Of those, had an earnings release around the same time | 28 |
| Release never mentions going concern | 25 of 28 |
| Release mentions it only in general terms | 2 of 28 |
| Release states the doubt | 1 of 28 |
| Release omits the warning but gives a cash runway | 18 of 25 |
| Median days to the next report | 124 |
| Warning wording gone by the next report | 6 of 33 |

## Stock reactions
Returns were measured against the XBI biotech fund, from the close before the report could move the stock.
32 of 33 companies have prices (AIM ImmunoTech's history was missing).

| Window | Median | 95% interval | Fell |
|---|---|---|---|
| First two trading days | -2.7% | -5.4% to 0.4% | 21 of 32 |
| First six trading days | -3.2% | -12.3% to 3.2% | 20 of 32 |
| First 21 trading days | -6.0% | -23.1% to 8.6% | 18 of 32 |
| Same companies, previous report, two days | -1.5% | -3.5% to 1.4% | 17 of 32 |

None of these is statistically distinguishable from zero. The sample is too small to rule out a moderate reaction.

## Limits
- One industry, 33 cases.
- Filings were screened with an AI reader that sees the first 100,000 or so characters. On December 23, 2026 the report's quotes, release wording and cash dates were rechecked with exact-phrase searches of the filings.
- Companies that skip a quarter might choose to share the warning through alternative channels.
- Most warnings came out with the quarterly results, so stock moves mix the two. Some large moves had other causes.
