# Payment delays and demand in a four-supplier market

Run `python sweep.py > sweep.csv` and `python -c "import sweep; sweep.confirm()"`.
The original concentration.py defaults are unchanged.

For each draw, keep prices, suppliers, initial cash and credit fixed. Set February demand to 30–130% of summed physical capacity in one-point steps. Later months follow the original six-month scenario. This load is fixed before payments occur. Realised utilisation and financially feasible output can differ. We record the two-month payment result minus the one-month result. HHI is the sum of squared percentage shares of six-month delivered volume. Fill and high-capacity share differences are percentage points.

| Credit per capacity unit | First step with positive mean HHI change | Mean change at 100% load |
|---|---:|---:|
| None | 102% | −5.82 |
| Equal | 106% | −4.68 |
| Triple weight for 100+ unit suppliers | 94% | +55.15 |

The funded policies share a total credit budget. Means use seeds 42–341. Intervals are pointwise normal approximations for simulation error across seeds, with no correction for searching the grid. At 93% the asymmetric estimate spans zero. At 94% only 144 of 300 draws increase. A second check using seeds 10000–12999 gives −1.83 and +10.49 HHI points respectively, with 1,529 of 3,000 increasing at 94%. New seeds check sampling stability only.

At 90% under asymmetric credit, higher-capacity suppliers gain 2.60 percentage points of collective share while firm-level HHI falls by 49.31. A group's share and individual concentration answer different questions. At 100% the equal-weight change turns slightly positive only at higher loads, reaching just +0.15 by 110%.

Four synthetic firms, fixed bids, no defaults, no switching delays and expiring orders limit interpretation. No empirical threshold or pricing power is established.
