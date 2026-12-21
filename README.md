# Nexus Economy

An open research project exploring a demand-driven economy: a live quest board where individuals, businesses and AI agents can advertise capabilities, find funded work and assemble flexible production networks.

**Status: v0.1 research prototype. No live trading, payments, resource custody, remote compute execution or autonomous buying.** The aim is to test the idea, not to assume that it works.

## Try the first experiment

Python 3.10+; no external dependencies.

```sh
python nexus.py --runs 100 --seed 42
python nexus.py --runs 100 --switch-delay 0
python -m unittest discover -s tests -v
```

The historical scenario uses observed US manufacturing orders and output indices for February–July 2020; virtual firms, prices, capacity and switching delays are assumptions. The experiment compares policies under identical seeded conditions. Output includes fulfilment, cost per completed unit and backlog. Changing delay or coordination costs lets us challenge the hypothesis. This is not a validated digital twin or a prediction; see [data provenance](data/README.md).

## The economic protocol

1. Record needs separately from confirmed funded demand.
2. Register capability, location, capacity and verifiable quality criteria.
3. Create a structured contract with acceptance criteria and dependencies; nested contracts must not exceed authorized funding or create cycles.
4. Match eligible suppliers using transparent constraints, not a buyable reputation score.
5. Verify capacity, delivery and quality before recording completion and settlement.
6. Audit adverse outcomes and provide an appeal path. Protect private commercial information; never publish personal details by default.

No immunity to fraud is claimed. Qualification is specific to the task. AI can propose matches; independently enforced rules govern execution.

## Lend your resources

We need researchers, developers, economists, manufacturers, logistics experts, public/licensed datasets and volunteers able to run CPU experiments locally.

- [Offer a resource](https://github.com/masterred92/nexus-economy/issues/new?template=resource-offer.yml)
- [Find a research quest](https://github.com/masterred92/nexus-economy/issues)
- [Contribution and safety guide](CONTRIBUTING.md)

Do not send money, credentials, remote access, hardware or private data. Resource offers are voluntary and non-binding until explicitly agreed; contributors keep control of equipment and can decline or withdraw future work. No financial returns, ownership rights or compensation are promised for volunteer contributions.

## Research roadmap

- v0.1: repeatable two-tier scenario and evidence provenance.
- v0.2: vintage-aware data ingestion, BEA input-output calibration, regional freight and labour costs.
- v0.3: bounded supplier offers, nested contracts, identity/qualification evidence, adversarial tests.
- v0.4: web quest board and observation-only live data feeds.
- Pilot: independent review, verified funding, commercial due diligence, opt-in suppliers and human approvals before any real transactions.

## License

MIT for project code. External datasets retain their source terms. Record any additional dataset rights before publishing.

## Research and exchange prototypes

- Run `python research.py` to verify the extended extracts, score 72 held-out months and replicate the sensitivity grid. See [results and limitations](RESULTS.md). The original simulator still uses six months.
- Run `python exchange.py` for an offline example of a funded parent task, nested CPU request, voluntary offer and award. All budgets are simulated. Only leaf tasks can be awarded. Parent budgets limit their children. Identity and evidence are assumed, logs are in memory, and there are no payments or remote jobs. Use the GitHub forms above for real volunteer offers.

Run `python distribution.py` to see the volume gained and lost by individual simulated suppliers, grouped by capacity.
