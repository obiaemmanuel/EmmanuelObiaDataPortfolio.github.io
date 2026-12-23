# Data projects

| Project | Question | Tools |
|---|---|---|
| [Nigeria health facility gap](nigeria-health-facility-gap) | Which states lack public health facilities, and is the problem crowding or distance? | Python, geospatial, Power BI model |
| [West Africa SDG 3 tracker](west-africa-sdg3-tracker) | Which of 16 countries can still meet seven health targets by 2030? | SQL, Python, forecasting, policy brief |
| [Humanitarian funding gap](humanitarian-funding-gap) | Which crises lost most aid in 2025, and which are most overlooked? | Python, statistics, Power BI model |

## More projects

| Project | What it shows |
|---|---|
| [HIV Early Infant Diagnosis in Nigeria](hiv-early-infant-diagnosis) | Tracks how many HIV-exposed babies are tested within two months, using UNICEF and UNAIDS data for 11 countries. Nigeria reached 51% in 2025, up from 30% a year earlier, but has the highest rate of mother to child transmission in the group. |
| [HIV Medicine Supply Chain](hiv-medicine-supply-chain) | Analyses USAID shipments of HIV medicines and test kits to 43 countries. Test kit deliveries to Nigeria were late 27% of the time, against 4% elsewhere, while medicines mostly arrived on time. |
| [Nigeria Maternal and Child Health](nigeria-maternal-child-health) | Compares care during pregnancy, care at birth and childhood vaccination in Nigeria with eight African countries. Skilled care at birth rose from 35% in 2013 to 51% in 2022, but most comparison countries are far ahead. |
| [World Bank Projects in Nigeria](nigeria-world-bank-projects) | Reviews 25 World Bank projects in Nigeria using ratings from the Bank's independent evaluators. Seven of eight transport, energy and water projects met their goals, against one of five in education. |
| [Nigeria Health Budget Tracker](nigeria-health-budget) | Measures Nigeria's health spending against the 15% pledge African leaders made in Abuja in 2001. Government gave health about 4% of its spending in 2022, and patients paid about three quarters of all health costs themselves. |
| [Nigeria COVID-19 Weekly Status Report](covid-weekly-status) | Turns daily COVID-19 counts for Nigeria into a weekly status report. The week with the most cases, in December 2021, had only 38 deaths, and deaths per case in the fourth wave were a fraction of the first. |
| [Lagos Retail Price and Margin Analysis](lagos-retail-prices) | Compares wholesale and retail prices of nine staple foods in Lagos, using World Food Programme records. The typical shop markup fell from 28% in 2020 to 21% in 2022, and beans left sellers the least room. |
| [Nigeria Aid Project Tracker](nigeria-aid-project-tracker) | Turns the government's database of 376 donor projects into a status tracker. 123 of 283 running projects were past their planned end date, and most have no record of how much money was promised. |
| [Nigeria Workforce Analysis](nigeria-workforce) | Uses ILO estimates to show how Nigerians earn a living. Services have overtaken farming since 1991, yet only about one worker in seven is a paid employee, the lowest share of eight African countries compared. |
| [Workplace Safety Analysis](workplace-injury-analysis) | Analyses 105,996 severe injury reports from United States employers. In manufacturing, almost half involved an amputation, and thousands of workers were hurt while cleaning or maintaining machines that were still running. |
| [Loan Default Risk Analysis](loan-default-analysis) | Uses payment records for 30,000 credit card customers in Taiwan to find who is likely to default. Two missed months was the clearest warning sign, and a simple model found half of all defaults in the riskiest fifth of customers. |
| [Marketing Campaign Performance](marketing-campaign-performance) | Studies 41,000 real marketing calls by a Portuguese bank. Success fell with every extra call to the same person, while customers who had bought before said yes about two thirds of the time. |

Every project uses real published data and names its source. They are independent work and were not commissioned or reviewed by any of the organisations named.

## Rebuild everything

```
pip install pandas shapely scipy numpy
cd nigeria-health-facility-gap && python scripts/analyse.py && cd ..
cd west-africa-sdg3-tracker && python scripts/01_load.py && python scripts/03_forecast.py && cd ..
cd humanitarian-funding-gap && python scripts/analyse.py && cd ..
python shared/build_pages.py
```

Each of the other projects has one script. Run `python scripts/analyse.py` inside its folder. The loan project also needs scikit-learn.
