import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

o = pd.read_csv(RAW/"osha_severe_injuries_no_names.csv.gz", dtype={"Primary NAICS": str}); o["date"] = pd.to_datetime(o.EventDate, format="%m/%d/%Y"); assert not o.UPA.duplicated().any()
o["mfg"] = o["Primary NAICS"].str[:2].isin(["31", "32", "33"]); o["amp"] = o.Amputation.fillna(0) > 0; o["EventTitle"] = o.EventTitle.str.strip(); m = o[o.mfg]
run = m.EventTitle.str.contains("running equipment or machinery", case=False, na=False); mt = m.EventTitle.str.contains("maintenance, cleaning", case=False, na=False)
SEC = {"23": "Construction", "42": "Wholesale trade", "44": "Retail", "45": "Retail", "48": "Transport and storage", "49": "Transport and storage", "56": "Business support services", "62": "Health and social care", "21": "Mining, oil and gas", "31": "Manufacturing", "32": "Manufacturing", "33": "Manufacturing"}
o["sector"] = o["Primary NAICS"].str[:2].map(SEC); sc = o.dropna(subset=["sector"]).groupby("sector").agg(reports=("amp", "size"), amputation=("amp", "mean")).reset_index(); sc["amputation"] *= 100
heat = o[o.EventTitle.str.contains("environmental heat", case=False, na=False)]; hm = heat.date.dt.month.value_counts().reindex(range(1, 13), fill_value=0); mon = "January February March April May June July August September October November December".split()
yr = m[m.date.dt.year <= 2024].groupby(m.date.dt.year).size(); top = m[m.amp].EventTitle.value_counts().head(6)
sc.round(2).to_csv(CLEAN/"sector_summary.csv", index=False); hm.rename("heat_reports").to_csv(CLEAN/"heat_by_month.csv")
A, B = m.amp.mean()*100, o[~o.mfg].amp.mean()*100; S = hm.loc[6:8].sum()/hm.sum()*100
write(ROOT, dict(name="Workplace Safety Analysis", line2="105,996 Severe Injury Reports", tags="Python &bull; Health and Safety &bull; Manufacturing &bull; Operations",
 h1="Nearly half of severe factory injuries involve losing part of the body",
 lead="Employers in the United States must report every work injury that leads to a hospital stay, an amputation or the loss of an eye. These reports show where the worst harm happens and what could prevent it.",
 kpis=[(f"{len(o):,}", "severe injuries reported from January 2015 to November 2025"), (f"{A:.0f}%", f"of those in manufacturing involved an amputation, against {B:.0f}% in all other work"), (f"{mt.sum():,}", "factory workers were caught in running machines while cleaning or maintaining them"), (f"{S:.0f}%", "of severe heat cases happened in June, July and August")],
 charts=[dict(type="bars", lw=250, h="Manufacturing stands apart on amputations", sub="Share of severe injury reports in each sector that involved an amputation.", f="p0", max=60, items=[dict(l=r.sector, v=r.amputation, hl=r.sector == "Manufacturing", n=f"{r.reports:,} reports") for r in sc.sort_values("amputation", ascending=False).itertuples()]),
  dict(type="bars", lw=440, h="Most factory amputations involve moving machinery", sub="The six most common events behind amputations in manufacturing.", f="n0", items=[dict(l=(i if len(i) < 66 else i[:63]+"..."), v=int(v)) for i, v in top.items()]),
  dict(type="bars", h="Severe heat cases follow the summer", sub="Reports of severe harm from environmental heat by month, all sectors, 2015 to 2025.", f="n0", items=[dict(l=mon[i-1], v=int(v), hl=i in (6, 7, 8)) for i, v in hm.items()]),
  dict(type="line", h="Factory reports fell in 2020 and have not returned to their peak", sub="Severe injury reports in manufacturing each year.", f="n0", series=[dict(name="Manufacturing", pts=[[int(i), int(v)] for i, v in yr.items()])])],
 table=dict(h="Sectors", sort="reports", cols=[["sector", "Sector"], ["reports", "Reports", "n0"], ["amputation", "Involving amputation", "p1"]], rows=sc.to_dict("records")),
 limits=["The data is from the United States, because no comparable public dataset for Nigeria was found. The hazards are common to factories anywhere, but the numbers are not.", "These are counts and not rates. Without the number of workers, they cannot show which sector is most dangerous.", "The reports cover states under federal safety rules, and employers do not report every injury.", "Employer names, addresses and incident descriptions were removed before analysis."],
 findings=[f"{A:.0f}% of severe injury reports in manufacturing involved an amputation, against {B:.0f}% elsewhere.", f"{run.sum():,} severe factory injuries involved being caught in running machinery, {mt.sum():,} of them during cleaning or maintenance. Switching machines off and locking them before work starts is the standard way to prevent these.", f"{S:.0f}% of severe heat cases happened in three summer months, so prevention can be timed."],
 method=["Grouped industries by the first two digits of their industry code.", "Counted a report as an amputation if at least one was recorded.", "Left 2025 out of the yearly trend because the data stops in November."],
 source='United States Occupational Safety and Health Administration (OSHA), <a href="https://www.osha.gov/severe-injury-reports">Severe Injury Reports</a>, January 2015 to November 2025, from <a href="https://github.com/Wollheinze/osha-severe-injury-analysis">an unmodified public copy</a>.',
 card="Analyses 105,996 severe injury reports from United States employers. In manufacturing, almost half involved an amputation, and thousands of workers were hurt while cleaning or maintaining machines that were still running."))
