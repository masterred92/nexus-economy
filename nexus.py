"""A small, reproducible economic coordination experiment, not a forecast."""
import argparse
import csv
import json
import random
from dataclasses import dataclass
from pathlib import Path

DATA = Path(__file__).parent / "data" / "us-manufacturing-2020.csv"

@dataclass(frozen=True)
class Supplier:
    id: int
    capacity: int
    cost: float
    reliability: float
    qualified: bool

def load_history(path=DATA):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    return [(r["month"], float(r["production_index"]), float(r["new_orders_musd"])) for r in rows]

def run(seed=42, mode="nexus", switch_delay=1, overhead=2.0, history=None, trace=None):
    """Both modes see the same synthetic firms and monthly shock sequence.
    Units are synthetic composite goods; historical indices scale scenario
    demand/capacity, not physical quantities. Monthly retrospective replay.
    """
    if mode not in ("nexus", "traditional") or switch_delay < 0 or overhead < 0:
        raise ValueError("Invalid experiment configuration")
    history = load_history() if history is None else history
    if not history or any(p <= 0 or d <= 0 for _, p, d in history):
        raise ValueError("History must contain positive values")
    rng = random.Random(seed)
    suppliers = [Supplier(i, rng.randint(65, 135), rng.uniform(12, 25),
                          rng.uniform(.85, .99), rng.random() > .12)
                 for i in range(18)]
    if trace is not None:
        trace.update({s.id: [s.capacity, 0, 0] for s in suppliers if s.qualified})
    # Two tiers, each finished good consumes one upstream input.
    tiers = [suppliers[:9], suppliers[9:]]
    established = [set(s.id for s in tier if s.qualified and s.id % 3 != 0)
                   for tier in tiers]
    backlog = 0
    inventory = 0
    rows = []
    p0, d0 = history[0][1:]
    for t, (month, production, orders) in enumerate(history):
        demand = round(520 * orders / d0)
        requested = demand + backlog
        # Scenario factor is a historical output proxy, not a measured capacity.
        factor = production / p0
        avail = {s.id: (round(s.capacity * factor) if rng.random() < s.reliability else 0)
                 for s in suppliers}
        def allocate(tier_index, quantity):
            tier = tiers[tier_index]
            candidates = [s for s in tier if s.qualified]
            if mode == "traditional":
                if t >= switch_delay:
                    # Traditional firms can broaden their network after delay.
                    established[tier_index].update(s.id for s in candidates)
                candidates = [s for s in candidates if s.id in established[tier_index]]
            candidates.sort(key=lambda s: (s.cost, s.id))
            purchased, cost, awards = 0, 0.0, 0
            for s in candidates:
                take = min(quantity - purchased, avail[s.id])
                if take <= 0:
                    continue
                if trace is not None:
                    trace[s.id][1] += take
                    trace[s.id][2] += 1
                purchased += take
                cost += take * s.cost
                awards += 1
            return purchased, cost, awards
        inputs, input_cost, input_awards = allocate(0, max(0, requested - inventory))
        inventory += inputs
        completed, final_cost, final_awards = allocate(1, min(requested, inventory))
        inventory -= completed
        backlog = requested - completed
        # Explicit per-award coordination cost, also applied to traditional contracts.
        coordination = (input_awards + final_awards) * overhead
        rows.append(dict(month=month, demand=demand, fulfilled=completed, backlog=backlog,
                         inputs=inputs, inventory=inventory,
                         cost=round(input_cost + final_cost + coordination, 2)))
    total = sum(r["demand"] for r in rows)
    fulfilled = sum(r["fulfilled"] for r in rows)
    cost = sum(r["cost"] for r in rows)
    return dict(mode=mode, seed=seed, rows=rows, demand=total, fulfilled=fulfilled,
                fill_rate=fulfilled/total if total else 0, cost=round(cost,2),
                cost_per_fulfilled=round(cost/fulfilled,2) if fulfilled else None,
                ending_backlog=backlog, ending_inventory=inventory)

def compare(seed=42, runs=100, switch_delay=1, nexus_overhead=2, traditional_overhead=2):
    if runs < 1:
        raise ValueError("runs must be positive")
    output = {"runs": runs, "seed": seed, "switch_delay": switch_delay,
              "nexus_overhead": nexus_overhead, "traditional_overhead": traditional_overhead}
    for mode, overhead in (("traditional", traditional_overhead), ("nexus", nexus_overhead)):
        results = [run(seed+i, mode, switch_delay, overhead) for i in range(runs)]
        filled = sum(r["fulfilled"] for r in results)
        output[mode] = {"mean_fill_rate": round(sum(r["fill_rate"] for r in results)/runs, 5),
                        "aggregate_cost_per_fulfilled": round(sum(r["cost"] for r in results)/filled,2) if filled else None,
                        "mean_ending_backlog": round(sum(r["ending_backlog"] for r in results)/runs,2)}
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=100)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--switch-delay", type=int, default=1)
    parser.add_argument("--nexus-overhead", type=float, default=2)
    parser.add_argument("--traditional-overhead", type=float, default=2)
    a = parser.parse_args()
    print(json.dumps(compare(a.seed, a.runs, a.switch_delay, a.nexus_overhead, a.traditional_overhead), indent=2))
