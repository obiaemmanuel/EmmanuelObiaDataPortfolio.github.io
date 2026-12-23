# Nigeria Health Budget Tracker

In 2001 African leaders met in Abuja and promised to give at least 15% of government budgets to health. This tracks what Nigeria has spent since, and who pays instead.

## Main findings

- Nigeria put 4.3% of government spending into health in 2022.
- Patients paid 76% of all health spending directly, the highest of nine countries.
- South Africa, at 16.9%, is the only one of the nine above 15%.

## Method

- Read four WHO health expenditure series from the World Development Indicators.
- Used 2022 for the comparison because all nine countries have a value for that year.

## Limits

- The source repeats the same share for Nigeria (4.30796%) for 2021, 2022 and 2023. That suggests later years were carried forward, so treat them as provisional.
- The figure covers all levels of government as estimated by WHO. It is not the federal health ministry's budget line.
- Dollar amounts move with the exchange rate as well as with spending.
- The comparison countries were chosen by the author.

## Data

World Bank World Development Indicators, October 2026 copy published by [Open Numbers](https://github.com/open-numbers/ddf--open_numbers--world_development_indicators). Original source: WHO Global Health Expenditure Database.

## Run it

```
pip install pandas numpy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
