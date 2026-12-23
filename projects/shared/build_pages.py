"""Turns the cleaned CSV files into data.js for each dashboard. Run from the projects folder after the analyses."""
import json
from pathlib import Path
import pandas as pd
from shapely.geometry import shape, mapping
P=Path(__file__).resolve().parents[1]
def recs(d): return json.loads(d.to_json(orient="records"))
def out(p,o): (P/p/"data.js").write_text("const DATA="+json.dumps(o,separators=(",",":"),ensure_ascii=False)+";",encoding="utf-8")
a="nigeria-health-facility-gap"; g=json.load(open(P/a/"data/raw/geoBoundaries-NGA-ADM1_simplified.geojson"))
sh={}
for f in g["features"]:
    n=f["properties"]["shapeName"]; n="FCT" if "Capital" in n else n
    m=mapping(shape(f["geometry"]).simplify(.008)); polys=m["coordinates"] if m["type"]=="MultiPolygon" else [m["coordinates"]]
    sh[n]=[[[round(x,3),round(y,3)] for x,y,*_ in r] for p_ in polys for r in p_ if len(r)>6]
out(a,{"states":recs(pd.read_csv(P/a/"data/clean/state_indicators.csv")),"shapes":sh,"summary":json.load(open(P/a/"data/clean/summary.json"))})
b="west-africa-sdg3-tracker"; c=P/b/"data/clean"
out(b,{"res":recs(pd.read_csv(c/"projections_2030.csv")),"series":recs(pd.read_csv(c/"series_with_projection.csv")),"ind":recs(pd.read_csv(P/b/"powerbi/dim_indicator.csv",dtype={"sdg":str})),"score":recs(pd.read_csv(c/"backtest_scores.csv"))})
d="humanitarian-funding-gap"
out(d,{"rows":recs(pd.read_csv(P/d/"data/clean/country_funding_displacement.csv")),"summary":json.load(open(P/d/"data/clean/summary.json"))})
