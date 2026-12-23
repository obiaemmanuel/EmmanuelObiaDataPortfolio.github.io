# Marketing Campaign Performance

A bank in Portugal phoned customers to sell a savings product and recorded every result. The data shows who said yes, and when it stops being worth calling.

## Main findings

- Success fell from 13.0% for customers called once to 4.1% for those called eight times or more.
- Customers who bought in an earlier campaign said yes 65% of the time, against 11% overall, but only 1,373 of them were called.
- Customers called six times or more made up 8% of the list and said yes 5.5% of the time. Those hours would be better spent on past buyers.

## Method

- Removed 12 exact duplicate rows.
- Compared success by number of calls, past result, phone type and job.
- Left out call length because it is not known before a call is made.

## Limits

- This is one bank in Portugal between 2008 and 2010, during a financial crisis. The pattern may not hold elsewhere.
- Customers called many times were those who had not agreed yet, so part of the fall reflects who was left. It still shows that the later calls won few people.
- Call length predicts success strongly, but it is only known after the call. It was left out because it cannot guide who to phone.
- The records hold no cost figures, so profit cannot be worked out.

## Data

Moro, Cortez and Rita (2014), Bank Marketing data, [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/222/bank+marketing), CC BY 4.0.

## Run it

```
pip install pandas numpy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
