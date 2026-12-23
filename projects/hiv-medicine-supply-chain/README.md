# HIV Medicine Supply Chain

Delivery records for HIV medicines and test kits bought through a United States programme. The question is whether goods arrived by the agreed date, and whether Nigeria was different.

## Main findings

- 55 of 205 HIV test kit deliveries to Nigeria were late, against 51 of 1,313 elsewhere (Fisher's exact test, p below 0.001).
- Among late kit deliveries to Nigeria, the middle delay was 7 days and the longest 83 days.
- HIV medicines did better in Nigeria (8% late) than elsewhere (13%).

## Method

- Grouped 10,324 product lines into deliveries, so one large shipment does not count many times.
- Counted a delivery as late if any of its lines arrived after the scheduled date.
- Compared Nigeria with all other countries using Fisher's exact test.

## Limits

- The records end in 2015 and cover one United States funded programme. They do not describe Nigeria's supply chain today.
- Late means after the date agreed for that delivery. The data does not say why, so it cannot separate problems with suppliers, customs or planning.
- Without 2013, 18% of kit deliveries to Nigeria were late, which is still well above most other countries.
- On time delivery to the country does not mean stock reached clinics.

## Data

USAID Supply Chain Shipment Pricing Data (SCMS Delivery History), CC BY-ND 4.0. The original site is offline, so an unmodified copy was taken from [a public mirror](https://github.com/SamueleSoraggi/HI-supplychain-usecase).

## Run it

```
pip install pandas numpy scipy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
