"""Rebuild extracts from saved source responses in a local directory."""
import hashlib
import json
import re
import sys
from pathlib import Path
from research import vintage


def build(folder, output):
    def series(code):
        pairs = re.findall(r'>(\d{4}-\d\d)-01</th>\s*<td[^>]*>\s*([\d.]+)</td>',
                           (folder / code).read_text())
        if len(dict(pairs)) != len(pairs):
            raise ValueError("Duplicate month")
        return dict(pairs)
    orders, output_index, shipments = map(series, ("AMTMNO", "IPMAN", "AMTMVS"))
    monthly = ["month,orders,production,shipments"]
    for year in range(2015, 2026):
        for month in range(1, 13):
            key = f"{year}-{month:02d}"
            values = [table[key] for table in (orders, output_index, shipments)]
            if any(float(v) <= 0 for v in values):
                raise ValueError(key)
            monthly.append(",".join([key] + values))
    archived = ["as_of,observation,orders"]
    for month in range(3, 10):
        row = vintage((folder / f"v{month:02d}").read_text())
        if row[0] != f"2020-{month:02d}-15":
            raise ValueError("Vintage mismatch")
        archived.append(",".join(map(str, row)))
    output.mkdir(exist_ok=True, parents=True)
    hashes = {}
    for name, lines in (("monthly.csv", monthly), ("vintages.csv", archived)):
        raw = ("\n".join(lines) + "\n").encode()
        (output / name).write_bytes(raw)
        hashes[name] = hashlib.sha256(raw).hexdigest()
    (output / "hashes.json").write_text(json.dumps(hashes, indent=2) + "\n")


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))
