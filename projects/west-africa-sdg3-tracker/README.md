# West Africa SDG 3 tracker

Projects seven health and water indicators to 2030 for 16 countries and compares each with its target. There is also a [two page policy brief](policy-brief.pdf).

## Main findings

- 9 of 112 country targets are already met, 3 are within reach and 100 are off course.
- Nigeria has the highest under-5 (115.6 per 1,000), newborn (39.0) and maternal (993 per 100,000) mortality of the 16.
- Nigeria's DTP3 coverage rose from 42% in 2015 to 67% in 2024.
- For malaria and DTP3, assuming no change predicted the future better than any trend.

## Data

World Bank World Development Indicators, October 2026 copy from [Open Numbers](https://github.com/open-numbers/ddf--open_numbers--world_development_indicators). The World Bank republishes estimates from UN IGME, WHO, UNICEF and the WHO/UNICEF JMP.

## Steps

1. `01_load.py` loads seven files into SQLite as one fact table and two dimension tables.
2. `02_queries.sql` holds the SQL: targets, latest values with regional rank, yearly change, and a joined wide table. It uses window functions, CTEs and conditional aggregation.
3. `03_forecast.py` tests four methods, picks one for each indicator and projects to 2030.

## Choosing a method

Each method sees only data up to a starting year and predicts six years ahead. This is repeated for five starting years and every country. The method with the lowest mean absolute error is used. Percentages are modelled on the logit scale so they cannot pass 100, and rates on the log scale. The 80% range comes from the errors made in this test. When each country was left out in turn, the range held the true value 74% to 78% of the time.

## Targets

| Indicator | Target for 2030 |
|---|---|
| Under-5 mortality | 25 per 1,000 (SDG 3.2) |
| Newborn mortality | 12 per 1,000 (SDG 3.2) |
| Maternal mortality | 70 per 100,000 (SDG 3.1, a global average) |
| Tuberculosis incidence | 80% below 2015 (End TB Strategy) |
| Malaria incidence | 90% below 2015 (WHO malaria strategy) |
| DTP3 coverage | 90% (Immunization Agenda 2030) |
| Basic water | 99%, standing in for SDG 6.1 |

HIV incidence is left out because very low values are published only as 0.1, so change below that cannot be measured.

## Limits

The source figures are modelled estimates that are revised each year. The test uses today's version of past values, so real errors would be larger. Maternal mortality ends in 2023, so its projection runs seven years against a six year test. Trends cannot foresee funding cuts, conflict or new vaccines.
