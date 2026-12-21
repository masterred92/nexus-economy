"""Paired concentration experiment. Run python concentration.py.

Same six historical scenario months and nine synthetic suppliers as payment_delay.
Restrict eligibility to the first N randomly generated firms before pricing.
Capacity tiers split at 100. Credit weights apply per unit of capacity.
The two funded regimes share an identical total credit budget (half of a
month's eligible input costs). Integer remainder goes to largest fractions.
Scaled runs multiply demand by N/9 to control expected load. Credit is interest free. Unserved demand expires. No defaults or buyer network.
Gini includes zeros within the eligible pool. Compare delays within each pool.
"""
from random import Random
from statistics import mean
from nexus import load_history

HISTORY = load_history()


def limits(caps, weight):
    if not weight:
        return [0] * len(caps)
    budget = 50 * sum(caps)
    weights = [c * (weight if c >= 100 else 1) for c in caps]
    parts = [divmod(budget * w, sum(weights)) for w in weights]
    lines = [q for q, _ in parts]
    order = sorted(range(len(caps)), key=lambda i: -parts[i][1])
    for i in order[:budget - sum(lines)]:
        lines[i] += 1
    return lines


def simulate(seed, pool, weight, delay, scaled=False, *, load_pct=None):
    rng = Random(seed)
    caps = [rng.randint(65, 135) for _ in range(9)][:pool]
    prices = [rng.randint(110, 130) for _ in range(9)][:pool]
    lines = limits(caps, weight)
    # Negative balances represent outstanding principal.
    net = [100 * c for c in caps]
    sales = [0] * pool
    receipts = [[0] * pool for _ in range(len(HISTORY) + delay)]
    base = 520 * (pool / 9 if scaled else 1)
    if load_pct is not None:
        if scaled or not 1 <= load_pct <= 200:
            raise ValueError("Specify a physical load from 1 to 200 percent alone")
        base = sum(caps) * load_pct / 100
    total = 0
    for t, (_, p, d) in enumerate(HISTORY):
        left = round(base * d / HISTORY[0][2])
        total += left
        for i in sorted(range(pool), key=prices.__getitem__):
            net[i] += receipts[t][i]
            units = min(left, round(caps[i] * p / HISTORY[0][1]),
                        (net[i] + lines[i]) // 100)
            assert 0 <= units <= min(left, round(caps[i] * p / HISTORY[0][1]))
            net[i] -= units * 100
            receipts[t + delay][i] += prices[i] * units
            sales[i] += units
            left -= units
            assert net[i] >= -lines[i]
    for i, c in enumerate(caps):
        unpaid = sum(r[i] for r in receipts[len(HISTORY):])
        assert net[i] + unpaid == 100 * c + (prices[i] - 100) * sales[i]
    filled = sum(sales)
    return (100 * filled / total,
            10000 * sum(x*x for x in sales) / filled**2,
            sum(abs(a-b) for a in sales for b in sales) / (2 * pool * filled),
            100 * sum(x for x, c in zip(sales, caps) if c >= 100) / filled)


def summary(pool, weight, scaled=False):
    pairs = [(simulate(s, pool, weight, 1, scaled), simulate(s, pool, weight, 2, scaled))
             for s in range(42, 342)]
    changes = [round(mean(b[j] - a[j] for a, b in pairs), 4) for j in range(4)]
    return [scaled, pool, weight, *changes, sum(b[1] > a[1] for a, b in pairs)]


if __name__ == "__main__":
    print("scaled_demand,eligible,credit_weight,delta_fill_pp,delta_hhi,delta_gini,delta_high_share_pp,hhi_increases_of_300")
    for n in (9, 6, 4):
        for w in (0, 1, 3):
            for scaled in (False, True):
                print(*summary(n, w, scaled), sep=",")
