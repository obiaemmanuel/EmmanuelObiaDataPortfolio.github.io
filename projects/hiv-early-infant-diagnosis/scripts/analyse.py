import sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write, wdi, series, value, latest, NAMES, WDI

e = pd.read_csv(RAW/"unicef_eid_coverage.csv", dtype=str); e["year"] = e.year.astype(int)
e["capped"] = e.eid_coverage.str.contains("[<>]")                 # published only as >95 or <1
e["value"] = e.eid_coverage.str.replace("[<>]", "", regex=True).astype(float)
m = pd.read_csv(RAW/"unicef_pmtct_2025.csv"); g = pd.read_csv(RAW/"unicef_nigeria_pmtct.csv")
e.to_csv(CLEAN/"eid_coverage_clean.csv", index=False)
ng = e[e.country == "Nigeria"].sort_values("year"); v = ng.set_index("year").value
now = e[e.year == 2025].merge(m, on="country").sort_values("value"); mt = m.sort_values("transmission_rate", ascending=False)
assert v[2025] == 51 and v[2024] == 30 and v[2019] == 48 and v[2022] == 22 and mt.iloc[0].country == "Nigeria"
hl = lambda c: c == "Nigeria"
write(ROOT, dict(name="HIV Early Infant Diagnosis in Nigeria", line2="UNICEF and UNAIDS Data, 2010 to 2025", tags="Python &bull; HIV &bull; EID &bull; Public Health",
 h1="Half of HIV-exposed babies in Nigeria now get tested on time",
 lead="Babies born to women living with HIV should have a virological test within two months of birth. This compares Nigeria with ten other African countries on testing, on treatment for pregnant women, and on how often HIV still passes to the child.",
 kpis=[("51%", "of HIV-exposed infants in Nigeria tested within two months in 2025"), ("30%", "a year earlier. Coverage has jumped before, to 48% in 2019, then fell to 22% by 2022"), ("20.4", "children infected for every 100 births to women living with HIV, the highest of the 11 countries"), ("61%", "of pregnant women with HIV on treatment in Nigeria, down from 82% in 2015")],
 charts=[dict(type="line", h="Testing has risen, but not steadily", sub="Infants in Nigeria born to women living with HIV who had a virological test within two months of birth.", f="p0", max=100, ref=dict(v=95, l="95% goal"), series=[dict(name="Nigeria", pts=ng[["year", "value"]].values.tolist())]),
  dict(type="bars", h="Only Cameroon and Zambia tested a smaller share", sub="Infants tested within two months, 2025.", f="p0", max=100, items=[dict(l=r.country, v=r.value, hl=hl(r.country)) for r in now.itertuples()]),
  dict(type="bars", h="Nigeria has the highest rate of transmission to children", sub="Children newly infected for every 100 women living with HIV who gave birth, 2025.", f="n1", items=[dict(l=r.country, v=r.transmission_rate, hl=hl(r.country)) for r in mt.itertuples()]),
  dict(type="line", h="Fewer pregnant women are getting treatment", sub="Pregnant women living with HIV in Nigeria who received antiretroviral medicine.", f="p0", max=100, series=[dict(name="Nigeria", pts=g[["year", "pregnant_women_on_arv"]].values.tolist())])],
 table=dict(h="All countries, 2025", sort="transmission_rate", cols=[["country", "Country"], ["value", "Infants tested", "p0"], ["pregnant_women_on_arv", "Pregnant women treated, %"], ["transmission_rate", "Infected per 100 births", "n1"]], rows=now[["country", "value", "pregnant_women_on_arv", "transmission_rate"]].to_dict("records")),
 limits=["The figures are UNAIDS and UNICEF estimates that are revised every year. Large yearly jumps can reflect changes in reporting as well as in services.", "Coverage counts infants tested. It does not show how fast results came back or whether infected babies started treatment.", "Values published only as above 95% or below 1% are drawn at 95 and 1.", "The 11 countries were chosen for comparison and do not represent all of Africa.", "This uses published national data only. It contains no data from any employer or programme."],
 findings=["Coverage in Nigeria reached 51% in 2025, up from 14% in 2010.", "The rise has not been steady: 48% in 2019, 22% in 2022, 30% in 2024.", "Nigeria's transmission rate, 20.4 per 100 births, is the highest of 11 countries. South Africa's is 1.7.", "Treatment of pregnant women in Nigeria fell from 82% in 2015 to 61% in 2025. Testing babies finds infections, but treating mothers prevents them."],
 method=["Read three indicators from the UNICEF data warehouse: HVA_PED_EID_CVG, HVA_PMTCT_ARV_CVG and HVA_PMTCT_MTCT.", "Kept the published text values and flagged those that are capped.", "Checked Nigeria's 2025 figure against UNICEF's Nigeria HIV country profile."],
 source='UNICEF Data Warehouse, from Global AIDS Monitoring and UNAIDS 2026 estimates, read 23 December 2026 at <a href="https://data.unicef.org/topic/hivaids/">data.unicef.org</a>.',
 card="Tracks how many HIV-exposed babies are tested within two months, using UNICEF and UNAIDS data for 11 countries. Nigeria reached 51% in 2025, up from 30% a year earlier, but has the highest rate of mother to child transmission in the group."))
