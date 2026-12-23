"""Load the World Bank indicator files into one SQLite database (sdg.db).
Run from the project folder: python scripts/01_load.py"""
import sqlite3
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
COUNTRIES = {"ben":"Benin","bfa":"Burkina Faso","cpv":"Cabo Verde","civ":"Cote d'Ivoire","gmb":"Gambia","gha":"Ghana",
 "gin":"Guinea","gnb":"Guinea-Bissau","lbr":"Liberia","mli":"Mali","mrt":"Mauritania","ner":"Niger","nga":"Nigeria",
 "sen":"Senegal","sle":"Sierra Leone","tgo":"Togo"}
# code, name, unit, SDG target, direction, target rule, target value
INDICATORS = [
 ("sh_dyn_mort","Under-5 mortality","deaths per 1,000 live births","3.2","down","absolute",25),
 ("sh_dyn_nmrt","Newborn mortality","deaths per 1,000 live births","3.2","down","absolute",12),
 ("sh_sta_mmrt","Maternal mortality","deaths per 100,000 live births","3.1","down","absolute",70),
 ("sh_tbs_incd","Tuberculosis incidence","new cases per 100,000 people","3.3","down","cut from 2015",0.80),
 ("sh_mlr_incd_p3","Malaria incidence","new cases per 1,000 people at risk","3.3","down","cut from 2015",0.90),
 ("sh_imm_idpt","DTP3 vaccine coverage","% of children aged 12 to 23 months","3.b","up","absolute",90),
 ("sh_h2o_basw_zs","Basic drinking water","% of population","6.1 proxy","up","absolute",99),
]
con = sqlite3.connect(ROOT/"data/clean/sdg.db")
pd.DataFrame([(k.upper(),v) for k,v in COUNTRIES.items()], columns=["iso3","country"]).to_sql("dim_country",con,index=False,if_exists="replace")
pd.DataFrame(INDICATORS, columns=["indicator","indicator_name","unit","sdg","direction","target_rule","target_value"]).to_sql("dim_indicator",con,index=False,if_exists="replace")
frames=[]
for code,*_ in INDICATORS:
    d=pd.read_csv(ROOT/f"data/raw/{code}.csv"); d.columns=["geo","year","value"]
    d=d[d.geo.isin(COUNTRIES)].assign(iso3=lambda x:x.geo.str.upper(), indicator=code)
    assert not d.duplicated(["iso3","year"]).any() and d.value.notna().all()
    frames.append(d[["iso3","indicator","year","value"]])
f=pd.concat(frames); f.to_sql("fact_value",con,index=False,if_exists="replace")
con.execute("CREATE UNIQUE INDEX ux ON fact_value(indicator,iso3,year)"); con.commit()
print(f.groupby("indicator").agg(rows=("value","size"),countries=("iso3","nunique"),last=("year","max")))
