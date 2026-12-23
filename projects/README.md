# Humanitarian and SDG data projects

| Project | Question | Tools |
|---|---|---|
| [Nigeria health facility gap](nigeria-health-facility-gap) | Which states lack public health facilities, and is the problem crowding or distance? | Python, geospatial, Power BI model |
| [West Africa SDG 3 tracker](west-africa-sdg3-tracker) | Which of 16 countries can still meet seven health targets by 2030? | SQL, Python, forecasting, policy brief |
| [Humanitarian funding gap](humanitarian-funding-gap) | Which crises lost most aid in 2025, and which are most overlooked? | Python, statistics, Power BI model |

All three use published data from UN agencies, the World Bank and Nigeria's National Bureau of Statistics. They are independent work and were not commissioned or reviewed by any of those organisations.

## Rebuild everything

```
pip install pandas shapely scipy numpy
cd nigeria-health-facility-gap && python scripts/analyse.py && cd ..
cd west-africa-sdg3-tracker && python scripts/01_load.py && python scripts/03_forecast.py && cd ..
cd humanitarian-funding-gap && python scripts/analyse.py && cd ..
python shared/build_pages.py
```
