# Nigeria COVID-19 Weekly Status Report

Daily counts for Nigeria turned into the weekly status view that health teams use: how many cases, how many deaths, and how each wave compared with the last.

## Main findings

- The week ending 26 December 2021 had 14,078 cases and 38 deaths.
- Deaths per 100 cases were 1.8 in the first wave and 0.4 in the fourth.
- The second wave had the most cases, 95,334, while the first had the most deaths, 1,086.

## Method

- Turned running totals into weekly new counts, ending on Sundays.
- Compared four waves on cases, deaths and deaths per 100 cases.

## Limits

- Nigeria tested few people, so true infections and deaths were far higher than these counts.
- Deaths per case fell for several possible reasons: the Omicron variant, immunity from past infection, vaccines and changes in who was tested. This data cannot separate them.
- The wave dates were set by eye from the weekly chart.
- The source corrected its running totals downwards on 3 days. Weekly totals absorb most of this, and weeks below zero are drawn as zero.

## Data

Cases and deaths: [Johns Hopkins University CSSE](https://github.com/CSSEGISandData/COVID-19), CC BY 4.0. Vaccinations: [Our World in Data](https://github.com/owid/covid-19-data), CC BY 4.0.

## Run it

```
pip install pandas numpy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
