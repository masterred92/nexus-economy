"""Paired outcomes for qualified suppliers, including firms winning no orders."""
from statistics import mean, median
from nexus import run


def breakdown(delay):
    groups = {"65–99": [], "100–135": []}
    for start in (42, 1042, 2042):
        for seed in range(start, start + 100):
            traditional, nexus = {}, {}
            run(seed, "traditional", delay, trace=traditional)
            run(seed, "nexus", delay, trace=nexus)
            for key, (capacity, before, _) in traditional.items():
                groups["65–99" if capacity < 100 else "100–135"].append(
                    (before, nexus[key][1]))
    for group, pairs in groups.items():
        changes = [after - before for before, after in pairs]
        yield [delay, group, len(pairs), round(mean(changes), 2), median(changes),
               sum(d < 0 for d in changes), sum(d == 0 for d in changes),
               sum(d > 0 for d in changes)]


if __name__ == "__main__":
    print("delay,capacity,qualified_supplier_runs,mean_delta,median_delta,lost,tied,gained")
    for delay in (0, 1, 3):
        for row in breakdown(delay):
            print(*row, sep=",")
