import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

w = pd.read_csv(RAW/"worldbank_projects_selected_columns.csv")
w["eval"] = pd.to_datetime(w.IEG_EvalDate, format="%d-%b-%y", errors="coerce")
w = w.sort_values("eval", na_position="first").drop_duplicates("PROJECT ID", keep="last")        # keep the latest review of each project
GOOD = ["Highly Satisfactory", "Satisfactory", "Moderately Satisfactory"]; BAD = ["Moderately Unsatisfactory", "Unsatisfactory", "Highly Unsatisfactory"]
r = w[w.IEG_Outcome.isin(GOOD+BAD)].copy(); r["passed"] = r.IEG_Outcome.isin(GOOD)
dt = lambda s: pd.to_datetime(s, format="mixed", dayfirst=True); r["years"] = (dt(r["CLOSING DATE"])-dt(r["APPROVAL DATE"])).dt.days/365.25
n = r[r.COUNTRY == "Nigeria"].copy(); af = r[r.REGION == "AFRICA"]
G = {"Education": "Education", "Transportation": "Infrastructure", "Energy and mining": "Infrastructure", "Water, sanitation and flood protection": "Infrastructure", "Health and other social services": "Health and social", "Public Administration, Law, and Justice": "Government", "Finance": "Finance"}
n["group"] = n["MJSECTOR 1"].map(G); gp = n.groupby("group").passed.agg(["size", "sum"]).reset_index(); gp["pct"] = gp["sum"]/gp["size"]*100; gp = gp[gp["size"] >= 3].sort_values("pct")
me = r.groupby("IEG_MEQuality").passed.agg(["size", "mean"]).loc[["NEGLIGIBLE", "MODEST", "SUBSTANTIAL", "HIGH"]]
n["amount"] = n["TOTAL AMT"]; T = n[["PROJECT NAME", "group", "amount", "years", "IEG_Outcome"]].rename(columns={"PROJECT NAME": "name", "IEG_Outcome": "outcome"}); T["name"] = T.name.str.title().str.replace("Hiv/Aids", "HIV/AIDS").str.replace(r"\(Stepb\)", "(STEPB)", regex=True)
T.round(2).to_csv(CLEAN/"nigeria_rated_projects.csv", index=False); P = lambda d: d.passed.mean()*100
g = gp.set_index("group"); assert len(n) == 25 and g.loc["Education", "sum"] == 1 and g.loc["Infrastructure", "size"] == 8 and g.loc["Infrastructure", "sum"] == 7
write(ROOT, dict(name="World Bank Projects in Nigeria", line2="Which Federal and State Projects Delivered?", tags="Python &bull; Project Management &bull; Infrastructure &bull; M&E",
 h1="Nigeria's infrastructure projects met their goals. Its education projects mostly did not.",
 lead="After a World Bank project closes, the Bank's independent evaluators rate whether it achieved what it set out to do. This looks at the 25 rated projects in Nigeria approved since 1995, and at what successful projects everywhere have in common.",
 kpis=[("7 of 8", "infrastructure projects in Nigeria rated moderately satisfactory or better"), ("1 of 5", "education projects reached the same level"), (f"{P(n):.0f}%", f"of all rated projects in Nigeria passed, close to {P(af):.0f}% for Africa and below {P(r):.0f}% worldwide"), (f"{n.years.median():.1f} years", f"from approval to closing for the middle project in Nigeria, against {r[r.COUNTRY != 'Nigeria'].years.median():.1f} elsewhere")],
 charts=[dict(type="bars", h="Education fell behind every other sector", sub="Nigerian projects rated moderately satisfactory or better. Sectors with at least 3 rated projects.", f="p0", max=100, items=[dict(l=x.group, v=x.pct, hl=x.group == "Education", t=f"({x.sum_} of {x.size_})") for x in gp.rename(columns={"sum": "sum_", "size": "size_"}).itertuples()]),
  dict(type="bars", h="Projects that track results well usually succeed", sub="World Bank projects worldwide rated moderately satisfactory or better, grouped by how evaluators judged their monitoring.", f="p0", max=100, items=[dict(l=f"{k.capitalize()} monitoring", v=x["mean"]*100, t=f"({int(x['size']):,} projects)") for k, x in me.iterrows()])],
 table=dict(h="Every rated project in Nigeria", sort="amount", cols=[["name", "Project"], ["group", "Sector"], ["amount", "US$ million", "n0"], ["years", "Years", "n1"], ["outcome", "Rating"]], rows=T.to_dict("records")),
 limits=["Only 25 Nigerian projects had been rated, so sector results rest on a handful of projects. Read them as a pattern to look into, not proof.", "Projects still running, or closed but not yet reviewed, are missing. The ratings end in 2015.", "Good monitoring and good results go together, but the same evaluators judge both, and strong teams may simply do both well.", "The World Bank files some projects under a sector that does not match their name. One urban project is filed under education, and it is the one that passed.", "Projects include federal and state schemes funded by the World Bank only."],
 findings=["Seven of eight transport, energy and water projects were rated moderately satisfactory or better.", "Only one of five education projects was, and that one was an urban development project filed under education.", f"Worldwide, {me.loc['SUBSTANTIAL', 'mean']*100:.0f}% of projects with substantial monitoring passed, against {me.loc['NEGLIGIBLE', 'mean']*100:.0f}% of those with negligible monitoring."],
 method=["Kept the most recent evaluation for each project, since 529 rows were repeat entries.", "Counted moderately satisfactory, satisfactory and highly satisfactory as a pass, and dropped projects not rated.", "Grouped transport, energy and water as infrastructure."],
 source='AidData, World Bank Geocoded Research Release, Level 1, version 1.4.2 (2017), from <a href="https://github.com/AidData-WM/public_datasets">AidData public datasets</a>. Ratings are by the World Bank Independent Evaluation Group.',
 card="Reviews 25 World Bank projects in Nigeria using ratings from the Bank's independent evaluators. Seven of eight transport, energy and water projects met their goals, against one of five in education."))
