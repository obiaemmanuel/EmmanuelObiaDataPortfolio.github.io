# HIV Early Infant Diagnosis in Nigeria

Babies born to women living with HIV should have a virological test within two months of birth. This compares Nigeria with ten other African countries on testing, on treatment for pregnant women, and on how often HIV still passes to the child.

## Main findings

- Coverage in Nigeria reached 51% in 2025, up from 14% in 2010.
- The rise has not been steady: 48% in 2019, 22% in 2022, 30% in 2024.
- Nigeria's transmission rate, 20.4 per 100 births, is the highest of 11 countries. South Africa's is 1.7.
- Treatment of pregnant women in Nigeria fell from 82% in 2015 to 61% in 2025. Testing babies finds infections, but treating mothers prevents them.

## Method

- Read three indicators from the UNICEF data warehouse: HVA_PED_EID_CVG, HVA_PMTCT_ARV_CVG and HVA_PMTCT_MTCT.
- Kept the published text values and flagged those that are capped.
- Checked Nigeria's 2025 figure against UNICEF's Nigeria HIV country profile.

## Limits

- The figures are UNAIDS and UNICEF estimates that are revised every year. Large yearly jumps can reflect changes in reporting as well as in services.
- Coverage counts infants tested. It does not show how fast results came back or whether infected babies started treatment.
- Values published only as above 95% or below 1% are drawn at 95 and 1.
- The 11 countries were chosen for comparison and do not represent all of Africa.
- This uses published national data only. It contains no data from any employer or programme.

## Data

UNICEF Data Warehouse, from Global AIDS Monitoring and UNAIDS 2026 estimates, read 23 December 2026 at [data.unicef.org](https://data.unicef.org/topic/hivaids/).

## Run it

```
pip install pandas numpy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
