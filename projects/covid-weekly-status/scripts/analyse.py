import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

def load(k):
    x = pd.read_csv(RAW/f"jhu_nigeria_{k}.csv").iloc[0, 4:].astype(int); x.index = pd.to_datetime(x.index, format="%m/%d/%y"); return x
c, d = load("confirmed"), load("deaths")
fixes = int((c.diff() < 0).sum()+(d.diff() < 0).sum())       # days when the running total was corrected downwards
wk = pd.DataFrame({"cases": c.resample("W").last().diff(), "deaths": d.resample("W").last().diff()}).dropna()
vx = pd.read_csv(RAW/"owid_nigeria_vaccinations.csv", parse_dates=["date"]).set_index("date")
wk.to_csv(CLEAN/"weekly_cases_deaths.csv")
def wave(n, a, b):
    k = c[b]-c[pd.Timestamp(a)-pd.Timedelta(days=1)]; m = d[b]-d[pd.Timestamp(a)-pd.Timedelta(days=1)]; return dict(wave=n, start=a, end=b, cases=k, deaths=m, cfr=m/k*100)
W = pd.DataFrame([wave("First, May to October 2020", "2020-05-01", "2020-10-31"), wave("Second, December 2020 to March 2021", "2020-12-01", "2021-03-31"), wave("Third, July to October 2021", "2021-07-01", "2021-10-31"), wave("Fourth, December 2021 to January 2022", "2021-12-01", "2022-01-31")])
W.to_csv(CLEAN/"waves.csv", index=False); pk = wk.cases.idxmax(); full = vx.people_fully_vaccinated.dropna().iloc[-1]
assert pk == pd.Timestamp("2021-12-26") and c.iloc[-1] == 266598 and d.iloc[-1] == 3155
pts = lambda s, w=wk.index: [[i.strftime("%Y-%m-%d"), int(max(0, x))] for i, x in s.items()]
write(ROOT, dict(name="Nigeria COVID-19 Weekly Status Report", line2="Cases, Deaths and Vaccination, 2020 to 2023", tags="Python &bull; Surveillance &bull; Epidemiology &bull; Reporting",
 h1="Nigeria's biggest COVID week by cases brought far fewer deaths than earlier peaks",
 lead="Daily counts for Nigeria turned into the weekly status view that health teams use: how many cases, how many deaths, and how each wave compared with the last.",
 kpis=[(f"{wk.cases.max():,.0f}", "cases reported in the week ending 26 December 2021, the highest of any week"), (f"{wk.deaths[pk]:.0f}", f"deaths reported that same week. The worst week for deaths had {wk.deaths.max():.0f}"), (f"{c.iloc[-1]:,}", "confirmed cases in total by 9 March 2023, when the source stopped"), (f"{full/1e6:.0f}m", "people fully vaccinated by November 2023")],
 charts=[dict(type="line", dates=True, h="Four waves of confirmed cases", sub="New confirmed cases each week.", f="n0", series=[dict(name="Cases", pts=pts(wk.cases))]),
  dict(type="line", dates=True, h="Deaths did not follow the last wave up", sub="New confirmed deaths each week.", f="n0", series=[dict(name="Deaths", pts=pts(wk.deaths))]),
  dict(type="bars", lw=300, h="Each case in the fourth wave was far less likely to be fatal", sub="Reported deaths for every 100 confirmed cases in each wave.", f="n1", items=[dict(l=r.wave, v=r.cfr, n=f"{r.deaths:,} deaths among {r.cases:,} cases") for r in W.itertuples()])],
 table=dict(h="The four waves", sort="start", cols=[["wave", "Wave"], ["start", "From"], ["end", "To"], ["cases", "Cases", "n0"], ["deaths", "Deaths", "n0"], ["cfr", "Deaths per 100 cases", "n1"]], rows=W.to_dict("records")),
 limits=["Nigeria tested few people, so true infections and deaths were far higher than these counts.", "Deaths per case fell for several possible reasons: the Omicron variant, immunity from past infection, vaccines and changes in who was tested. This data cannot separate them.", "The wave dates were set by eye from the weekly chart.", f"The source corrected its running totals downwards on {fixes} days. Weekly totals absorb most of this, and weeks below zero are drawn as zero."],
 findings=[f"The week ending 26 December 2021 had {wk.cases.max():,.0f} cases and {wk.deaths[pk]:.0f} deaths.", f"Deaths per 100 cases were {W.cfr[0]:.1f} in the first wave and {W.cfr[3]:.1f} in the fourth.", f"The second wave had the most cases, {W.cases[1]:,}, while the first had the most deaths, {W.deaths[0]:,}."],
 method=["Turned running totals into weekly new counts, ending on Sundays.", "Compared four waves on cases, deaths and deaths per 100 cases."],
 source='Cases and deaths: <a href="https://github.com/CSSEGISandData/COVID-19">Johns Hopkins University CSSE</a>, CC BY 4.0. Vaccinations: <a href="https://github.com/owid/covid-19-data">Our World in Data</a>, CC BY 4.0.',
 card="Turns daily COVID-19 counts for Nigeria into a weekly status report. The week with the most cases, in December 2021, had only 38 deaths, and deaths per case in the fourth wave were a fraction of the first."))
