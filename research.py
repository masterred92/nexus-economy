"""Offline replication, vintage replay and a held-out shipment benchmark."""
import csv
import hashlib
import json
import re
from datetime import date
from pathlib import Path
from statistics import mean
from nexus import compare

DATA = Path(__file__).parent / "data"


def read(name):
    with (DATA / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def vintage(text):
    rows = csv.reader(text.splitlines())
    header = next(rows)
    match = re.fullmatch(r"AMTMNO_(\d{8})", header[1])
    if not match:
        raise ValueError("Expected archived AMTMNO series")
    stamp = match[1]
    cutoff = date.fromisoformat(f"{stamp[:4]}-{stamp[4:6]}-{stamp[6:]}")
    result = {}
    for observation, value in rows:
        day = date.fromisoformat(observation)
        if day > cutoff or day in result or day.day != 1 or int(value) <= 0:
            raise ValueError("Invalid observation")
        result[day] = int(value)
    latest = max(result)
    return cutoff.isoformat(), latest.isoformat(), result[latest]


def as_of(cutoff):
    day = date.fromisoformat(cutoff)
    return max((r for r in read("vintages.csv") if date.fromisoformat(r["as_of"]) <= day),
               key=lambda r: r["as_of"], default=None)


def benchmark():
    rows = read("monthly.csv")
    # Fit once using 2015-19 only. Predict nominal shipments from prior orders.
    train = [(int(a["orders"]), int(b["shipments"])) for a, b in zip(rows, rows[1:])
             if b["month"] < "2020"]
    ratio = sum(y for x, y in train) / sum(x for x, y in train)
    pairs = [(a, int(b["shipments"])) for a, b in zip(rows, rows[1:]) if b["month"] >= "2020"]
    return {"months": len(pairs), "orders_lag_mae_musd": round(mean(
        abs(int(a["orders"]) * ratio - y) for a, y in pairs), 2),
        "persistence_mae_musd": round(mean(abs(int(a["shipments"]) - y)
                                            for a, y in pairs), 2)}


def report():
    for name, digest in json.loads((DATA / "hashes.json").read_text()).items():
        if hashlib.sha256((DATA / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() != digest:
            raise ValueError(name)
    return {"shipment_benchmark": benchmark(), "experiments": [
        compare(seed, 100, delay, cost, 2) for seed in (42, 1042, 2042)
        for delay in (0, 1, 3) for cost in (2, 50)]}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
