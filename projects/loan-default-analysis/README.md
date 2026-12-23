# Loan Default Risk Analysis

Payment records for 30,000 credit card customers of a bank in Taiwan. The aim is to find which customers are likely to miss next month's payment, early enough to help.

## Main findings

- 70% of customers two or more months late failed to pay the next month, against 14% of those up to date.
- The riskiest fifth picked by the model held 50% of all defaults.
- The model scored an AUC of 0.76 on customers it had not seen.

## Method

- Counted how many of the last six months each customer was late.
- Trained a logistic regression on payment history, credit limit, use of credit and last payment.
- Scored every customer with five-fold cross-validation, so no one was scored by a model trained on them.

## Limits

- This is one bank in Taiwan in 2005, during a credit card crisis. A lender in Nigeria would need its own data.
- Low limits do not cause default. Banks give low limits to customers they already think are risky.
- Sex, age, education and marital status were left out of the model on purpose, because using them to refuse credit can be unfair.
- The model is useful but not strong (AUC 0.76, where 0.5 is guessing and 1 is perfect). It should guide who to contact and not decide alone.

## Data

Yeh and Lien (2009), Default of Credit Card Clients, [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), CC BY 4.0.

## Run it

```
pip install pandas numpy scikit-learn
python scripts/analyse.py
```

Independent portfolio project. Not commissioned or reviewed by any organisation named here.
