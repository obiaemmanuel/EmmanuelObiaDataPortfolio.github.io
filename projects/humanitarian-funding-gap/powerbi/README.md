# Power BI model

Load `dim_country.csv` and `fact_plan_year.csv`. Link on `iso3`, one to many, single direction. Set `year` to a whole number that is not summed.

```dax
Required = SUM ( fact_plan_year[required_usd_m] )
Funded = SUM ( fact_plan_year[funded_usd_m] )
Coverage = DIVIDE ( [Funded], [Required] )
Funding 2024 = CALCULATE ( [Funded], fact_plan_year[year] = 2024 )
Funding 2025 = CALCULATE ( [Funded], fact_plan_year[year] = 2025 )
Funding change = DIVIDE ( [Funding 2025] - [Funding 2024], [Funding 2024] )
USD per displaced person = DIVIDE ( [Funded] * 1000000, SUM ( fact_plan_year[displaced] ) )
```

Check: Coverage is 54.8% for 2024 and 36.7% for 2025. For Nigeria, Funding change is -48.4%.
