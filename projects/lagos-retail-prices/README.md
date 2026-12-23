# Lagos Retail Price and Margin Analysis

Wholesale and retail prices for nine staple foods in Lagos, recorded by the World Food Programme (WFP). The gap between the two shows how much room a shop has to cover rent, transport and profit.

## Main findings

- The typical retail markup in Lagos fell from 28% in 2020 to 21% in 2022.
- It fell for all nine foods.
- Seven of nine foods rose faster at wholesale than at retail between December 2020 and December 2022.

## Method

- Took all Lagos records from the WFP price file downloaded on 6 October 2026.
- Turned every price into naira per kilogram and matched wholesale with retail for the same food and month.
- Used the middle value (median) across foods and months, so one odd price cannot move the result.

## Limits

- These are market prices, not the accounts of any shop. The markup is before rent, transport, spoilage and wages, so it is not profit.
- Lagos is recorded as one market, and prices for the state stop in January 2023. They do not show the sharp rises that followed.
- Gari and local rice were left out. Their recorded retail price is about 2.4 times wholesale, which suggests the sack size in the source is wrong.
- Prices are not adjusted for inflation. The markup is a ratio, so inflation does not distort it.

## Data

World Food Programme, Food Prices for Nigeria, published on the [Humanitarian Data Exchange](https://data.humdata.org/dataset/wfp-food-prices-for-nigeria), CC BY-IGO. Copy dated 6 October 2026 from [a public repository](https://github.com/Chichay317/food-price-forecasting-northeast-nigeria).

## Run it

```
pip install pandas numpy
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
