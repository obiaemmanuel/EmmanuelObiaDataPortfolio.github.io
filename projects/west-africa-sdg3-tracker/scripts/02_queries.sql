-- SQLite. Each view can be run on its own after 01_load.py.

-- 1. Targets differ by country when the SDG target is a cut from a 2015 baseline.
DROP VIEW IF EXISTS v_target;
CREATE VIEW v_target AS
SELECT c.iso3, i.indicator, i.direction,
       CASE i.target_rule WHEN 'absolute' THEN i.target_value
            ELSE b.value * (1 - i.target_value) END AS target_2030
FROM dim_country c CROSS JOIN dim_indicator i
LEFT JOIN fact_value b ON b.iso3 = c.iso3 AND b.indicator = i.indicator AND b.year = 2015;

-- 2. Latest value, 2015 value and rank within the region.
DROP VIEW IF EXISTS v_latest;
CREATE VIEW v_latest AS
WITH x AS (
  SELECT f.*, ROW_NUMBER() OVER (PARTITION BY iso3, indicator ORDER BY year DESC) AS rn
  FROM fact_value f)
SELECT x.iso3, x.indicator, x.year AS latest_year, x.value AS latest_value,
       b.value AS value_2015,
       100.0 * (x.value - b.value) / b.value AS pct_change_since_2015,
       RANK() OVER (PARTITION BY x.indicator
                    ORDER BY CASE i.direction WHEN 'down' THEN x.value ELSE -x.value END) AS regional_rank
FROM x
JOIN dim_indicator i ON i.indicator = x.indicator
LEFT JOIN fact_value b ON b.iso3 = x.iso3 AND b.indicator = x.indicator AND b.year = 2015
WHERE x.rn = 1;

-- 3. Year on year change, used to spot breaks in a series.
DROP VIEW IF EXISTS v_change;
CREATE VIEW v_change AS
SELECT iso3, indicator, year, value,
       value - LAG(value) OVER (PARTITION BY iso3, indicator ORDER BY year) AS change
FROM fact_value;

-- 4. One wide row per country and year, joining all seven series.
DROP VIEW IF EXISTS v_wide;
CREATE VIEW v_wide AS
SELECT c.country, f.year,
  MAX(CASE WHEN f.indicator='sh_dyn_mort'    THEN f.value END) AS under5_mortality,
  MAX(CASE WHEN f.indicator='sh_dyn_nmrt'    THEN f.value END) AS newborn_mortality,
  MAX(CASE WHEN f.indicator='sh_sta_mmrt'    THEN f.value END) AS maternal_mortality,
  MAX(CASE WHEN f.indicator='sh_tbs_incd'    THEN f.value END) AS tb_incidence,
  MAX(CASE WHEN f.indicator='sh_mlr_incd_p3' THEN f.value END) AS malaria_incidence,
  MAX(CASE WHEN f.indicator='sh_imm_idpt'    THEN f.value END) AS dtp3_coverage,
  MAX(CASE WHEN f.indicator='sh_h2o_basw_zs' THEN f.value END) AS basic_water
FROM fact_value f JOIN dim_country c USING (iso3)
WHERE f.year >= 2009
GROUP BY c.country, f.year;
