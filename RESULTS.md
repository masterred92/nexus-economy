# Experiment 001 replication

Run `python research.py` with Python 3.12.16. See [all 18 comparisons](report.json). This uses the v0.1 engine unchanged from dfe64a2. Each cell pairs 100 identical firm/shock draws per policy, starting at 42, 1042 or 2042. The same seeds recur across settings. The traditional award costs 2 synthetic currency units.

| Seed start 42 | Traditional cost per completed unit | Nexus cost per completed unit |
| --- | ---: | ---: |
| Immediate access, equal overhead | 33.93 | 33.93 |
| One month delay, equal overhead | 34.56 | 33.93 |
| One month delay, Nexus overhead 50 | 34.56 | 35.09 |

The delay restricts traditional access only at startup. Nexus always sees all qualified suppliers. Costs include inputs left in stock. The model buys the cheapest eligible units before charging overhead, so changing overhead cannot influence supplier choice. Backlog can clear by July even if earlier deliveries were late. The cost ranking reverses under a deliberately high fee. Neither fee estimates a real marketplace. Independent replication remains welcome.

## Shipment benchmark

Fit a single shipments-to-prior-orders ratio on 59 monthly pairs ending December 2019. Score January 2020 through December 2025 against the previous month's shipments. Mean absolute errors were $11.05 billion for lagged orders and $6.68 billion for persistence. Persistence performed better. Revised observations ignore publication delays. This diagnostic tests the demand proxy and does not validate either procurement policy.

## Open research

Estimate qualification delays and per-award costs by firm size. Track median and tail delays, share of orders won by smaller suppliers, and supplier concentration. A higher aggregate fill rate could mask losses for individual groups. Obtain direct purchasing evidence before using any numerical priors. BEA sector mappings, freight costs and independent validation of switching behaviour remain outstanding.

## Which suppliers gained volume?

Run `python distribution.py` to reproduce [paired supplier outcomes](distribution.csv). The split at 100 is the midpoint of assumed monthly capacity. These are synthetic capacity groups, with no employee, financing or market-share classification. Across the same 300 seeds, compare each qualified supplier with itself over six months, including idle suppliers. Count upstream and downstream units at their respective firms. Volume is distinct from profit and final output.

With a one-month traditional delay, 608 of 2,377 lower-capacity supplier observations lost volume and 558 gained. The mean rose by one unit while the median was unchanged. For higher capacity, 700 of 2,432 lost and 561 gained. The mean rose by 0.47 units and the median was unchanged. Equal access produced zero changes. Suppliers in the same run share shocks and compete. These counts cannot establish real SME disadvantage or a causal effect of financing.
