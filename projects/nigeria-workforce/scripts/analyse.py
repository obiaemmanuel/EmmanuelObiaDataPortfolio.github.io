import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

ag, ind, sv, wg, vu = [wdi(RAW/f"{c}.csv") for c in ["sl_agr_empl_zs", "sl_ind_empl_zs", "sl_srv_empl_zs", "sl_emp_work_zs", "sl_emp_vuln_zs"]]
C = ["nga", "gha", "ken", "zaf", "egy", "eth", "sen", "civ"]; v = lambda d, c="nga", y=2025: value(d, c, y)
rows = [dict(country=NAMES[c], wage=v(wg, c), vulnerable=v(vu, c), farming=v(ag, c), services=v(sv, c)) for c in C]; pd.DataFrame(rows).to_csv(CLEAN/"employment_2025.csv", index=False)
assert min(rows, key=lambda r: r["wage"])["country"] == "Nigeria" and round(100/v(wg)) == 7
write(ROOT, dict(name="Nigeria Workforce Analysis", line2="ILO Employment Estimates, 1991 to 2025", tags="Python &bull; Labour Market &bull; SDG 8",
 h1="Only one in seven Nigerian workers is a paid employee",
 lead="How Nigerians work, using International Labour Organization (ILO) estimates. Work has moved from farms to services, but few people have wages or the protection that comes with them.",
 kpis=[(f"{v(wg):.0f}%", "of workers are employees with a wage or salary, the lowest of eight countries"), (f"{v(vu):.0f}%", "work for themselves or their family without employees, which the ILO calls vulnerable work"), (f"{v(ag):.0f}%", f"work in farming, down from {v(ag, y=1991):.0f}% in 1991"), (f"{v(sv):.0f}%", f"work in services, up from {v(sv, y=1991):.0f}% in 1991")],
 charts=[dict(type="line", h="Services overtook farming", sub="Share of Nigerian workers in each part of the economy.", f="p0", max=60, series=[dict(name="Services", pts=series(sv, "nga")), dict(name="Farming", pts=series(ag, "nga")), dict(name="Industry", pts=series(ind, "nga"))]),
  dict(type="bars", h="Nigeria has the smallest share of paid employees", sub="Workers with a wage or salary, 2025.", f="p0", max=100, items=[dict(l=r["country"], v=r["wage"], hl=r["country"] == "Nigeria") for r in sorted(rows, key=lambda r: r["wage"])]),
  dict(type="line", h="Vulnerable work is falling very slowly", sub="Nigerian workers who work for themselves without employees or help in a family business.", f="p0", max=100, series=[dict(name="Nigeria", pts=series(vu, "nga"))])],
 table=dict(h="All countries, 2025", sort="vulnerable", cols=[["country", "Country"], ["wage", "Paid employees", "p1"], ["vulnerable", "Vulnerable work", "p1"], ["farming", "Farming", "p1"], ["services", "Services", "p1"]], rows=rows),
 limits=["These are ILO model estimates and not direct counts, so they can differ from Nigeria's own labour force surveys.", "Vulnerable work is an international label. Some people in it earn well and choose it.", "The data has no pay, skills or state detail."],
 findings=[f"Only {v(wg):.1f}% of Nigerian workers were paid employees in 2025, against {v(wg, 'gha'):.1f}% in Ghana and {v(wg, 'zaf'):.1f}% in South Africa.", f"Farming's share fell from {v(ag, y=1991):.1f}% to {v(ag):.1f}% between 1991 and 2025.", f"Vulnerable work fell only from {v(vu, y=1991):.1f}% to {v(vu):.1f}% over the same 34 years."],
 method=["Read five ILO modelled series from the World Development Indicators.", "Compared Nigeria with seven African countries for 2025, the latest year."],
 source=WDI+" Original source: ILO modelled estimates.",
 card="Uses ILO estimates to show how Nigerians earn a living. Services have overtaken farming since 1991, yet only about one worker in seven is a paid employee, the lowest share of eight African countries compared."))
