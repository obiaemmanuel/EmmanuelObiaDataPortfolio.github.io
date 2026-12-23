# World Bank Projects in Nigeria

After a World Bank project closes, the Bank's independent evaluators rate whether it achieved what it set out to do. This looks at the 25 rated projects in Nigeria approved since 1995, and at what successful projects everywhere have in common.

## Main findings

- Seven of eight transport, energy and water projects were rated moderately satisfactory or better.
- Only one of five education projects was, and that one was an urban development project filed under education.
- Worldwide, 93% of projects with substantial monitoring passed, against 40% of those with negligible monitoring.

## Method

- Kept the most recent evaluation for each project, since 529 rows were repeat entries.
- Counted moderately satisfactory, satisfactory and highly satisfactory as a pass, and dropped projects not rated.
- Grouped transport, energy and water as infrastructure.

## Limits

- Only 25 Nigerian projects had been rated, so sector results rest on a handful of projects. Read them as a pattern to look into, not proof.
- Projects still running, or closed but not yet reviewed, are missing. The ratings end in 2015.
- Good monitoring and good results go together, but the same evaluators judge both, and strong teams may simply do both well.
- The World Bank files some projects under a sector that does not match their name. One urban project is filed under education, and it is the one that passed.
- Projects include federal and state schemes funded by the World Bank only.

## Data

AidData, World Bank Geocoded Research Release, Level 1, version 1.4.2 (2017), from [AidData public datasets](https://github.com/AidData-WM/public_datasets). Ratings are by the World Bank Independent Evaluation Group.

## Run it

```
pip install pandas numpy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
