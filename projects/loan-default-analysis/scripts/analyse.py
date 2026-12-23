import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
u = pd.read_csv(RAW/"UCI_Credit_Card.csv").rename(columns={"default.payment.next.month": "default"}); assert not u.ID.duplicated().any() and len(u) == 30000
P = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]; u["late_months"] = (u[P] > 0).sum(axis=1); base = u.default.mean()*100
now = u.assign(k=u.PAY_0.clip(lower=0).clip(upper=3)).groupby("k").default.agg(["size", "mean"]); lm = u.groupby("late_months").default.agg(["size", "mean"]); lim = u.groupby(pd.qcut(u.LIMIT_BAL, 5, labels=["Lowest fifth", "Second fifth", "Middle fifth", "Fourth fifth", "Highest fifth"]), observed=True).default.agg(["size", "mean"])
# Score using payment behaviour and credit limit only. Sex, age, education and marital status are left out on purpose.
X = u[P].clip(lower=0).assign(limit=np.log(u.LIMIT_BAL), used=(u.BILL_AMT1/u.LIMIT_BAL).clip(0, 2), paid=np.log1p(u.PAY_AMT1), late=u.late_months)
u["risk"] = cross_val_predict(make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)), X, u.default, cv=StratifiedKFold(5, shuffle=True, random_state=1), method="predict_proba")[:, 1]
auc = roc_auc_score(u.default, u.risk); u["band"] = pd.qcut(u.risk, 5, labels=["Lowest risk", "Low", "Medium", "High", "Highest risk"]); bd = u.groupby("band", observed=True).default.agg(["size", "sum", "mean"]); cap = bd["sum"].iloc[-1]/u.default.sum()*100
bd.round(4).to_csv(CLEAN/"risk_bands.csv"); lm.round(4).to_csv(CLEAN/"default_by_late_months.csv")
two = u[u.PAY_0 >= 2].default.mean()*100; ot = u[u.PAY_0 <= 0].default.mean()*100
write(ROOT, dict(name="Loan Default Risk Analysis", line2="30,000 Credit Card Customers", tags="Python &bull; Credit Risk &bull; Finance &bull; Machine Learning", needs="pandas numpy scikit-learn",
 h1="Two months late is the warning sign lenders should act on",
 lead="Payment records for 30,000 credit card customers of a bank in Taiwan. The aim is to find which customers are likely to miss next month's payment, early enough to help.",
 kpis=[(f"{base:.0f}%", "of customers failed to pay the following month"), (f"{two:.0f}%", "of those already two or more months late failed to pay"), (f"{ot:.0f}%", "of those up to date failed to pay"), (f"{cap:.0f}%", "of all defaults came from the fifth of customers the model rated riskiest")],
 charts=[dict(type="bars", h="Risk doubles after the second missed month", sub="Customers who failed to pay next month, by how late they are now.", f="p0", max=100, items=[dict(l=l, v=now["mean"][k]*100, hl=k == 2, n=f"{int(now['size'][k]):,} customers") for k, l in [(0, "Up to date"), (1, "1 month late"), (2, "2 months late"), (3, "3 or more months late")]]),
  dict(type="bars", h="Past lateness adds up", sub="Customers who failed to pay next month, by how many of the last six months they were late.", f="p0", max=100, items=[dict(l="Never late" if k == 0 else f"Late in {k} of 6", v=x["mean"]*100, n=f"{int(x['size']):,} customers") for k, x in lm.iterrows()]),
  dict(type="bars", h="The model sorts customers well", sub="Customers who failed to pay, by risk group. Each group holds a fifth of customers, scored by a model that had not seen them.", f="p0", max=100, items=[dict(l=str(i), v=x["mean"]*100, hl=str(i) == "Highest risk") for i, x in bd.iterrows()]),
  dict(type="bars", h="Low credit limits go with higher risk", sub="Customers who failed to pay, by size of credit limit.", f="p0", max=100, items=[dict(l=str(i), v=x["mean"]*100) for i, x in lim.iterrows()])],
 limits=["This is one bank in Taiwan in 2005, during a credit card crisis. A lender in Nigeria would need its own data.", "Low limits do not cause default. Banks give low limits to customers they already think are risky.", "Sex, age, education and marital status were left out of the model on purpose, because using them to refuse credit can be unfair.", f"The model is useful but not strong (AUC {auc:.2f}, where 0.5 is guessing and 1 is perfect). It should guide who to contact and not decide alone."],
 findings=[f"{two:.0f}% of customers two or more months late failed to pay the next month, against {ot:.0f}% of those up to date.", f"The riskiest fifth picked by the model held {cap:.0f}% of all defaults.", f"The model scored an AUC of {auc:.2f} on customers it had not seen."],
 method=["Counted how many of the last six months each customer was late.", "Trained a logistic regression on payment history, credit limit, use of credit and last payment.", "Scored every customer with five-fold cross-validation, so no one was scored by a model trained on them."],
 source='Yeh and Lien (2009), Default of Credit Card Clients, <a href="https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients">UCI Machine Learning Repository</a>, CC BY 4.0.',
 card="Uses payment records for 30,000 credit card customers in Taiwan to find who is likely to default. Two missed months was the clearest warning sign, and a simple model found half of all defaults in the riskiest fifth of customers."))
