import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

ge, oop, pc, ext = [wdi(RAW/f"{c}.csv") for c in ["sh_xpd_ghed_ge_zs", "sh_xpd_oopc_ch_zs", "sh_xpd_ghed_pc_cd", "sh_xpd_ehex_ch_zs"]]
C = ["nga", "gha", "ken", "zaf", "egy", "eth", "sen", "civ", "rwa"]; Y = 2022; v = lambda d, c: value(d, c, Y)
rows = [dict(country=NAMES[c], budget=v(ge, c), pocket=v(oop, c), percap=v(pc, c), external=v(ext, c)) for c in C]; pd.DataFrame(rows).to_csv(CLEAN/"spending_2022.csv", index=False)
bar = lambda k, rev=False: [dict(l=r["country"], v=r[k], hl=r["country"] == "Nigeria") for r in sorted(rows, key=lambda r: r[k], reverse=rev)]
g = ge[(ge.iso3 == "nga")]; peak = g.loc[g.value.idxmax()]
assert round(v(ge, "nga"), 1) == 4.3 and [r["country"] for r in rows if r["budget"] > 15] == ["South Africa"] and max(rows, key=lambda r: r["pocket"])["country"] == "Nigeria"
write(ROOT, dict(name="Nigeria Health Budget Tracker", line2="Spending Against the 15% Abuja Pledge", tags="Python &bull; Health Financing &bull; Public Finance",
 h1="Nigeria hosted the pledge to spend 15% on health. It spends about 4%.",
 lead="In 2001 African leaders met in Abuja and promised to give at least 15% of government budgets to health. This tracks what Nigeria has spent since, and who pays instead.",
 kpis=[("4.3%", "of government spending went to health in 2022, against a pledge of 15%"), (f"{v(oop, 'nga'):.0f}%", "of all health spending came straight from patients' pockets"), (f"${v(pc, 'nga'):.0f}", "spent by government on each person's health in 2022"), (f"{peak.value:.1f}%", f"the highest share since 2000, reached in {int(peak.year)}")],
 charts=[dict(type="line", h="Nigeria has not come close to the pledge", sub="Government health spending as a share of all government spending.", f="p1", max=18, ref=dict(v=15, l="Abuja pledge, 15%"), series=[dict(name="Nigeria", pts=series(ge, "nga", 2000))]),
  dict(type="bars", h="Of nine countries, only South Africa passes 15%", sub="Share of government spending that went to health, 2022.", f="p1", max=18, ref=dict(v=15, l="15% pledge"), items=bar("budget")),
  dict(type="bars", h="Patients in Nigeria carry most of the cost", sub="Share of all health spending paid directly by households, 2022.", f="p0", max=100, items=bar("pocket", True))],
 table=dict(h="All countries, 2022", sort="pocket", cols=[["country", "Country"], ["budget", "Share of budget", "p1"], ["pocket", "Paid by patients", "p0"], ["percap", "Government spending per person, US$", "n0"], ["external", "From donors", "p1"]], rows=rows),
 limits=["The source repeats the same share for Nigeria (4.30796%) for 2021, 2022 and 2023. That suggests later years were carried forward, so treat them as provisional.", "The figure covers all levels of government as estimated by WHO. It is not the federal health ministry's budget line.", "Dollar amounts move with the exchange rate as well as with spending.", "The comparison countries were chosen by the author."],
 findings=["Nigeria put 4.3% of government spending into health in 2022.", f"Patients paid {v(oop, 'nga'):.0f}% of all health spending directly, the highest of nine countries.", "South Africa, at 16.9%, is the only one of the nine above 15%."],
 method=["Read four WHO health expenditure series from the World Development Indicators.", "Used 2022 for the comparison because all nine countries have a value for that year."],
 source=WDI+" Original source: WHO Global Health Expenditure Database.",
 card="Measures Nigeria's health spending against the 15% pledge African leaders made in Abuja in 2001. Government gave health about 4% of its spending in 2022, and patients paid about three quarters of all health costs themselves."))
