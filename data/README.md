# Historical scenario inputs

Snapshot transcribed from official FRED tables on 2026-12-21:
- IPMAN: https://fred.stlouisfed.org/data/IPMAN — Federal Reserve manufacturing industrial production, seasonally adjusted, 2022=100.
- AMTMNO: https://fred.stlouisfed.org/data/AMTMNO — Census manufacturing new orders, seasonally adjusted, millions of nominal dollars.

The six months are observed revised values, not real-time vintages. The engine normalizes them relative to February 2020. It treats production as a synthetic capacity shock proxy and orders as a synthetic demand proxy; these are not interchangeable physical units and are not validation targets. The starting demand, firm capacities, qualification, reliability, prices and delay assumptions are synthetic. No claim of calibrated national economic performance is made.

Next: acquire archived release vintages from https://alfred.stlouisfed.org/, BEA supply-use/requirements tables, BLS prices/wages, regional freight and firm-level validation data. Record source, units, license, vintage, release date, transformation, checksum and missing values in each ingestion manifest. Do not upload confidential commercial datasets.

## Extended snapshots

Retrieved 2026-12-21 via the Federal Reserve Bank of St. Louis. FRED tags these underlying series Public Domain, Citation Requested. All monthly series are seasonally adjusted. Source pages and graph artwork are excluded.

* US Census Bureau, Manufacturers' New Orders, Total Manufacturing [AMTMNO](https://fred.stlouisfed.org/series/AMTMNO) and Manufacturers' Value of Shipments, Total Manufacturing [AMTMVS](https://fred.stlouisfed.org/series/AMTMVS), nominal millions USD, updated 2026-12-03.
* Board of Governors, Industrial Production, Manufacturing (NAICS) [IPMAN](https://fred.stlouisfed.org/series/IPMAN), 2022=100, updated 2026-12-16.

Save https://fred.stlouisfed.org/data/AMTMNO and the corresponding AMTMVS and IPMAN HTML tables under their series IDs. Save https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=AMTMNO&vintage_date=2020-03-15 as v03, repeating through v09 on the 15th each month. Run `python ingest.py raw rebuilt` with all ten files in raw. Compare rebuilt/hashes.json against data/hashes.json (SHA-256, LF). Later revisions can alter results. The original six-month scenario remains frozen separately.

monthly.csv covers 2015–25. vintages.csv retains only the latest available observation in each archived snapshot. The snapshot date is a conservative availability bound, not the exact release date. research.as_of accepts an ISO date and returns the most recent eligible snapshot, which may be stale. Revised data are for retrospective benchmarks only.
