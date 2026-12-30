"""Count records without extracting individual posts. Python 3.9+."""
import argparse
import csv
import io
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from functools import lru_cache
from pathlib import Path

csv.field_size_limit(50000000)


@lru_cache(maxsize=50000)
def iso_date(value):
    if value == "undefined":
        return None
    return datetime.strptime(value, "%m-%d-%Y").date().isoformat()


def scan(item):
    path, member = item
    days = Counter()
    labels = Counter()
    with zipfile.ZipFile(path) as archive, archive.open(member) as source:
        with io.TextIOWrapper(source, encoding="utf-8-sig", newline="") as stream:
            rows = csv.reader(stream, strict=True)
            header = next(rows)
            section = header.index("forumSection")
            date = header.index("publicationDateOnly")
            if len(header) != 17:
                raise ValueError(f"Unexpected columns in {member}")
            for row in rows:
                if not row:
                    continue
                if len(row) != len(header):
                    raise ValueError(f"Unexpected row width in {member} at line {rows.line_num}")
                labels[row[section]] += 1
                days[iso_date(row[date].strip())] += 1
    undated = days.pop(None, 0)
    years = Counter()
    for day, n in days.items():
        years[day[:4]] += n
    return dict(group=path.stem, member=member, labels=dict(labels), years=dict(years),
                undated=undated, first=min(days, default=None), last=max(days, default=None),
                total=sum(labels.values()))


def members(paths):
    for path in paths:
        with zipfile.ZipFile(path) as archive:
            for m in archive.infolist():
                if m.filename.endswith(".csv") and not Path(m.filename).name.startswith("._"):
                    yield path, m.filename


def build(parts):
    grouped = defaultdict(list)
    for result in parts:
        key = int(Path(result["member"]).name.split("-", 1)[0])
        grouped[key].append(result)
    annual = [["forum_id", "forum", "year", "records"]]
    coverage = [["forum_id", "forum", "first_date", "last_date", "dated_records",
                 "undated_records", "total_records", "category", "source_files"]]
    for key, items in sorted(grouped.items()):
        names = {Path(p["member"]).name for p in items}
        groups = {p["group"] for p in items}
        labels = {label for p in items for label in p["labels"]}
        if len(names) != len(items) or len(groups) != 1 or len(labels) != 1:
            raise ValueError(f"Duplicated file or conflicting labels for forum {key}")
        label = labels.pop()
        years = Counter()
        for p in items:
            years.update(p["years"])
        for year in sorted(years):
            annual.append([key, label, year, years[year]])
        dated = sum(years.values())
        undated = sum(p["undated"] for p in items)
        if dated + undated != sum(p["total"] for p in items):
            raise ValueError(f"Record total mismatch for forum {key}")
        first = min((p["first"] for p in items if p["first"]), default="")
        last = max((p["last"] for p in items if p["last"]), default="")
        coverage.append([key, label, first, last, dated, undated, dated + undated,
                         groups.pop(), len(items)])
    return {"annual_counts.csv": annual, "coverage.csv": coverage}


def write_tables(tables, directory):
    directory.mkdir(parents=True, exist_ok=False)
    for name, rows in tables.items():
        with (directory / name).open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="New output directory")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    sources = list(members(args.sources))
    if len(sources) != 148 or len({p.stem for p, _ in sources}) != 7:
        parser.error("Expected seven category ZIPs containing 148 CSV files for version 1.0.")
    with ProcessPoolExecutor(args.workers) as pool:
        write_tables(build(pool.map(scan, sources)), args.out)
