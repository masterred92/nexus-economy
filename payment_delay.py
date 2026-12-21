"""Run python payment_delay.py from the repository root. Exploratory scenario.

Nine synthetic suppliers compete by fixed price for one composite good over
six months. Revised US production and order series scale capacity and demand
as in nexus.py. Unfilled demand expires monthly. Access delay 1 excludes
every third supplier in month one. All scenarios reuse seeds 42 through 341.
Unit cost 100, price 110-130, initial cash covers one month of nominal output
or a fixed 10,000. Interest-free credit covers zero or one month of nominal
output. Receipts settle before production and pay down outstanding debt first.
No defaults, fixed costs, real financing estimates or tooling delays.

HHI sums squared volume shares times 10,000 over each six-month run.
Bound rates count supplier-months where financing cut a potential award
divided by all supplier-months in that tier (below 100 vs 100+ capacity).
Idle and excluded months count in the denominator. No causal SME inference.
"""
from statistics import mean
from random import Random
from nexus import load_history
history = load_history()

def run(seed, delay, line, access, flat=False):
    if delay not in (1, 2) or access not in (0, 1) or line not in (0, 1):
        raise ValueError('Outside experimental grid')
    rng = Random(seed)
    caps = [rng.randint(65, 135) for _ in range(9)]
    prices = [rng.randint(110, 130) for _ in caps]
    cash = [(100 if flat else c) * 100 for c in caps]
    opening = cash.copy()
    credit = [c * 100 * line for c in caps]
    debt = [0] * 9
    due = [[0] * 9 for _ in range(10)]
    volume = [0] * 9
    short = [0] * 9
    total = 0
    for t, (_, p, d) in enumerate(history):
        demand = round(520 * d / history[0][2])
        total += demand
        for i in sorted(range(9), key=lambda i: prices[i]):
            cash[i] += due[t][i]
            due[t][i] = 0
            paid = min(cash[i], debt[i])
            debt[i] -= paid
            cash[i] -= paid
            if t < access and i % 3 == 0:
                continue
            potential = min(demand, round(caps[i] * p / history[0][1]))
            units = min(potential, (cash[i] + credit[i] - debt[i]) // 100)
            short[i] += int(units < potential)
            draw = max(0, units * 100 - cash[i])
            debt[i] += draw
            cash[i] += draw - units * 100
            due[t + delay][i] += prices[i] * units
            volume[i] += units
            demand -= units
            assert cash[i] >= 0 and 0 <= debt[i] <= credit[i]
    for i in range(9):
        assert cash[i] - debt[i] + sum((x[i] for x in due)) == opening[i] + volume[i] * (prices[i] - 100)
    return (sum(volume) / total, sum(((v / sum(volume)) ** 2 for v in volume)), [sum((short[i] for i, c in enumerate(caps) if (c < 100) == g)) for g in (True, False)], [sum(((c < 100) == g for c in caps)) for g in (True, False)])
if __name__ == '__main__':
    print('cash_rule,access_delay,payment_delay,credit_months,fill_pct,volume_hhi,low_bound_pct,high_bound_pct')
    for flat in (False, True):
        for access in (0, 1):
            for delay, line in [(1, 0), (2, 0), (2, 1)]:
                runs = [run(s, delay, line, access, flat) for s in range(42, 342)]
                rates = [round(100 * sum((x[2][g] for x in runs)) / (6 * sum((x[3][g] for x in runs))), 2) for g in (0, 1)]
                print('fixed' if flat else 'proportional', access, delay, line, round(mean((x[0] for x in runs)) * 100, 2), round(mean((x[1] for x in runs)) * 10000), *rates, sep=',')
