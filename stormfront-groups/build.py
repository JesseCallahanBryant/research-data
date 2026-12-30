"""Rebuild group-level tables from private exports using Python 3.9+."""
import argparse
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path


def load(path, title):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        users = [k for k in reader.fieldnames if k.startswith("User") and k[4:].isdigit()]
        if not users:
            raise ValueError("Missing membership columns")
        groups = {}
        for row in reader:
            name = row[title]
            if not name or name in groups or None in row or None in row.values():
                raise ValueError(f"Check header, row width, or duplicate title at line {reader.line_num}")
            members = [row[k] for k in users if row[k] not in ("", "NA")]
            if len(set(members)) != len(members):
                raise ValueError(f"Repeated roster entry at line {reader.line_num}")
            groups[name] = (int(row["numMembers"]), row.get("type1", ""), set(members))
    return groups


def write(folder, name, rows):
    with (folder / name).open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerows(rows)


def build(directory, coded, geography, out):
    raw = load(directory, "Header")
    roster = load(coded, "group_name")
    geo = load(geography, "group_name")
    eligible = {k for k, v in raw.items() if v[0] < 1000}
    if (len(raw), len(eligible), len(roster)) != (398, 391, 390):
        raise ValueError("Unexpected group counts for version 1.0")
    if eligible - {"Storage"} != set(roster) or set(geo) != set(roster):
        raise ValueError("Check input group names")
    keys = {name: f"G{i:03d}" for i, name in enumerate(sorted(raw), 1)}
    groups = [["group_id", "group_name", "reported_members", "network_status",
               "roster_members", "type1", "geographic_subtype"]]
    for name in sorted(raw):
        size = raw[name][0]
        if name not in roster:
            reason = "size_limit" if size >= 1000 else "absent_from_coded_file"
            groups.append([keys[name], name, size, reason, "", "", ""])
            continue
        n, code, members = roster[name]
        gn, detail, gm = geo[name]
        if size != n or n != gn or members != gm:
            raise ValueError("Inconsistent source files")
        subtype = ""
        if code == "geographic":
            if detail not in ("geographic: settler", "geographic: non-settler"):
                raise ValueError("Unknown geography code")
            subtype = detail.split(": ")[1]
        elif code != detail:
            raise ValueError("Inconsistent type codes")
        groups.append([keys[name], name, n, "included", len(members), code, subtype])

    edges = [["source", "target", "shared_members", "source_fraction", "target_fraction", "jaccard"]]
    for left, right in combinations(sorted(roster), 2):
        a, b = roster[left][2], roster[right][2]
        n = len(a & b)
        if n:
            edges.append([keys[left], keys[right], n, f"{n / len(a):.8f}",
                          f"{n / len(b):.8f}", f"{n / (len(a) + len(b) - n):.8f}"])
    memberships = Counter(t for _, _, members in roster.values() for t in members)
    distribution = Counter(memberships.values())
    if sum(int(r[2]) for r in edges[1:]) != sum(k * (k - 1) // 2 for k in memberships.values()):
        raise ValueError("Inconsistent pair totals")
    if len(edges) - 1 != 34796 or len(memberships) != 14925:
        raise ValueError("Unexpected network for version 1.0")
    out.mkdir(parents=True, exist_ok=False)
    write(out, "groups.csv", groups)
    write(out, "overlap.csv", edges)
    write(out, "membership_counts.csv", [["groups_joined", "account_labels"], *sorted(distribution.items())])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("directory", "coded", "geography", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    build(**vars(parser.parse_args()))
