"""Writes index.html, README.md and card.json for a project from one description, so the page and the README always agree."""
import json, re
from pathlib import Path
import numpy as np, pandas as pd
REPO = "https://github.com/obiaemmanuel/EmmanuelObiaDataPortfolio.github.io/tree/main/projects"
WDI = 'World Bank World Development Indicators, October 2026 copy published by <a href="https://github.com/open-numbers/ddf--open_numbers--world_development_indicators">Open Numbers</a>.'
NAMES = {"nga":"Nigeria","gha":"Ghana","ken":"Kenya","zaf":"South Africa","egy":"Egypt","eth":"Ethiopia","sen":"Senegal","civ":"Cote d'Ivoire","rwa":"Rwanda","ben":"Benin","ner":"Niger"}

def wdi(path):
    d = pd.read_csv(path); d.columns = ["iso3", "year", "value"]; return d
def series(d, c, since=1900): return d[(d.iso3 == c) & (d.year >= since)][["year", "value"]].values.tolist()
def value(d, c, y): return float(d[(d.iso3 == c) & (d.year == y)].value.iloc[0])
def latest(d, cs): return d[d.iso3.isin(cs)].sort_values("year").groupby("iso3").tail(1)

def _num(o):
    if isinstance(o, np.integer): return int(o)
    if isinstance(o, np.floating): return round(float(o), 4)
    if isinstance(o, np.bool_): return bool(o)
    raise TypeError(type(o))

def write(root, p):
    root = Path(root); slug = root.name
    data = json.dumps({"charts": p["charts"], "table": p.get("table")}, default=_num, ensure_ascii=False, separators=(",", ":"))
    k = "".join(f'<div class="kpi"><b>{a}</b><span>{b}</span></div>' for a, b in p["kpis"])
    n = "".join(f"<li>{x}</li>" for x in p["limits"])
    t = '<section class="panel"><h2 id="th"></h2><p class="sub">Select a heading to sort.</p><div class="scroll" id="tb"></div></section>' if p.get("table") else ""
    (root/"index.html").write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['name']}</title><meta name="description" content="{p['card']}"><link rel="stylesheet" href="../shared/brief.css"></head><body><div class="wrap">
<div class="top"><a href="../../index.html">Emmanuel Ginika Obia, portfolio</a></div>
<h1>{p['h1']}</h1><p class="lead">{p['lead']}</p><div class="kpis">{k}</div><div id="charts"></div>{t}
<section class="notes"><h2>How to read this</h2><ul>{n}</ul><h2>Sources and code</h2><p>{p['source']} <a href="{REPO}/{slug}">Code, data and method</a></p></section>
</div><script>const PAGE={data};</script><script src="../shared/brief.js"></script><script src="../shared/story.js"></script></body></html>
""", encoding="utf-8")
    md = lambda s: re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", s)
    li = lambda xs: "\n".join("- " + md(x) for x in xs)
    (root/"README.md").write_text(f"# {p['name']}\n\n{md(p['lead'])}\n\n## Main findings\n\n{li(p['findings'])}\n\n## Method\n\n{li(p['method'])}\n\n## Limits\n\n{li(p['limits'])}\n\n## Data\n\n{md(p['source'])}\n\n## Run it\n\n```\npip install {p.get('needs', 'pandas numpy')}\npython scripts/analyse.py\n```\n\nIndependent portfolio project. Not commissioned or reviewed by any organisation named here.\n", encoding="utf-8")
    (root/"card.json").write_text(json.dumps({x: p[x] for x in ("tags", "name", "line2", "card")}, ensure_ascii=False, indent=1), encoding="utf-8")
