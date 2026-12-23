# Power BI model

Load the four CSV files. Link `dim_country[iso3]` and `dim_indicator[indicator]` to both `fact_series` and `fact_target_status`, one to many, single direction.

```dax
Value = AVERAGE ( fact_series[value] )
Observed = CALCULATE ( [Value], fact_series[kind] = "observed" )
Projected = CALCULATE ( [Value], fact_series[kind] = "projected" )
Country targets = COUNTROWS ( fact_target_status )
Targets met = CALCULATE ( [Country targets], fact_target_status[status] = "Already met" )
Share met = DIVIDE ( [Targets met], [Country targets] )
```

Always filter to one indicator before using Value, because units differ. Check: with no filters, Country targets is 112 and Targets met is 9.
