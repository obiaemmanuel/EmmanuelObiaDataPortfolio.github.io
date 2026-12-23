"""Nigeria public health facility gap analysis, 2019.

Run from the project folder:  python scripts/analyse.py
Needs: pandas, shapely
Reads data/raw, writes data/clean and powerbi.
"""
import json, math
from pathlib import Path
import pandas as pd
from shapely.geometry import shape, Point

ROOT = Path(__file__).resolve().parents[1]
RAW, CLEAN, PBI = ROOT/"data/raw", ROOT/"data/clean", ROOT/"powerbi"

# 1. Load ------------------------------------------------------------------
fac = pd.read_csv(RAW/"kemri_who_2019_facilities_nigeria.csv")
pop = pd.read_csv(RAW/"nbs_2019_state_population.csv")
geo = json.load(open(RAW/"geoBoundaries-NGA-ADM1_simplified.geojson"))
assert pop.population_2019.sum() == 201_135_262, "NBS states must add up to the published total"

# 2. Harmonise state names across the three sources ------------------------
NAMES = {"River": "Rivers", "Federal Capital Territory": "FCT",
         "Abuja Federal Capital Territory": "FCT"}
fac["state"] = fac["Admin1"].replace(NAMES)
polys = {NAMES.get(f["properties"]["shapeName"], f["properties"]["shapeName"]): shape(f["geometry"])
         for f in geo["features"]}
assert set(fac.state) == set(pop.state) == set(polys), "state names do not match"

# 3. Data quality checks ---------------------------------------------------
fac = fac.rename(columns={"Facility name": "facility_name", "Facility type": "facility_type",
                          "Tier": "tier", "Lat": "lat", "Long": "lon"})
fac["facility_type"] = fac.facility_type.str.strip().replace(
    {"DISPENSARY": "Dispensary", "Natonal Hospital": "National Hospital"})
fac["has_coords"] = fac.lat.notna() & fac.lon.notna()
TOL = 0.05   # about 5.5 km, allows for simplified borders
def location_check(r):
    if not r.has_coords: return "no coordinates"
    p = Point(r.lon, r.lat)
    if polys[r.state].distance(p) <= TOL: return "inside stated state"
    return "in another state" if any(g.contains(p) for g in polys.values()) else "outside Nigeria"
fac["location_check"] = fac.apply(location_check, axis=1)
dup = fac.duplicated(["state", "facility_name", "facility_type"], keep="first")
dup_same_place = fac.has_coords & fac.duplicated(["state", "facility_name", "facility_type", "lat", "lon"], keep="first")
quality = {
    "facilities_in_source": len(fac),
    "missing_coordinates": int((~fac.has_coords).sum()),
    "coordinates_in_another_state": int((fac.location_check == "in another state").sum()),
    "coordinates_outside_nigeria": int((fac.location_check == "outside Nigeria").sum()),
    "repeated_name_and_type_in_state": int(dup.sum()),
    "exact_duplicates_removed": int(dup_same_place.sum()),
}
fac = fac[~dup_same_place].copy()
quality["facilities_analysed"] = len(fac)

# 4. State indicators ------------------------------------------------------
fac["level"] = fac.tier.map({1: "Health post or dispensary", 2: "Health centre or clinic",
                             3: "Hospital", 4: "Hospital"})
s = fac.pivot_table(index="state", columns="level", values="facility_name", aggfunc="size", fill_value=0)
s["facilities"] = s.sum(axis=1)
s = pop.merge(s.reset_index(), on="state")
s = s.rename(columns={"Health post or dispensary": "posts", "Health centre or clinic": "centres", "Hospital": "hospitals"})
s["primary"] = s.posts + s.centres
# spherical area so no projection library is needed
def area_km2(g):
    R, tot = 6371.0088, 0
    for poly in (g.geoms if g.geom_type == "MultiPolygon" else [g]):
        for ring, sign in [(poly.exterior, 1)] + [(i, -1) for i in poly.interiors]:
            c = list(ring.coords); a = 0
            for (x1, y1, *_), (x2, y2, *_) in zip(c, c[1:]):
                a += math.radians(x2-x1)*(2+math.sin(math.radians(y1))+math.sin(math.radians(y2)))
            tot += sign*abs(a*R*R/2)
    return tot
s["area_km2"] = s.state.map(lambda n: area_km2(polys[n])).round(0)
s["facilities_per_10k"] = s.facilities/s.population_2019*1e4
s["primary_per_10k"] = s.primary/s.population_2019*1e4
s["hospitals_per_100k"] = s.hospitals/s.population_2019*1e5
s["people_per_facility"] = s.population_2019/s.facilities
s["avg_catchment_radius_km"] = (s.area_km2/(math.pi*s.facilities))**.5

# 5. Gap to the median state -----------------------------------------------
med = s.primary_per_10k.median()
s["extra_primary_to_reach_median"] = ((med*s.population_2019/1e4 - s.primary).clip(lower=0)).apply(math.ceil)
hmed = s.hospitals_per_100k.median()
s["extra_hospitals_to_reach_median"] = ((hmed*s.population_2019/1e5 - s.hospitals).clip(lower=0)).apply(math.ceil)

# 6. Two kinds of gap: crowding and distance --------------------------------
crowd = s.people_per_facility > s.people_per_facility.median()
far = s.avg_catchment_radius_km > s.avg_catchment_radius_km.median()
s["gap_type"] = [("Crowded and far" if c and f else "Crowded" if c else "Far" if f else "Neither")
                 for c, f in zip(crowd, far)]
s = s.sort_values("facilities_per_10k")
nat = {"national_facilities_per_10k": len(fac)/pop.population_2019.sum()*1e4,
       "national_people_per_facility": pop.population_2019.sum()/len(fac),
       "median_primary_per_10k": med, "median_hospitals_per_100k": hmed}

# 7. Save -------------------------------------------------------------------
num = s.select_dtypes("float").columns
s[num] = s[num].round(3)
s.to_csv(CLEAN/"state_indicators.csv", index=False)
fcols = ["facility_name", "facility_type", "level", "state", "lat", "lon", "location_check"]
fac[fcols].to_csv(CLEAN/"facilities_clean.csv", index=False)
json.dump({**quality, **{k: round(v, 3) for k, v in nat.items()}}, open(CLEAN/"summary.json", "w"), indent=2)
s[["state", "zone", "population_2019", "area_km2"]].to_csv(PBI/"dim_state.csv", index=False)
fac.assign(facility_id=range(1, len(fac)+1))[["facility_id"]+fcols].to_csv(PBI/"fact_facility.csv", index=False)
if __name__ == "__main__":
    print(json.dumps({**quality, **nat}, indent=2)); print(s.to_string())
    z = s.groupby("zone")[["population_2019", "facilities", "hospitals"]].sum(); z["per10k"] = z.facilities/z.population_2019*1e4; print(z)
