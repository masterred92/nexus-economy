"""Run python sweep.py > sweep.csv. Each row uses the same 300 supplier draws."""
from statistics import mean, stdev
from math import sqrt
from concentration import simulate


def paired(seed, weight, load):
    a, b = (simulate(seed, 4, weight, delay, load_pct=load) for delay in (1, 2))
    return b[1] - a[1], b[0] - a[0], b[3] - a[3]


def row(weight, load):
    changes = [paired(s, weight, load) for s in range(42, 342)]
    hhi, fill, share = zip(*changes)
    avg = mean(hhi)
    margin = 1.96 * stdev(hhi) / sqrt(len(hhi))
    return [weight, load, *(round(x, 3) for x in
            (avg, avg - margin, avg + margin, mean(fill), mean(share))),
            sum(x > 0 for x in hhi), sum(x == 0 for x in hhi)]


if __name__ == "__main__":
    print("weight,base_load_pct,hhi_change,low95,high95,fill_change_pp,high_share_change_pp,increases,ties")
    for w in (0, 1, 3):
        for load in range(30, 131):
            print(*row(w, load), sep=",")


def confirm():
    """Run python -c 'import sweep; sweep.confirm()' for independent draws."""
    for load in range(92, 97):
        changes = [paired(s, 3, load)[0] for s in range(10000, 13000)]
        print(load, mean(changes), sum(x > 0 for x in changes))
