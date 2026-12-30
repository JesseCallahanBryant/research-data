# Stormfront forum activity

**Jesse Callahan Bryant · Version 1.0**

## Data access

**[Download public data (ZIP)](https://github.com/JesseCallahanBryant/research-data/releases/download/stormfront-v1.0/stormfront-v1.0.zip)**

This ZIP contains annual post counts, coverage by forum, documentation, and code. No GitHub account is needed. Open the ZIP and use Excel or Numbers to read the CSV tables.

**Request additional research data**

To request the full text and metadata of 12,278,449 post records (about 8.84 GB uncompressed), email Jesse Callahan Bryant at [jesse.callahan.bryant@gmail.com](mailto:jesse.callahan.bryant@gmail.com?subject=Stormfront%20forum%20data%20request). You can also use this address for questions about methods or potential collaborations.

## Collection overview

[Annual counts](annual_counts.csv) · [Coverage by forum](coverage.csv) · [Collection methods](#collection-methods) · [Wording for papers](#wording-for-papers) · [Counting script](count.py) · [Papers using the archive](#papers-using-the-archive)

This dataset describes activity in **135 forum sections** on Stormfront, a white nationalist discussion site. It counts **12,278,449 records** across 148 source files. The earliest observed post date is 2001-08-28 and the latest is 2022-01-28. The tables report the contents of the available exports. The extent of missing or deleted material is unknown.

**Content note.** Section titles appear as recorded in the source and include racist and antisemitic language. The public tables exclude post text, thread titles, account identifiers, locations, and links to user content.

| Source category | Forums | Files | Dated | Undated | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| General | 36 | 38 | 3,560,154 | 47 | 3,560,201 |
| International | 81 | 81 | 3,037,659 | 5 | 3,037,664 |
| Introduction to Stormfront | 4 | 4 | 81,396 | 1 | 81,397 |
| News | 7 | 15 | 3,991,447 | 60 | 3,991,507 |
| Open Forums (open to guests) | 4 | 7 | 1,409,624 | 17 | 1,409,641 |
| Suggestions and Frequently Asked Questions | 1 | 1 | 31,784 | 0 | 31,784 |
| White Singles | 2 | 2 | 166,252 | 3 | 166,255 |
| **Total** | 135 | 148 | 12,278,316 | 133 | 12,278,449 |

## Collection methods

In 2022, Jesse Callahan Bryant sought to collect every publicly accessible post across all of Stormfront’s discussion forums. The collection covered the history of each forum available at the time. It excluded blog entries and conversations within Stormfront’s social groups. The separate group membership data used in one of the [published studies](#papers-using-the-archive) are outside the scope of this archive.

According to Bryant’s account, a proprietary web scraping system made repeated requests over an extended period. Cloudflare’s automated access restrictions slowed collection. The original collection code is unavailable. The [counting script](count.py) starts from the archived CSV files and reproduces the public tables.

The collection aimed for a census of accessible forum posts. The surviving exports cannot establish whether every eligible post was captured or how much material had disappeared before collection. The dates in the [coverage table](coverage.csv) describe when users posted, not when the scraper visited each forum.

## Wording for papers

Adapt the passage that matches the data you used and include the [dataset citation](#suggested-citation) in your references.

**For studies using the public annual counts**

> We analyzed annual counts of Stormfront forum posts from Bryant’s *Stormfront forum activity, 2001–2022* (version 1.0). The 2022 collection sought to capture all publicly accessible discussion forum posts and excluded blogs and conversations within social groups. The annual counts cover 12,278,316 dated records across 135 forum sections. An additional 133 records lacked a usable date and appear only in the forum totals. Counts represent archived records and may include duplicates.

**For studies using the underlying posts**

> We drew on the Stormfront archive assembled by Jesse Callahan Bryant in 2022. A proprietary web scraping system collected posts through repeated requests across the site’s discussion forums. The collection targeted all publicly accessible forum posts, excluding blogs and conversations within social groups. The archive contains 12,278,449 records across 135 forum sections. The original scraping code is unavailable, and the completeness of the archive cannot be independently verified from the exports alone.

For a study of selected posts, report the forum names or IDs, date range, inclusion criteria, treatment of duplicates and missing dates, and final sample size. Describe any separately collected material, such as avatars or group memberships, and how you linked it to the posts.

## How to read the counts

One record corresponds to one nonempty CSV row after the header, including rows where the post body is blank. The exports lack a stable post identifier, so duplicate posts may be present. Counts measure records in the exports. They cannot establish the number of unique posts, participants, or threads.

Changes in recorded activity can reflect gaps in collection, moderation, or deletion. Compare sections over matching years and check the coverage table for partial years. Missing years have no dated records in the export and should be treated as unknown when estimating activity. For example, the 2022 entries for Politics & Continuing Crises end on January 4.

## Source and processing

The source data come from archived CSV exports from Stormfront. Each filename begins with a numeric forum ID. The category labels describe the source archives. The six categories in the main archive are supplemented by the separate General archive. Version 1.0 includes all three sections from the initial release. Appending the earlier tables would double-count them.

The counting script reads UTF-8 CSV records, including quoted multiline fields, and checks each row against its 17-column header. Three sections span multiple files. The script combines nine parts for Newslinks & Articles, four for Opposing Views Forum, and three for Lounge. It uses the original section label from `forumSection`. Some section titles may be truncated in the source. Use `forum_id` for joins.

The script parses `publicationDateOnly` in month-day-year order without a time zone adjustment. The 133 records marked `undefined` contribute only to the coverage table. There are 2,226 observed forum-year combinations across 12,278,316 dated records.

## Data dictionary

Both CSVs use UTF-8, a header row, and comma separators. Each row in `annual_counts.csv` represents an observed forum and year. Each row in `coverage.csv` represents one forum.

| Field | File | Definition |
| --- | --- | --- |
| `forum_id` | Both | Integer section identifier from the source filename |
| `forum` | Both | Section label in the export |
| `category` | Coverage | Source archive category |
| `source_files` | Coverage | Number of CSV files combined for the forum |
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

Researchers with the private source files can reproduce the tables with Python 3.9 or later. Unpack the outer archive once and leave the six category ZIPs compressed. Adjust the paths below to match the local copies. Use a new directory for the output and supply each source once.

```sh
python3 stormfront/count.py --out rebuilt /path/to/all_stormfront/*.zip /path/to/General.zip
```

Check the output against the table above. The script expects seven category ZIPs containing 148 CSV files. Matching file counts alone cannot establish that two collections are identical.

## Papers using the archive

Both studies used post-level records from selected forums. Researchers can request the forum posts by email using the address above. Individual membership rosters remain private. The [social groups dataset](../stormfront-groups/) reports group sizes and pairwise overlaps. The [avatar collection](../stormfront-avatars/) is available separately with randomized filenames and no account IDs.

- Bryant, Jesse Callahan. 2026. “[Front-Stage Politics: Visual Identity and Discourse on the Far Right](https://doi.org/10.1080/00380253.2025.2581317).” *The Sociological Quarterly* 67(2), 268–289. First published online November 19, 2025.

  The study examined more than 8,000 avatars and over 300,000 posts from **Ideology and Philosophy** (forum 9) to explore how users’ visual identities related to their language.

- Bryant, Jesse Callahan. 2026. “[Christian, pagan, positivist: the religious repertoires of white nationalism](https://doi.org/10.1093/socpro/spag062).” *Social Problems*, spag062. Published online September 17, 2026.

  The study combined 698,128 posts from **Ideology and Philosophy** (forum 9) and **Politics & Continuing Crises** (forum 191) with data on voluntary social group memberships to examine religious differences in white nationalist discourse.

## Suggested citation

Bryant, Jesse Callahan. *Stormfront forum activity, 2001–2022.* Version 1.0. [Research data on GitHub](https://github.com/JesseCallahanBryant/research-data/tree/stormfront-v1.0/stormfront).
