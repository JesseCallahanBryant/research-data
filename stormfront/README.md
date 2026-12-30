# Stormfront forum activity

**Jesse Callahan Bryant · Version 0.1 · Three forum sections**

This release counts records in three exports from Stormfront, a white nationalist discussion forum. It covers **705,766 records**. Of these, **705,761** have a usable calendar date. The [annual counts](annual_counts.csv) show how the volume of recorded posts varied within each section. The [coverage table](coverage.csv) gives the observed date range and reconciles the totals.

| Forum section | First observed date | Last observed date | Dated | Undated | Total |
| --- | --- | --- | ---: | ---: | ---: |
| Ideology and Philosophy | 2001-09-12 | 2022-01-03 | 369,976 | 1 | 369,977 |
| Politics & Continuing Crises | 2001-09-12 | 2022-01-04 | 328,149 | 2 | 328,151 |
| Gaming | 2002-10-28 | 2021-12-18 | 7,636 | 2 | 7,638 |
| **Total** | | | **705,761** | **5** | **705,766** |

## How to read the counts

One record corresponds to one nonempty CSV row after the header, including rows where the post body is blank. The exports lack a stable post identifier, so duplicate posts may be present. Counts measure records in the exports. They cannot establish the number of unique posts, participants, or threads.

The three sections are a subset of Stormfront. Their recorded activity may reflect gaps in collection, moderation, or deletion. Missing years have no dated records in the export and should be treated as unknown when estimating activity. The first and last years can be partial. For example, the 2022 entries for Politics & Continuing Crises end on January 4.

## Source and processing

The source files are private research copies of forum post exports. The original filenames identify each forum by a numeric prefix. Each file has 17 fields. The counting script reads the section label from `forumSection` and the date from `publicationDateOnly` in month-day-year order. It retains the recorded date without a time zone adjustment. Five rows show a relative date in `publicationDate` and `undefined` in the date-only field. Those rows appear only in the coverage totals.

The public files exclude post text, thread titles, account identifiers, locations, and links to user content. The original exports remain private. Exact collection dates and the completeness of each forum history have not been independently established.

## Data dictionary

Both CSVs use UTF-8, a header row, and comma separators. Each row in `annual_counts.csv` represents an observed forum and year. Each row in `coverage.csv` represents one forum.

| Field | File | Definition |
| --- | --- | --- |
| `forum_id` | Both | Integer section identifier from the source filename |
| `forum` | Both | Section label in the export |
| `year` | Annual | Calendar year of the recorded publication date |
| `records` | Annual | Number of dated rows in that forum and year |
| `first_date`, `last_date` | Coverage | Earliest and latest usable dates, in YYYY-MM-DD format |
| `dated_records` | Coverage | Sum of annual counts for the forum |
| `undated_records` | Coverage | Rows with no usable calendar date |
| `total_records` | Coverage | Dated plus undated records |

## Working with the data

Run this example from the repository root with Python 3 to verify that the two tables agree.

```python
import csv
from collections import Counter

totals = Counter()
with open("stormfront/annual_counts.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        totals[row["forum_id"]] += int(row["records"])

with open("stormfront/coverage.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        dated = totals.pop(row["forum_id"])
        assert dated == int(row["dated_records"])
        assert dated + int(row["undated_records"]) == int(row["total_records"])
assert not totals
```

Researchers who already hold the same exports can rebuild the tables with [count.py](count.py) and Python 3.9 or later. Run the following from the repository root with the input paths adjusted to your own copies. The output directory must be new.

```sh
python3 stormfront/count.py --out rebuilt \
  /path/to/9-ideology-and-philosophy-posts.csv \
  /path/to/191-politics-continuing-crises-posts.csv \
  /path/to/212-gaming-posts.csv
```

The script also accepts a ZIP containing those files. It reads only sections 9, 191, and 212 and stops if a section is missing or appears in multiple files.

## Suggested citation

Bryant, Jesse Callahan. *Stormfront forum activity, 2001–2022. Three forum sections.* Version 0.1. [Research data on GitHub](https://github.com/JesseCallahanBryant/research-data/tree/main/stormfront).
