# Nexus Economy

Does earlier access to suppliers lower the cost of filling orders? This offline experiment pairs two purchasing rules on the same simulated firms and shocks. The six-month scenario uses US manufacturing data from February to July 2020. Supplier capacity, access delays, fees and prices are assumptions.

## What changed the result

In the first 100 paired runs, both rules cost **33.93 per completed unit** with equal fees and immediate access. Delaying the conventional rule by one month raised its cost to 34.56. Charging the alternative rule 50 per award raised its cost to 35.09, reversing the ranking. All costs use simulated units.

A separate test asked whether last month's orders predict shipments. Across 72 held-out months, reusing last month's shipments had lower mean absolute error ($6.68 billion versus $11.05 billion). The series use revised data. This comparison tests the demand proxy alone.

[Results and limitations](RESULTS.md) · [All 18 comparisons](report.json) · [Supplier gains and losses](distribution.csv) · [Data sources](data/README.md)

## Reproduce locally

Use Python 3.10 or later with the standard library.

~~~sh
python -m unittest discover -s tests -v
python nexus.py --runs 100 --seed 42
python nexus.py --runs 100 --seed 42 --switch-delay 0
python research.py
python distribution.py
~~~

`python exchange.py` demonstrates nested budgets and offers in memory. It assumes verified identities and capabilities. There are no payments, live trades or remote jobs.

## Contributing

The most useful evidence would be documented qualification delays and award costs from actual purchasing decisions. See the [contribution guide](CONTRIBUTING.md), [issues](https://github.com/masterred92/nexus-economy/issues) or [resource form](https://github.com/masterred92/nexus-economy/issues/new?template=resource-offer.yml).

Keep control of your equipment. Never send money, credentials, hardware, access or private data. Offers are voluntary and may be withdrawn for future work. No compensation, ownership rights or returns are promised.

[MIT licence](LICENSE) for code. External datasets retain their own terms.
