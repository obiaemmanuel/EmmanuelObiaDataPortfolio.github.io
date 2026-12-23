import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

b = pd.read_csv(RAW/"bank-additional-full.csv", sep=";"); dup = int(b.duplicated().sum()); b = b.drop_duplicates(); b["won"] = b.y == "yes"
r = lambda k: (b.groupby(k).won.agg(["size", "mean"]).assign(pct=lambda d: d["mean"]*100))
calls = b.assign(calls=np.where(b.campaign >= 8, 8, b.campaign)).groupby("calls").won.agg(["size", "sum", "mean"]); past = r("poutcome").loc[["success", "failure", "nonexistent"]]; ch = r("contact")
job = r("job").query("size>=300").drop("unknown").sort_values("pct", ascending=False)
six = b[b.campaign >= 6]; base = b.won.mean()*100; share = b.campaign[b.campaign >= 6].size/len(b)*100
job.reset_index()[["job", "size", "pct"]].round(2).to_csv(CLEAN/"conversion_by_job.csv", index=False); calls.round(4).to_csv(CLEAN/"conversion_by_call_count.csv")
J = {"admin.": "Office workers", "blue-collar": "Manual workers", "entrepreneur": "Business owners", "housemaid": "Domestic workers", "management": "Managers", "retired": "Retired", "self-employed": "Self-employed", "services": "Service workers", "student": "Students", "technician": "Technicians", "unemployed": "Unemployed"}
C = {int(k): v*100 for k, v in calls["mean"].items()}; ps = past.pct["success"]
write(ROOT, dict(name="Marketing Campaign Performance", line2="41,000 Bank Marketing Calls", tags="Python &bull; Marketing Analytics &bull; Conversion &bull; Banking",
 h1="Calling people again and again did not work. Calling past customers did.",
 lead="A bank in Portugal phoned customers to sell a savings product and recorded every result. The data shows who said yes, and when it stops being worth calling.",
 kpis=[(f"{base:.0f}%", f"of the {len(b):,} customers called said yes"), (f"{ps:.0f}%", "of those who had bought in an earlier campaign said yes again"), (f"{C[1]:.0f}% to {C[8]:.0f}%", "is how far success fell between customers called once and those called eight times or more"), (f"{ch.pct['cellular']:.0f}%", f"success on mobile phones, against {ch.pct['telephone']:.0f}% on landlines")],
 charts=[dict(type="bars", h="Each extra call made success less likely", sub="Customers who said yes, by how many times they were called in this campaign.", f="p1", items=[dict(l="1 call" if k == 1 else "8 or more calls" if k == 8 else f"{k} calls", v=C[k], n=f"{int(calls['size'][k]):,} customers") for k in C]),
  dict(type="bars", lw=280, h="Past buyers are by far the best prospects", sub="Customers who said yes, by the result of the previous campaign.", f="p0", max=100, items=[dict(l=l, v=past.pct[k], hl=k == "success", n=f"{int(past['size'][k]):,} customers") for k, l in [("success", "Bought last time"), ("failure", "Said no last time"), ("nonexistent", "Never contacted before")]]),
  dict(type="bars", h="Students and retired people said yes most", sub="Customers who said yes, by type of work.", f="p0", items=[dict(l=J[i], v=x.pct, n=f"{int(x['size']):,} customers") for i, x in job.iterrows()])],
 limits=["This is one bank in Portugal between 2008 and 2010, during a financial crisis. The pattern may not hold elsewhere.", "Customers called many times were those who had not agreed yet, so part of the fall reflects who was left. It still shows that the later calls won few people.", "Call length predicts success strongly, but it is only known after the call. It was left out because it cannot guide who to phone.", "The records hold no cost figures, so profit cannot be worked out."],
 findings=[f"Success fell from {C[1]:.1f}% for customers called once to {C[8]:.1f}% for those called eight times or more.", f"Customers who bought in an earlier campaign said yes {ps:.0f}% of the time, against {base:.0f}% overall, but only {int(past['size']['success']):,} of them were called.", f"Customers called six times or more made up {share:.0f}% of the list and said yes {six.won.mean()*100:.1f}% of the time. Those hours would be better spent on past buyers."],
 method=[f"Removed {dup} exact duplicate rows.", "Compared success by number of calls, past result, phone type and job.", "Left out call length because it is not known before a call is made."],
 source='Moro, Cortez and Rita (2014), Bank Marketing data, <a href="https://archive.ics.uci.edu/dataset/222/bank+marketing">UCI Machine Learning Repository</a>, CC BY 4.0.',
 card="Studies 41,000 real marketing calls by a Portuguese bank. Success fell with every extra call to the same person, while customers who had bought before said yes about two thirds of the time."))
