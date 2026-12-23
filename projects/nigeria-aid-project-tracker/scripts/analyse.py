import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

a = pd.read_csv(RAW/"project_ancillary.csv").merge(pd.read_csv(RAW/"projects.csv"), left_on="Project", right_on="project_id", validate="1:1")
CUT = pd.Timestamp("2014-10-01")      # the newest date recorded in the tracker, used as "today"
a["end"] = pd.to_datetime(a["End Date Planned"]); assert pd.to_datetime(a["Start Date Planned"]).max() == CUT
run = a.status == "Implementation"; a["overdue"] = run & (a.end < CUT); a["months_over"] = ((CUT-a.end).dt.days/30.44).where(a.overdue)
blank = lambda s: s.isna() | s.astype(str).str.strip().isin(["Unspecified"])
N = len(a); gaps = {"Money spent": a.total_disbursements.isna(), "Money promised": a.total_commitments.isna(), "Who carries it out": blank(a.Implementer), "Where in Nigeria": blank(a.State), "Sector": blank(a.Sector), "Funder": blank(a["Funding Source"])}
gaps = pd.Series({k: v.mean()*100 for k, v in gaps.items()}).sort_values(ascending=False)
f = a.groupby("Funding Source").agg(projects=("Project", "size"), running=("status", lambda s: (s == "Implementation").sum()), overdue=("overdue", "sum"), nomoney=("total_commitments", lambda s: s.isna().mean()*100)).reset_index().query("projects>=10")
sec = a[~blank(a.Sector)].groupby("Sector").size().sort_values(ascending=False).head(6); late = pd.cut(a.months_over, [0, 6, 12, 24, 1e4], labels=["Up to 6 months", "6 to 12 months", "1 to 2 years", "Over 2 years"]).value_counts(sort=False)
a[["Project", "Title", "Funding Source", "Sector", "status", "Start Date Planned", "End Date Planned", "total_commitments", "total_disbursements", "overdue", "months_over"]].round(1).to_csv(CLEAN/"tracker_clean.csv", index=False)
o, rn = int(a.overdue.sum()), int(run.sum())
write(ROOT, dict(name="Nigeria Aid Project Tracker", line2="376 Donor Projects, Status and Data Gaps", tags="Python &bull; Project Tracking &bull; NGO &bull; Data Quality",
 h1=f"{o/rn*100:.0f}% of running aid projects were already past their planned end date",
 lead="Nigeria's government keeps a database of projects funded by donors. This turns a published copy into a working tracker: what is running, what is late, and what information is missing.",
 kpis=[(f"{N}", "projects in the tracker, from donors, UN agencies and foundations"), (f"{o} of {rn}", "projects still marked as running after their planned end date"), (f"{gaps['Money promised']:.0f}%", "of projects have no amount promised on record"), (f"{gaps['Who carries it out']:.0f}%", "do not say who carries out the work")],
 charts=[dict(type="bars", h="Many late projects were more than a year over", sub="Projects marked as running after their planned end date, by how late they were on 1 October 2014.", f="n0", items=[dict(l=str(i), v=int(v)) for i, v in late.items()]),
  dict(type="bars", h="Money is the biggest gap in the records", sub="Share of projects with nothing recorded.", f="p0", max=100, items=[dict(l=k, v=v) for k, v in gaps.items()]),
  dict(type="bars", lw=260, h="Agriculture and health lead", sub="Number of projects in the six largest sectors. Projects with no sector are left out.", f="n0", items=[dict(l=i, v=int(v)) for i, v in sec.items()])],
 table=dict(h="Funders with 10 or more projects", sort="projects", cols=[["Funding Source", "Funder"], ["projects", "Projects", "n0"], ["running", "Running", "n0"], ["overdue", "Past end date", "n0"], ["nomoney", "No amount recorded", "p0"]], rows=f.to_dict("records")),
 limits=["The records are from 2014. They show how a tracker can be built and checked, not where these projects stand today.", "A project marked as running after its end date may be late, may have been extended, or may simply not have been updated. The data cannot tell these apart.", "Blank amounts mean the figure was not recorded. They do not mean nothing was spent.", "The database covers donor projects reported to the government and is not a full list."],
 findings=[f"{o} of {rn} projects marked as running were past their planned end date.", f"{gaps['Money promised']:.0f}% have no commitment recorded and {gaps['Money spent']:.0f}% have no spending recorded.", "Any total of aid by state or sector from this database would be badly understated."],
 method=["Joined two tables one to one on project number.", "Used 1 October 2014, the newest date in the tracker, as the reporting date.", "Treated blank and Unspecified as missing. Projects marked Nationwide were counted as having a location."],
 source='AidData, Nigeria AIMS Geocoded Research Release, Level 1, version 1.3.2, from <a href="https://github.com/AidData-WM/public_datasets">AidData public datasets</a>. Based on the Government of Nigeria\'s Development Assistance Database.',
 card=f"Turns the government's database of 376 donor projects into a status tracker. {o} of {rn} running projects were past their planned end date, and most have no record of how much money was promised."))
