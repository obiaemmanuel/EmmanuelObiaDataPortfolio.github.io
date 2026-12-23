import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

from scipy.stats import fisher_exact
s = pd.read_csv(RAW/"SCMS_Delivery_History_Dataset.csv", encoding="utf-8-sig", encoding_errors="replace")
s["Country"] = s.Country.where(~s.Country.str.contains("Ivoire"), "Cote d'Ivoire")
day = lambda c: pd.to_datetime(s[c], format="%d-%b-%y")
s["days_late"] = (day("Delivered to Client Date")-day("Scheduled Delivery Date")).dt.days; s["year"] = day("Scheduled Delivery Date").dt.year
# One delivery can hold many product lines, so count deliveries and not lines
g = s.groupby(["Country", "ASN/DN #", "Product Group"]).agg(days_late=("days_late", "max"), year=("year", "min"), value=("Line Item Value", "sum")).reset_index(); g["late"] = g.days_late > 0
kit, arv = g[g["Product Group"] == "HRDT"], g[g["Product Group"] == "ARV"]
a, b = kit[kit.Country == "Nigeria"], kit[kit.Country != "Nigeria"]; c, d = arv[arv.Country == "Nigeria"], arv[arv.Country != "Nigeria"]
p = fisher_exact([[a.late.sum(), (~a.late).sum()], [b.late.sum(), (~b.late).sum()]]).pvalue; assert p < 1e-10
ct = kit.groupby("Country").late.agg(["size", "mean"]).query("size>=50").sort_values("mean", ascending=False)
yr = a.groupby("year").late.agg(["size", "sum"]).query("size>=5"); no13 = a[a.year != 2013]
t = g.groupby("Country").agg(deliveries=("late", "size"), late=("late", "mean"), value=("value", "sum")).reset_index(); t["late"] *= 100; t["value"] /= 1e6
assert t.sort_values("value").Country.iloc[-1] == "Nigeria"; t = t[t.deliveries >= 50]
g.drop(columns="ASN/DN #").to_csv(CLEAN/"deliveries.csv", index=False); t.round(3).to_csv(CLEAN/"country_summary.csv", index=False)
val = s[s.Country == "Nigeria"]["Line Item Value"].sum()/1e6; assert round(a.late.mean()*100) == 27 and round(b.late.mean()*100) == 4
write(ROOT, dict(name="HIV Medicine Supply Chain", line2="USAID Shipments to 43 Countries, 2006 to 2015", tags="Python &bull; Supply Chain &bull; Pharma &bull; HIV", needs="pandas numpy scipy",
 h1="HIV medicines mostly reached Nigeria on time. Test kits often did not.",
 lead="Delivery records for HIV medicines and test kits bought through a United States programme. The question is whether goods arrived by the agreed date, and whether Nigeria was different.",
 kpis=[("27%", "of HIV test kit deliveries to Nigeria arrived late"), ("4%", "were late across all other countries"), (f"{c.late.mean()*100:.0f}%", f"of HIV medicine deliveries to Nigeria were late, better than the {d.late.mean()*100:.0f}% elsewhere"), (f"${val:,.0f}m", "worth of goods delivered to Nigeria, more than to any other country")],
 charts=[dict(type="bars", h="Nigeria had the largest share of late test kits", sub="HIV test kit deliveries that arrived after the scheduled date. Countries with at least 50 deliveries.", f="p0", items=[dict(l=i, v=r["mean"]*100, hl=i == "Nigeria", n=f"{int(r['size'])} deliveries") for i, r in ct.iterrows()]),
  dict(type="bars", h="2013 accounts for half of the late kits", sub="Late HIV test kit deliveries to Nigeria by scheduled year. Years with at least 5 deliveries.", f="p0", max=60, items=[dict(l=str(i), v=r["sum"]/r["size"]*100, t=f"({int(r['sum'])} of {int(r['size'])})") for i, r in yr.iterrows()]),
  dict(type="bars", h="Medicines and test kits tell opposite stories", sub="Share of deliveries that arrived late.", f="p0", items=[dict(l="Test kits, Nigeria", v=a.late.mean()*100, hl=True), dict(l="Test kits, elsewhere", v=b.late.mean()*100), dict(l="Medicines, Nigeria", v=c.late.mean()*100, hl=True), dict(l="Medicines, elsewhere", v=d.late.mean()*100)])],
 table=dict(h="Countries with 50 or more deliveries", sort="value", cols=[["Country", "Country"], ["deliveries", "Deliveries", "n0"], ["late", "Late", "p1"], ["value", "Value, US$ million", "n1"]], rows=t.to_dict("records")),
 limits=["The records end in 2015 and cover one United States funded programme. They do not describe Nigeria's supply chain today.", "Late means after the date agreed for that delivery. The data does not say why, so it cannot separate problems with suppliers, customs or planning.", f"Without 2013, {no13.late.mean()*100:.0f}% of kit deliveries to Nigeria were late, which is still well above most other countries.", "On time delivery to the country does not mean stock reached clinics."],
 findings=[f"{a.late.sum()} of {len(a)} HIV test kit deliveries to Nigeria were late, against {b.late.sum()} of {len(b):,} elsewhere (Fisher's exact test, p below 0.001).", f"Among late kit deliveries to Nigeria, the middle delay was {a[a.late].days_late.median():.0f} days and the longest {a.days_late.max()} days.", f"HIV medicines did better in Nigeria ({c.late.mean()*100:.0f}% late) than elsewhere ({d.late.mean()*100:.0f}%)."],
 method=["Grouped 10,324 product lines into deliveries, so one large shipment does not count many times.", "Counted a delivery as late if any of its lines arrived after the scheduled date.", "Compared Nigeria with all other countries using Fisher's exact test."],
 source='USAID Supply Chain Shipment Pricing Data (SCMS Delivery History), CC BY-ND 4.0. The original site is offline, so an unmodified copy was taken from <a href="https://github.com/SamueleSoraggi/HI-supplychain-usecase">a public mirror</a>.',
 card="Analyses USAID shipments of HIV medicines and test kits to 43 countries. Test kit deliveries to Nigeria were late 27% of the time, against 4% elsewhere, while medicines mostly arrived on time."))
assert s.Country.nunique() == 43
