# Power BI model

Load `dim_state.csv` and `fact_facility.csv`. Link `dim_state[state]` to `fact_facility[state]`, one to many, single direction.

```dax
Facilities = COUNTROWS ( fact_facility )
Hospitals = CALCULATE ( [Facilities], fact_facility[level] = "Hospital" )
Population = SUM ( dim_state[population_2019] )
People per facility = DIVIDE ( [Population], [Facilities] )
Hospitals per 100k = DIVIDE ( [Hospitals], [Population] ) * 100000
Catchment radius km = SQRT ( DIVIDE ( SUM ( dim_state[area_km2] ), PI () * [Facilities] ) )
```

Check: with no filters, Facilities is 20,807 and People per facility is 9,667. For Lagos it is 50,486.
