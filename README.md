# SBA 7(a) business acquisition data

Four free CSV tables for buyers comparing SBA lenders. [SBA Deal Check](https://sbadealcheck.com/acquisition-data) maintains this independent analysis of [SBA public records](https://data.sba.gov/dataset/7a-504-foia).

From October 1, 2024 through September 30, 2026, 891 lenders recorded 13,526 noncancelled change-of-ownership approvals. Of these, 8,228 (60.8%) were for $1 million or less. That cutoff refers to the loan amount. A buyer can pay a higher purchase price.

| File | Rows | What it measures |
| --- | ---: | --- |
| [lenders.csv](lenders.csv) | 891 | Approvals and gross approved dollars by lender |
| [small.csv](small.csv) | 775 | Same measures for loans of $1 million or less |
| [states.csv](states.csv) | 53 | Approvals by project state or territory |
| [industries.csv](industries.csv) | 41 | FY 2018 to FY 2021 approvals and reported charge-offs by industry for groups of at least 100 |

## How to use the tables

Open a CSV in your spreadsheet and sort by approvals or approved dollars. For each industry, divide reported charge-offs by approvals to get the share reported charged off by the snapshot date. For a narrower comparison, the [lender finder](https://sbadealcheck.com/lenders) filters by state, industry and loan size. For example, [Texas HVAC and plumbing](https://sbadealcheck.com/lenders/hvac-texas) covers NAICS 238220.

## Source and limitations

Snapshot dated September 30, 2026. We selected 7(a) change-of-ownership approvals and excluded cancellations. The recent tables include 2,413 commitments. Approval does not establish that a purchase closed. The three recent tables overlap, so do not sum them together. The industry file uses an older cohort to allow more time for outcomes to appear. Some records still have EXEMPT status. The historical shares cannot predict the outcome of an individual deal.

The files contain aggregates only. Run `python3 validate.py` from this directory to check the snapshot's columns, totals, dates and sample sizes. The checks compare the four published tables with each other. They do not reconstruct the SBA source files.

## Citation

SBA Deal Check, [SBA 7(a) business acquisition lending](https://sbadealcheck.com/acquisition-data#method), September 30, 2026 snapshot, based on SBA FOIA data. Independent project with no SBA affiliation.
