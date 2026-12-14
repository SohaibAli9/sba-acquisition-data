# SBA 7(a) business acquisition data (SBA Deal Check)

Six free aggregate CSV tables for business buyers, searchers, and researchers comparing SBA 7(a) acquisition lenders. Maintained by [SBA Deal Check (sbadealcheck.com)](https://sbadealcheck.com/acquisition-data) from official [SBA 7(a) FOIA public records](https://data.sba.gov/dataset/7a-504-foia).

From October 1, 2024 through September 30, 2026, 891 lenders recorded 13,526 noncancelled change-of-ownership approvals totaling $16.39 billion. Of these, 8,228 (60.8%) were for $1 million or less across 775 lenders (led by Huntington with 1,153 and Live Oak with 791). That cutoff refers to the gross loan amount; total business purchase price can be higher.

| File | Rows | What it measures | Interactive view |
| --- | ---: | --- | --- |
| [lenders.csv](lenders.csv) | 891 | Approvals and gross approved dollars by lender | [National lender rankings](https://sbadealcheck.com/acquisition-data/lender-rankings) |
| [small.csv](small.csv) | 775 | Same measures for loans of $1 million or less | [Small-deal lender table](https://sbadealcheck.com/acquisition-data#small) |
| [states.csv](states.csv) | 53 | Approvals by project state or territory | [Approvals by state](https://sbadealcheck.com/acquisition-data/approvals-by-state) |
| [industries.csv](industries.csv) | 41 | FY 2018 to FY 2021 approvals and reported charge-offs by 6-digit NAICS (n >= 100) | [Charge-offs by industry](https://sbadealcheck.com/acquisition-data/charge-offs-by-industry) |
| [loan-sizes.csv](loan-sizes.csv) | 4 | Approvals and gross approved dollars across all 4 SBA 7(a) loan size tiers ($350k or less through $3M to $5M) | [Loan size tiers](https://sbadealcheck.com/acquisition-data#loan-sizes) |
| [state-charge-offs.csv](state-charge-offs.csv) | 52 | FY 2018 to FY 2021 approvals and reported charge-offs by project state or territory (n >= 10; GU and VI suppressed) | [State charge-offs](https://sbadealcheck.com/acquisition-data#state-charge-offs) |

## Interactive tools and MCP server

- [SBA 7(a) lender hubs by state](https://sbadealcheck.com/lenders/states) (Texas, Florida, California, Ohio, and all 53 project locations)
- [Compare SBA lenders side by side by NAICS](https://sbadealcheck.com/lenders/compare)
- [Pre-LOI SBA SOP 50 10 8.1 deal stress test](https://sbadealcheck.com/) and [FY 2027 guaranty fee calculator](https://sbadealcheck.com/sba-guaranty-fee-calculator)
- [Free remote MCP server for AI assistants](https://sbadealcheck.com/mcp-guide) (Streamable HTTP, zero auth, endpoint `https://sbadealcheck.com/mcp`)

## Methodology, limitations, and license

Full methodology: [sbadealcheck.com/acquisition-data/methodology](https://sbadealcheck.com/acquisition-data/methodology).

- **Snapshot date:** September 30, 2026 (`asof_260930`).
- **Filtering:** `BusinessAge = 'Change of Ownership'`, excluding `LoanStatus = 'CANCLD'`, positive `GrossApproval`, grouped by **project state**. The recent 24-month window includes 2,413 `COMMIT` records; approval does not establish closing.
- **Seasoned charge-off denominator:** FY 2018 to FY 2021 change-of-ownership loans in `P I F`, `PIF`, `EXEMPT`, or `CHGOFF` status (20,546 loans nationwide; 8,898 remain `EXEMPT`). Cells with fewer than 10 loans are suppressed on market pages; `industries.csv` includes only industries with `n >= 100`.
- **Verification:** Run `python3 validate.py` to check columns, totals, dates, and sample sizes across all six tables.
- **License:** Underlying SBA files are U.S. Government Works. These aggregate CSV tables and `validate.py` are dedicated to the public domain under [CC0 1.0](LICENSE).

## Mirrors and DOI

- **Zenodo (formal DOI):** [10.5281/zenodo.25167887](https://doi.org/10.5281/zenodo.25167887) ([record page](https://zenodo.org/records/25167887))
- **Kaggle:** [sohaibali9/sba-7a-business-acquisition-lending-fy2025-26](https://www.kaggle.com/datasets/sohaibali9/sba-7a-business-acquisition-lending-fy2025-26)
- **Hugging Face:** [SohaibAli/sba-7a-business-acquisition-lending](https://huggingface.co/datasets/SohaibAli/sba-7a-business-acquisition-lending)
- **Canonical web catalog:** [sbadealcheck.com/acquisition-data](https://sbadealcheck.com/acquisition-data)

## Cite this data

Plain text:
> SBA Deal Check (sbadealcheck.com), "SBA 7(a) Business Acquisition Lending Aggregates (FY2025 to FY2026 Active Window & FY2018 to FY2021 Seasoned Cohort)", September 30, 2026 snapshot from data.sba.gov FOIA files. DOI: 10.5281/zenodo.25167887. https://sbadealcheck.com/acquisition-data

```bibtex
@dataset{sbadealcheck_2026_sba7a,
  author    = {{SBA Deal Check (sbadealcheck.com)}},
  title     = {SBA 7(a) Business Acquisition Lending Aggregates (as of 2026-09-30)},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25167887},
  url       = {https://doi.org/10.5281/zenodo.25167887},
  note      = {Derived from U.S. SBA 7(a) FOIA public records; CC0 1.0}
}
```
