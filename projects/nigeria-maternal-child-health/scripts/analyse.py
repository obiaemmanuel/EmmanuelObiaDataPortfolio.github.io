import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

br, an, me, st, u5 = [wdi(RAW/f"{c}.csv") for c in ["sh_sta_brtc_zs", "sh_sta_anvc_zs", "sh_imm_meas", "sh_sta_stnt_zs", "sh_dyn_mort"]]
C = ["nga", "gha", "ken", "eth", "sen", "civ", "rwa", "ben", "ner"]
items = lambda d, yr=True: [dict(l=NAMES[r.iso3]+(f" ({r.year})" if yr else ""), v=r.value, hl=r.iso3 == "nga") for r in latest(d, C).sort_values("value").itertuples()]
rows = [dict(country=NAMES[c], **{k: float(latest(d, [c]).value.iloc[0]) for k, d in [("births", br), ("antenatal", an), ("measles", me), ("under5", u5)]}) for c in C]
pd.DataFrame(rows).to_csv(CLEAN/"latest_values.csv", index=False)
assert value(br, "nga", 2022) == 50.7 and value(br, "nga", 2013) == 35.2 and value(me, "nga", 2024) == 57 and value(an, "nga", 2018) == 67
write(ROOT, dict(name="Nigeria Maternal and Child Health", line2="World Bank Data, 1990 to 2024", tags="Python &bull; Maternal Health &bull; Child Health &bull; SDG 3",
 h1="Half of births in Nigeria still happen without skilled care",
 lead="Care before birth, care at birth and childhood vaccination in Nigeria, compared with eight other African countries. The figures come from household surveys and from WHO and UNICEF estimates.",
 kpis=[("51%", "of births attended by skilled staff in 2022, up from 35% in 2013"), ("67%", "of pregnant women saw a health worker at least once, in 2018"), ("57%", "of children vaccinated against measles in 2024, up from 42% in 2015"), ("34%", "of children under five too short for their age in 2021, down from 43% in 2003")],
 charts=[dict(type="line", h="Skilled care at birth has climbed since 2013", sub="Births in Nigeria attended by skilled health staff. Each dot is a survey.", f="p0", max=100, series=[dict(name="Nigeria", pts=series(br, "nga", 1990))]),
  dict(type="bars", h="Most comparison countries are well ahead", sub="Births attended by skilled staff, latest survey for each country.", f="p0", max=100, items=items(br)),
  dict(type="line", h="Measles vaccination is recovering slowly", sub="Children aged 12 to 23 months vaccinated against measles in Nigeria.", f="p0", max=100, ref=dict(v=95, l="95% needed to prevent outbreaks"), series=[dict(name="Nigeria", pts=series(me, "nga", 1990))]),
  dict(type="bars", h="Only Benin has lower measles coverage", sub="Measles vaccination coverage, 2024.", f="p0", max=100, items=items(me, False))],
 table=dict(h="Latest value for each country", sort="under5", cols=[["country", "Country"], ["births", "Skilled care at birth", "p1"], ["antenatal", "Seen before birth", "p1"], ["measles", "Measles vaccine", "p0"], ["under5", "Under-5 deaths per 1,000", "n1"]], rows=rows),
 limits=["Survey years differ between countries, so small gaps should be ignored.", "National averages hide very large differences between Nigeria's states and between rich and poor households. State survey data would be the next step.", "One visit during pregnancy is a low bar. WHO advises eight contacts.", "The 2011 birth figure stands apart from the surveys on either side of it, so the spike may reflect a different survey and not a real change."],
 findings=["Skilled care at birth rose from 35.2% in 2013 to 50.7% in 2022.", "Of nine countries, only Niger and Ethiopia have lower latest figures for skilled care at birth.", "Measles coverage was 57% in 2024. Only Benin, at 44%, was lower."],
 method=["Read five World Development Indicators and took the latest value for each country, with its year shown.", "Compared Nigeria with eight countries in West and East Africa, chosen by the author."],
 source=WDI+" Drawn from DHS and MICS surveys, WHO and UNICEF.",
 card="Compares care during pregnancy, care at birth and childhood vaccination in Nigeria with eight African countries. Skilled care at birth rose from 35% in 2013 to 51% in 2022, but most comparison countries are far ahead."))
