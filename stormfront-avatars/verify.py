"""Verify the extracted Stormfront avatars release with Python's standard library."""
import csv
import hashlib
import struct
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent
labels = {"0": "Mixed", "1": "Portraits", "2": "Symbols"}
counts = Counter()
distinct = {}
paths = set()


def read(name):
    with (root / name).open(encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


for i, row in enumerate(read("avatars.csv"), 1):
    path = f"images/avatar_{i:05d}.png"
    cluster = row["cluster"]
    if path != row["image_path"] or labels[cluster] != row["label"]:
        raise ValueError(f"Unexpected record in row {i}")
    paths.add(path)
    data = (root / path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"Invalid PNG header in {path}")
    if struct.unpack(">II", data[16:24]) != (int(row["width_px"]), int(row["height_px"])):
        raise ValueError(f"Incorrect dimensions in {path}")
    digest = hashlib.sha256(data).digest()
    if distinct.setdefault(digest, cluster) != cluster:
        raise ValueError("Identical files assigned to different clusters")
    counts[cluster] += 1
if paths != {p.relative_to(root).as_posix() for p in (root / "images").glob("*.png")}:
    raise ValueError("Files and manifest differ")
unique = Counter(distinct.values())
totals = list(read("cluster_counts.csv"))
if len(totals) != 3 or {r["cluster"] for r in totals} != set(labels):
    raise ValueError("Invalid cluster table")
for row in totals:
    c = row["cluster"]
    if (labels[c], counts[c], unique[c]) != (row["label"], int(row["assignments"]), int(row["distinct_pngs"])):
        raise ValueError(f"Unexpected totals for cluster {c}")
if len(paths) != 8139 or len(distinct) != 8061:
    raise ValueError("Unexpected sample size")
print(f"Verified {len(paths):,} records and {len(distinct):,} distinct PNGs.")
