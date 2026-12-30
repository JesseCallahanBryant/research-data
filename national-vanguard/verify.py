"""Verify the National Vanguard v1.0 release with Python 3.9+ (standard library)."""
import csv
import hashlib
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
csv.field_size_limit(50_000_000)


def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, strict=True))


def check(ok, label):
    if not ok:
        raise ValueError(f"Check failed for {label}")


def verify():
    full = (ROOT / "articles.csv").exists()
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        if name in ("articles.csv", "START HERE.html") and not (ROOT / name).exists():
            print(f"{name} absent. Download the release ZIP to check this file.")
            continue
        check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name)

    rows = read("article_index.csv")
    rules = read("selection_rules.csv")
    flags = [rule["flag"] for rule in rules]
    check(len(rows) == 7932, "index length")
    for i, row in enumerate(rows, 1):
        check(row["article_id"] == f"NV{i:05}", i)
        check(str(date.fromisoformat(row["date"]).year) == row["year"], i)
        check(i == 1 or rows[i - 2]["date"] >= row["date"], i)
        batch = (1, i) if i <= 2973 else (2, i - 2973)
        check((int(row["batch"]), int(row["batch_record"])) == batch, i)

    sets = {f: {i for i, r in enumerate(rows) if r[f] == "1"} for f in flags}
    for rule in rules:
        check(len(sets[rule["flag"]]) == int(rule["rows"]), rule["flag"])
    for row in read("selection_overlap.csv"):
        for f in flags:
            check(len(sets[row["selection"]] & sets[f]) == int(row[f]), f)

    counts = Counter(r["date"][:7] for r in rows)
    months = read("monthly_counts.csv")
    check(len(months) == 153, "months")
    for i, row in enumerate(months):
        year, month = divmod(i + 8, 12)
        check(row["month"] == f"{2010 + year}-{month + 1:02}", i)
        check(int(row["records"]) == counts[row["month"]], row["month"])
    for key in ("year", "editor"):
        groups = defaultdict(list)
        for row in rows:
            groups[row[key]].append(row)
        for summary in read(key + "_summary.csv"):
            group = groups.pop(summary[key])
            words = [int(r["word_count"]) for r in group]
            expected = dict(records=len(group), words=sum(words), median_words=median(words),
                            first_date=group[-1]["date"], last_date=group[0]["date"])
            expected.update({f: sum(int(r[f]) for r in group) for f in flags})
            expected["environment_and_ecology"] = sum(
                r["environment"] == r["ecology"] == "1" for r in group)
            check(all(str(v) == summary[k] for k, v in expected.items()), summary[key])
        check(not groups, key)
    print("Verified 7,932 index records, selection counts, overlaps and summaries.")
    if not full:
        return

    articles = read("articles.csv")
    check(len(articles) == len(rows), "article count")
    bodies = Counter(r["text"] for r in articles)
    check(len(bodies) == 7901, "distinct texts")
    first = {}
    for meta, article in zip(rows, articles):
        text = article.pop("text")
        uid = meta["article_id"]
        check(article == meta and text.strip(), uid)
        check(first.setdefault(text, uid) == meta["body_id"], uid)
        check(bodies[text] == int(meta["body_occurrences"]), uid)
        words = len(text.split())
        check(words == int(meta["word_count"]) and len(text) == int(meta["characters"]), uid)
        check((words < 20) == bool(int(meta["under_20_words"])), uid)
        check((len(text) > 32767) == bool(int(meta["over_32767_chars"])), uid)
        lower = text.lower()
        whole = bool(re.search(r"\b(?:land|soil)\b", lower))
        check(whole == bool(int(meta["land_soil_whole_word"])), uid)
        for rule in rules:
            terms = rule["case_insensitive_body_substrings_any"]
            if terms:  # The historical climate rule is unknown.
                hit = any(term in lower for term in terms.split(" | "))
                check(hit == bool(int(meta[rule["flag"]])), (uid, rule["flag"]))
    print("Verified all article fields against the index, text lengths, repeated bodies and keyword tests.")


if __name__ == "__main__":
    verify()
