"""Reproduce the two tables from private exports with Python 3.9 or later."""
import argparse
import csv
from collections import Counter
from datetime import datetime
from functools import lru_cache
import io
from pathlib import Path
import zipfile

# Only these section labels, dates, and aggregate integers reach the output.
SECTIONS = {9: "Ideology and Philosophy", 191: "Politics & Continuing Crises", 212: "Gaming"}
csv.field_size_limit(50_000_000)


@lru_cache(maxsize=50000)
def parse_date(value):
    if value == "undefined":
        return None
    return datetime.strptime(value, "%m-%d-%Y").date()


def count(stream, section):
    reader = csv.reader(stream, strict=True)
    header = next(reader)
    if len(header) != 17 or header[0] != "forumSection" or header[15] != "publicationDateOnly":
        raise ValueError("Unexpected export schema")
    days = Counter()
    for row in reader:
        if not row:
            continue
        if len(row) != len(header) or row[0] != section:
            raise ValueError(f"Unexpected section or row width at line {reader.line_num}")
        days[parse_date(row[15].strip())] += 1
    return days


def aggregate(files):
    counts = {}
    seen = set()
    for filename, stream in files:
        name = Path(filename).name
        if not name.endswith("-posts.csv") or name.startswith("._"):
            continue
        prefix = name.split("-", 1)[0]
        if not prefix.isdigit() or int(prefix) not in SECTIONS:
            continue
        key = int(prefix)
        if key in seen:
            raise ValueError(f"Multiple files for section {key}. Check for duplicates or split exports.")
        seen.add(key)
        with io.TextIOWrapper(stream, encoding="utf-8-sig", newline="") as src:
            counts[key] = count(src, SECTIONS[key])
    if seen != set(SECTIONS):
        raise ValueError(f"Missing sections {sorted(set(SECTIONS) - seen)}")
    return counts


def inputs(paths):
    for path in paths:
        if path.suffix.lower() == ".zip":
            with zipfile.ZipFile(path) as archive:
                for member in archive.infolist():
                    if not member.is_dir() and "__MACOSX" not in Path(member.filename).parts:
                        with archive.open(member) as stream:
                            yield member.filename, stream
        else:
            with path.open("rb") as stream:
                yield path.name, stream


def build(counts):
    annual = [["forum_id", "forum", "year", "records"]]
    coverage = [["forum_id", "forum", "first_date", "last_date", "dated_records", "undated_records", "total_records"]]
    for key, name in SECTIONS.items():
        days = counts[key].copy()
        undated = days.pop(None, 0)
        years = Counter()
        for day, n in days.items():
            years[day.year] += n
        for year in sorted(years):
            annual.append([key, name, year, years[year]])
        dated = sum(years.values())
        coverage.append([key, name, min(days), max(days), dated, undated, dated + undated])
    return {"annual_counts.csv": annual, "coverage.csv": coverage}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="New output directory")
    args = parser.parse_args()
    tables = build(aggregate(inputs(args.sources)))
    args.out.mkdir(parents=True, exist_ok=False)
    for name, rows in tables.items():
        with (args.out / name).open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(rows)
