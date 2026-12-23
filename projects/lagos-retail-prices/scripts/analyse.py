import sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW, CLEAN = ROOT/"data/raw", ROOT/"data/clean"
sys.path.insert(0, str(ROOT.parent/"shared"))
from story import write

d = pd.read_csv(RAW/"wfp_lagos.csv", parse_dates=["date"])
FOODS = {"Rice (imported)": "Imported rice", "Cowpeas (brown)": "Brown beans", "Cowpeas (white)": "White beans", "Groundnuts (shelled)": "Groundnuts", "Maize (white)": "White maize",
         "Maize (yellow)": "Yellow maize", "Millet": "Millet", "Sorghum (brown)": "Brown sorghum", "Sorghum (white)": "White sorghum"}
assert not d.duplicated(["date", "commodity", "unit", "pricetype"]).any()
d = d[d.commodity.isin(FOODS)].copy()
d["kg"] = d.unit.map(lambda u: 1.0 if u == "KG" else float(u.split()[0]))   # "100 KG" -> 100
d["naira_kg"] = d.price / d.kg; d["food"] = d.commodity.map(FOODS)
p = d.pivot_table(index=["food", "date"], columns="pricetype", values="naira_kg").dropna().reset_index()
p["markup"] = (p.Retail / p.Wholesale - 1) * 100
assert p.markup.between(0, 100).all()
p.round({"Retail": 2, "Wholesale": 2, "markup": 2}).to_csv(CLEAN/"lagos_prices_per_kg.csv", index=False)

p["year"] = p.date.dt.year
yr = p[p.year.between(2020, 2022)]; n = yr.groupby(["food", "year"]).size(); assert n.min() >= 8, n
by = yr.groupby(["food", "year"]).markup.median().unstack()
mon = p[p.date >= "2020-01-01"].groupby("date").markup.median()
a, b = p[(p.date.dt.year == 2020) & (p.date.dt.month == 12)], p[(p.date.dt.year == 2022) & (p.date.dt.month == 12)]
A, B = a.set_index("food"), b.set_index("food"); assert len(A) == len(B) == 9
g = pd.DataFrame(dict(shop=(B.Retail/A.Retail-1)*100, stock=(B.Wholesale/A.Wholesale-1)*100, m=B.markup, r=B.Retail, w=B.Wholesale))
m20, m22 = [yr[yr.year == y].markup.median() for y in (2020, 2022)]
squeezed = int((by[2022] < by[2020]).sum()); faster = int((g.stock > g.shop).sum())
assert (round(m20), round(m22), squeezed, faster) == (28, 21, 9, 7)
rows = [dict(food=f, w=g.w[f], r=g.r[f], m=g.m[f], stock=g.stock[f], shop=g["shop"][f]) for f in g.index]
bar = lambda s, hl=(), nd=0: [dict(l=k, v=float(v), hl=k in hl) for k, v in s.sort_values(ascending=False).items()]
pts = [[t.year + (t.month - 1) / 12, float(v)] for t, v in mon.items()]
write(ROOT, dict(name="Lagos Retail Price and Margin Analysis", line2="Nine Staple Foods, 2020 to 2023", tags="Python &bull; Retail &bull; Pricing &bull; Lagos",
 h1="Lagos food sellers kept a smaller markup as prices rose",
 lead="Wholesale and retail prices for nine staple foods in Lagos, recorded by the World Food Programme (WFP). The gap between the two shows how much room a shop has to cover rent, transport and profit.",
 kpis=[("28% to 21%", "is how far the typical retail markup fell between 2020 and 2022"), ("9 of 9", "foods had a smaller markup in 2022 than in 2020"), ("7 of 9", "foods rose faster at wholesale than in shops, December 2020 to December 2022"), (f"{g.stock['White beans']:.0f}%", f"rise in the wholesale price of white beans in those two years. Shops raised theirs {g['shop']['White beans']:.0f}%")],
 charts=[dict(type="line", h="The markup shrank by about a quarter", sub="Middle markup of nine foods in Lagos each month: how far the retail price is above wholesale.", f="p0", max=50, series=[dict(name="Markup", pts=pts)]),
  dict(type="bars", h="Beans and millet left sellers the least room", sub="Retail price above wholesale price, December 2022.", f="p0", max=40, items=bar(g.m, ("White beans", "Millet", "Brown beans"))),
  dict(type="bars", h="Wholesale prices of beans rose most", sub="Rise in wholesale price, December 2020 to December 2022.", f="p0", max=120, items=bar(g.stock, ("White beans", "Brown beans")))],
 table=dict(h="Naira per kilogram, December 2022", sort="m", cols=[["food", "Food"], ["w", "Wholesale", "n0"], ["r", "Retail", "n0"], ["m", "Markup", "p0"], ["stock", "Wholesale rise in two years", "p0"], ["shop", "Retail rise in two years", "p0"]], rows=rows),
 limits=["These are market prices, not the accounts of any shop. The markup is before rent, transport, spoilage and wages, so it is not profit.", "Lagos is recorded as one market, and prices for the state stop in January 2023. They do not show the sharp rises that followed.", "Gari and local rice were left out. Their recorded retail price is about 2.4 times wholesale, which suggests the sack size in the source is wrong.", "Prices are not adjusted for inflation. The markup is a ratio, so inflation does not distort it."],
 findings=["The typical retail markup in Lagos fell from 28% in 2020 to 21% in 2022.", "It fell for all nine foods.", "Seven of nine foods rose faster at wholesale than at retail between December 2020 and December 2022."],
 method=["Took all Lagos records from the WFP price file downloaded on 6 October 2026.", "Turned every price into naira per kilogram and matched wholesale with retail for the same food and month.", "Used the middle value (median) across foods and months, so one odd price cannot move the result."],
 source='World Food Programme, Food Prices for Nigeria, published on the <a href="https://data.humdata.org/dataset/wfp-food-prices-for-nigeria">Humanitarian Data Exchange</a>, CC BY-IGO. Copy dated 6 October 2026 from <a href="https://github.com/Chichay317/food-price-forecasting-northeast-nigeria">a public repository</a>.',
 card="Compares wholesale and retail prices of nine staple foods in Lagos, using World Food Programme records. The typical shop markup fell from 28% in 2020 to 21% in 2022, and beans left sellers the least room."))
