# Workplace Safety Analysis

Employers in the United States must report every work injury that leads to a hospital stay, an amputation or the loss of an eye. These reports show where the worst harm happens and what could prevent it.

## Main findings

- 45% of severe injury reports in manufacturing involved an amputation, against 18% elsewhere.
- 9,918 severe factory injuries involved being caught in running machinery, 4,915 of them during cleaning or maintenance. Switching machines off and locking them before work starts is the standard way to prevent these.
- 80% of severe heat cases happened in three summer months, so prevention can be timed.

## Method

- Grouped industries by the first two digits of their industry code.
- Counted a report as an amputation if at least one was recorded.
- Left 2025 out of the yearly trend because the data stops in November.

## Limits

- The data is from the United States, because no comparable public dataset for Nigeria was found. The hazards are common to factories anywhere, but the numbers are not.
- These are counts and not rates. Without the number of workers, they cannot show which sector is most dangerous.
- The reports cover states under federal safety rules, and employers do not report every injury.
- Employer names, addresses and incident descriptions were removed before analysis.

## Data

United States Occupational Safety and Health Administration (OSHA), [Severe Injury Reports](https://www.osha.gov/severe-injury-reports), January 2015 to November 2025, from [an unmodified public copy](https://github.com/Wollheinze/osha-severe-injury-analysis).

## Run it

```
pip install pandas numpy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
