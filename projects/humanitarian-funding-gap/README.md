# Humanitarian funding gap

Compares what 23 UN coordinated country plans needed and received in 2024 and 2025 with the number of displaced people in each country.

## Main findings

- Money received fell 34%, from $16.5bn to $10.9bn. The amount needed fell only 1.5%.
- 22 of the 23 plans received less. Myanmar was the exception, because of its earthquake appeal.
- Nigeria's funding fell 48%, from $556m to $287m. That is $79 for each displaced person, down from $155.
- Colombia, DR Congo and Myanmar rank as most overlooked. Nigeria is seventh of 22.

## Data

| Data | Source | Date |
|---|---|---|
| Needs and funding | OCHA Financial Tracking Service, [2024](https://fts.unocha.org/plans/overview/2024) and [2025](https://fts.unocha.org/plans/overview/2025) plan overviews | Read 23 December 2026 |
| Internal displacement | IDMC, through UNHCR's [refugees](https://github.com/PopulationStatistics/refugees) package | End of 2024 and 2025 |
| Refugees, asylum seekers, others in need of protection | UNHCR, same package | End of 2024 and 2025 |

The funding table was copied from the web page. The script recomputes all 46 coverage percentages and stops if any differs from the published one.

## Score

Three rankings, each scaled 0 to 100 and averaged with equal weight: share of plan funded (low is worse), money for each displaced person (low is worse), number of displaced people (high is worse).

## Is the ranking robust?

| Test | Rank correlation with the main result |
|---|---|
| UNHCR internal displacement figures in place of IDMC's | 0.98 |
| Internally displaced people only | 0.95 |

Colombia is first in every version. DR Congo drops from second to sixth when refugees are left out.

## Decisions and limits

- Myanmar's 2025 figure adds its original plan and its earthquake appeal.
- Syria had a response plan in 2024 and a flash appeal in 2025.
- Left out: Ethiopia (no comparable 2025 plan), flash appeals in other countries, and regional refugee and migrant plans. The regional plans pay for some refugee support in countries scored here.
- Venezuela has no internal displacement figure and is not scored.
- Displacement is only a stand in for need. People in need figures from each plan would be better.
- Donors report to FTS late, so 2025 figures may still rise.
