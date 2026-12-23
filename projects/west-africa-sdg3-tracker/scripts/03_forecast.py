"""Choose a forecasting method by backtest, then project each series to 2030.
Run after 01_load.py: python scripts/03_forecast.py"""
import sqlite3, json
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; CLEAN = ROOT/"data/clean"; PBI = ROOT/"powerbi"
con = sqlite3.connect(CLEAN/"sdg.db")
con.executescript((ROOT/"scripts/02_queries.sql").read_text())
f = pd.read_sql("SELECT * FROM fact_value", con); ind = pd.read_sql("SELECT * FROM dim_indicator", con).set_index("indicator")
ctry = pd.read_sql("SELECT * FROM dim_country", con).set_index("iso3").country
tgt = pd.read_sql("SELECT * FROM v_target", con).set_index(["iso3","indicator"]).target_2030
latest = pd.read_sql("SELECT * FROM v_latest", con).set_index(["iso3","indicator"])
PCT = {"sh_imm_idpt","sh_h2o_basw_zs"}

# Percentages are modelled on the logit scale so they cannot pass 100. Rates use the log scale.
def fwd(v, pct): 
    if pct: p=np.clip(v,0.5,99.5)/100; return np.log(p/(1-p))
    return np.log(np.maximum(v,0.05))
def inv(z, pct): return 100/(1+np.exp(-z)) if pct else np.exp(z)
def project(years, vals, horizon, method, pct):
    """Start at the last observed point and carry a recent trend forward."""
    if method=="no change": return np.repeat(vals[-1], horizon)
    n={"trend 5y":5,"trend 10y":10,"damped 10y":10}[method]
    z=fwd(vals,pct); k=min(n+1,len(z)); slope=np.polyfit(years[-k:],z[-k:],1)[0]
    h=np.arange(1,horizon+1)
    steps=np.cumsum(0.9**h) if method=="damped 10y" else h
    return inv(z[-1]+slope*steps,pct)
METHODS=["no change","trend 5y","trend 10y","damped 10y"]

# Backtest: stand in each origin year, project 6 years ahead, compare with what was later published.
H=6; rows=[]
for (iso,i),g in f.groupby(["iso3","indicator"]):
    g=g.sort_values("year"); y,v=g.year.values,g.value.values; pct=i in PCT
    for o in range(len(y)-H-5, len(y)-H):
        if o<11: continue
        for m in METHODS:
            p=project(y[:o+1],v[:o+1],H,m,pct)[-1]; a=v[o+H]
            rows.append((iso,i,m,int(y[o]),p,a,p-a,float(fwd(p,pct)-fwd(a,pct))))
bt=pd.DataFrame(rows,columns=["iso3","indicator","method","origin","predicted","actual","error","t_error"])
score=bt.assign(ae=bt.error.abs()).groupby(["indicator","method"]).ae.mean().unstack()[METHODS]
best=score.idxmin(axis=1)
# 80% range: 10th to 90th percentile of the backtest errors for the chosen method, all countries pooled
band={i:np.quantile(bt[(bt.indicator==i)&(bt.method==best[i])].t_error,[.1,.9]) for i in ind.index}

out=[]; paths=[]
for (iso,i),g in f.groupby(["iso3","indicator"]):
    g=g.sort_values("year"); y,v=g.year.values,g.value.values; pct=i in PCT; h=2030-y[-1]
    p=project(y,v,h,best[i],pct); lo,hi=[inv(fwd(p[-1],pct)-e,pct) for e in band[i][::-1]]
    t=tgt[(iso,i)]; down=ind.direction[i]=="down"; ok=lambda x:(x<=t) if down else (x>=t)
    if ok(v[-1]): st="Already met"
    elif ok(p[-1]): st="On course"
    elif ok(lo if down else hi): st="Within reach"
    else: st="Off course"
    r=dict(iso3=iso,country=ctry[iso],indicator=i,latest_year=int(y[-1]),latest_value=v[-1],projected_2030=p[-1],low_2030=min(lo,hi),high_2030=max(lo,hi),target_2030=t,status=st)
    if down:
        r["yearly_change_needed_pct"]=100*((t/v[-1])**(1/h)-1) if not ok(v[-1]) else 0
        k=min(11,len(v)); r["recent_yearly_change_pct"]=100*(np.exp(np.polyfit(y[-k:],np.log(np.maximum(v[-k:],.05)),1)[0])-1)
    else:
        r["yearly_change_needed_pct"]=(t-v[-1])/h if not ok(v[-1]) else 0
        k=min(11,len(v)); r["recent_yearly_change_pct"]=np.polyfit(y[-k:],v[-k:],1)[0]
    r["pct_change_since_2015"]=latest.loc[(iso,i),"pct_change_since_2015"]; r["regional_rank"]=latest.loc[(iso,i),"regional_rank"]
    out.append(r)
    paths+= [(iso,i,int(a),float(b),"observed") for a,b in zip(y,v) if a>=2000]+[(iso,i,int(y[-1])+k+1,float(b),"projected") for k,b in enumerate(p)]
res=pd.DataFrame(out).round(3); res.to_csv(CLEAN/"projections_2030.csv",index=False)
score.round(3).assign(chosen=best).to_csv(CLEAN/"backtest_scores.csv"); bt.round(4).to_csv(CLEAN/"backtest_detail.csv",index=False)
path=pd.DataFrame(paths,columns=["iso3","indicator","year","value","kind"]).round(3); path.to_csv(CLEAN/"series_with_projection.csv",index=False)
pd.read_sql("SELECT * FROM v_wide",con).round(2).to_csv(CLEAN/"wide_2009_onwards.csv",index=False)
path.to_csv(PBI/"fact_series.csv",index=False); res.drop(columns="country").to_csv(PBI/"fact_target_status.csv",index=False)
ind.reset_index().to_csv(PBI/"dim_indicator.csv",index=False); ctry.reset_index().to_csv(PBI/"dim_country.csv",index=False)
con.commit()
if __name__=="__main__":
    print(score.round(2).assign(best=best).to_string())
    # share of backtest points inside the 80% range, leaving each country out in turn
    cov=[]
    for i in ind.index:
        b=bt[(bt.indicator==i)&(bt.method==best[i])]
        for iso in b.iso3.unique():
            q=np.quantile(b[b.iso3!=iso].t_error,[.1,.9]); e=b[b.iso3==iso].t_error; cov+=[(i,x) for x in e.between(*q)]
    print("leave one country out coverage of 80% range\n",pd.DataFrame(cov).groupby(0)[1].mean().round(2))
    print(res.pivot(index="country",columns="indicator",values="status").to_string())
    print(res.status.value_counts()); print(res[res.iso3=="NGA"].T.to_string())
