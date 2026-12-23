# Nigeria Aid Project Tracker

Nigeria's government keeps a database of projects funded by donors. This turns a published copy into a working tracker: what is running, what is late, and what information is missing.

## Main findings

- 123 of 283 projects marked as running were past their planned end date.
- 72% have no commitment recorded and 74% have no spending recorded.
- Any total of aid by state or sector from this database would be badly understated.

## Method

- Joined two tables one to one on project number.
- Used 1 October 2014, the newest date in the tracker, as the reporting date.
- Treated blank and Unspecified as missing. Projects marked Nationwide were counted as having a location.

## Limits

- The records are from 2014. They show how a tracker can be built and checked, not where these projects stand today.
- A project marked as running after its end date may be late, may have been extended, or may simply not have been updated. The data cannot tell these apart.
- Blank amounts mean the figure was not recorded. They do not mean nothing was spent.
- The database covers donor projects reported to the government and is not a full list.

## Data

AidData, Nigeria AIMS Geocoded Research Release, Level 1, version 1.3.2, from [AidData public datasets](https://github.com/AidData-WM/public_datasets). Based on the Government of Nigeria's Development Assistance Database.

## Run it

```
pip install pandas numpy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
