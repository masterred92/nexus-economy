# Historical scenario inputs

Snapshot transcribed from official FRED tables on 2026-12-21:
- IPMAN: https://fred.stlouisfed.org/data/IPMAN — Federal Reserve manufacturing industrial production, seasonally adjusted, 2022=100.
- AMTMNO: https://fred.stlouisfed.org/data/AMTMNO — Census manufacturing new orders, seasonally adjusted, millions of nominal dollars.

The six months are observed revised values, not real-time vintages. The engine normalizes them relative to February 2020. It treats production as a synthetic capacity shock proxy and orders as a synthetic demand proxy; these are not interchangeable physical units and are not validation targets. The starting demand, firm capacities, qualification, reliability, prices and delay assumptions are synthetic. No claim of calibrated national economic performance is made.

Next: acquire archived release vintages from https://alfred.stlouisfed.org/, BEA supply-use/requirements tables, BLS prices/wages, regional freight and firm-level validation data. Record source, units, license, vintage, release date, transformation, checksum and missing values in each ingestion manifest. Do not upload confidential commercial datasets.
