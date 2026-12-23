"""Humanitarian funding against displacement, 2024 and 2025.
Run from the project folder: python scripts/analyse.py   Needs pandas, scipy"""
import json
from pathlib import Path
import pandas as pd
from scipy.stats import spearmanr
ROOT=Path(__file__).resolve().parents[1]; RAW,CLEAN,PBI=ROOT/"data/raw",ROOT/"data/clean",ROOT/"powerbi"
f=pd.read_csv(RAW/"fts_plans_2024_2025.csv")
# FTS publishes coverage as well as the two amounts, so recompute it as a transcription check
for y in (2024,2025):
    assert ((100*f[f"fund_{y}"]/f[f"req_{y}"]-f[f"cov_{y}"]).abs()<0.11).all()
u=pd.read_csv(RAW/"unhcr_hosted_2024_2025.csv"); d=pd.read_csv(RAW/"idmc_idps_2024_2025.csv")
h=u.merge(d,on=["year","iso3"],how="left")
h["hosted"]=h.refugees+h.asylum_seekers+h.oip
h["displaced"]=h.idps_idmc.fillna(0)+h.hosted
h["displaced_alt"]=h.idps_unhcr+h.hosted     # second source, used only to test the ranking
for y in (2024,2025):
    f=f.merge(h[h.year==y][["iso3","displaced","displaced_alt","hosted","idps_idmc"]].rename(columns=lambda c:c if c=="iso3" else f"{c}_{y}"),on="iso3",how="left")
f["funding_change_pct"]=100*(f.fund_2025/f.fund_2024-1)
f["coverage_change_points"]=f.cov_2025-f.cov_2024
f["gap_2025"]=f.req_2025-f.fund_2025
for y in (2024,2025): f[f"usd_per_displaced_{y}"]=f[f"fund_{y}"]*1e6/f[f"displaced_{y}"]
# Countries with no internal displacement figure cannot be ranked per displaced person
f["ranked"]=f.idps_idmc_2025.notna()
def neglect(x,disp):
    """Average of three ranks, 0 to 100. High = low coverage, little money per person, many people."""
    n=len(x)-1
    r=lambda s,asc:(s.rank(ascending=asc)-1)/n*100
    return (r(x.cov_2025,False)+r(x.fund_2025/x[disp],False)+r(x[disp],True))/3
k=f[f.ranked]
f.loc[k.index,"neglect_score"]=neglect(k,"displaced_2025"); f.loc[k.index,"neglect_score_alt"]=neglect(k,"displaced_alt_2025")
# Refugees and migrants are partly funded through separate regional plans, so also test internal displacement alone
f.loc[k.index,"neglect_score_idp"]=neglect(k,"idps_idmc_2025"); f["neglect_rank_idp"]=f.neglect_score_idp.rank(ascending=False)
f["neglect_rank"]=f.neglect_score.rank(ascending=False); f["neglect_rank_alt"]=f.neglect_score_alt.rank(ascending=False)
f=f.sort_values("neglect_rank")
rho=spearmanr(k.displaced_2025,k.cov_2025); rk=spearmanr(f.neglect_rank.dropna(),f.neglect_rank_alt.dropna())
S={"plans":len(f),"required_2024":f.req_2024.sum(),"required_2025":f.req_2025.sum(),"funded_2024":f.fund_2024.sum(),"funded_2025":f.fund_2025.sum()}
S.update(coverage_2024=100*S["funded_2024"]/S["required_2024"],coverage_2025=100*S["funded_2025"]/S["required_2025"],
 funding_change_pct=100*(S["funded_2025"]/S["funded_2024"]-1),countries_with_less_money=int((f.funding_change_pct<0).sum()),
 median_funding_change_pct=f.funding_change_pct.median(),size_vs_coverage_rho=rho.statistic,size_vs_coverage_p=rho.pvalue,
 rank_agreement_between_sources=rk.statistic,rank_agreement_idps_only=spearmanr(f.neglect_rank.dropna(),f.neglect_rank_idp.dropna()).statistic)
f.round(3).to_csv(CLEAN/"country_funding_displacement.csv",index=False); json.dump({a:round(float(b),3) for a,b in S.items()},open(CLEAN/"summary.json","w"),indent=2)
f[["iso3","country"]].to_csv(PBI/"dim_country.csv",index=False)
pd.concat([f[["iso3",f"req_{y}",f"fund_{y}",f"displaced_{y}"]].set_axis(["iso3","required_usd_m","funded_usd_m","displaced"],axis=1).assign(year=y) for y in (2024,2025)]).to_csv(PBI/"fact_plan_year.csv",index=False)
if __name__=="__main__":
    print(json.dumps(S,indent=1)); print(f[["country","fund_2024","fund_2025","funding_change_pct","cov_2024","cov_2025","displaced_2025","displaced_alt_2025","usd_per_displaced_2024","usd_per_displaced_2025","neglect_score","neglect_rank","neglect_rank_alt","neglect_rank_idp"]].round(1).to_string())
