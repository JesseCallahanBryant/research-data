# National Vanguard website archive, 2010–2023

**Jesse Callahan Bryant · Version 1.0**

This dataset contains the full saved text of **7,932 website entries** dated September 8, 2010 through May 20, 2023. It includes articles, reprints, broadcast transcripts and short notices. Each row represents one posting on the National Vanguard website. The collection covers roughly 12.47 million words.

**Content warning.** The titles and texts contain racist, antisemitic and other extremist material.

## Data files

- [Download articles.csv (76 MB)](https://github.com/JesseCallahanBryant/research-data/raw/refs/heads/main/national-vanguard/articles.csv) for the full text and metadata of all 7,932 postings.
- [Download article_index.csv (1 MB)](https://github.com/JesseCallahanBryant/research-data/raw/refs/heads/main/national-vanguard/article_index.csv) for the same records without the text. Use this file in Excel or Numbers.

For help with the files or questions about collection methods, email [jesse.callahan.bryant@gmail.com](mailto:jesse.callahan.bryant@gmail.com?subject=National%20Vanguard%20data%20request).

## About National Vanguard

*National Vanguard* is a white supremacist publication with roots in the American neo-Nazi movement. Its print edition served as the official magazine of the [National Alliance](https://findingaids.lib.udel.edu/repositories/2/archival_objects/209374), an organization William Luther Pierce founded in 1974. In 1978, Pierce [renamed the Alliance newspaper *Attack!*](https://www.splcenter.org/wp-content/uploads/1999/03/ir93-winter-1999.pdf#page=8) and adopted a more formal style of political commentary under the new title *National Vanguard*.

The publication’s influence extended beyond its readership. *Attack!* serialized Pierce’s novel *The Turner Diaries*, which later [inspired the white supremacist terrorist group the Order](https://go.adl.org/sites/default/files/ADL-Report-1996-The-Literature-of-the-Apocalypse-Far-Right-Voices-of-Violence.pdf#page=11). After Pierce died in 2002, the [Alliance fractured](https://www.adl.org/resources/backgrounder/national-alliance-backgrounder). [Magazine editor Kevin Alfred Strom](https://www.splcenter.org/wp-content/uploads/2005/10/ir119-fall-2005.pdf#page=8) also ran the publication’s website, where older movement writings circulated alongside contemporary commentary and transcripts of the radio program *American Dissident Voices*.

For example, two posts reproduce a reader exchange from the December 1982 print issue. It appeared online in December 2014 (`NV07505`) and again in December 2019 (`NV01890`). Small wording changes give the two versions different `body_id` values. The posting dates tell us when editors recirculated the exchange, decades after it first appeared in print.

## Coverage and provenance

The website archive was collected in 2023. Research notes describe a Python scraper using BeautifulSoup. The original scraper and crawl logs are unavailable. The preserved exports contain a title, an editor label, a year, a date and a text field. They do not include a separate URL field, original media files or a verified author field.

| Source batch | Earliest posting | Latest posting | Entries |
| --- | --- | --- | ---: |
| 1 | 2018-08-16 | 2023-05-20 | 2,973 |
| 2 | 2010-09-08 | 2018-08-15 | 4,959 |

The combined export matches batch 1 followed by batch 2 across all five source fields and all 7,932 rows. The release preserves the posting order, titles and body text. Dates use ISO format. The original field labeled `Author` always ends in ` (Editor)`. The release removes that suffix and labels the field `editor`. A byline in the text may name a different writer. Earlier overlapping text files were kept separate to avoid counting the same material twice.

**Use care when comparing years.** The first and last years are partial. Only 74 postings fall in 2011–2013, with 12 months showing zero records. The files cannot establish whether these gaps reflect collection coverage or publishing activity. Treat the archive as a record of the captured website entries. Completeness across the site and coverage of the print publication have not been established.

**Choose the unit of analysis.** There are 7,749 distinct titles and 7,901 distinct text bodies. Twenty-seven bodies recur across 58 postings. Count `article_id` for postings or group by `body_id` for exact textual matches. Revisions and near-duplicates can have different body IDs.

## Field guide

Both CSVs use UTF-8 with a byte order mark and a header. Only `articles.csv` includes the final `text` column. Each flag uses 1 for yes and 0 for no.

| Field | Meaning |
| --- | --- |
| `article_id` | Release ID based on row position, from NV00001 to NV07932, newest first. |
| `date`, `year` | Posting date (YYYY-MM-DD) and year from the website export. |
| `title`, `editor` | Saved title and one of 12 editor labels. |
| `word_count`, `characters` | Number of whitespace-separated tokens and Unicode code points in the body, including whitespace in the character count. |
| `batch`, `batch_record` | Source batch and one-based row within it, excluding the header. |
| `body_id`, `body_occurrences` | First article ID in file order with exactly this body, and total postings with that body. |
| `environment`, `ecology`, `environment_narrow`, `ecology_narrow`, `climate`, `land_soil` | Membership in six historical selections, described below. |
| `land_soil_whole_word` | Additional whole-word test for land or soil using Python’s Unicode word boundaries. |
| `under_20_words` | Fewer than 20 tokens (5 entries). |
| `over_32767_chars` | More than 32,767 characters (211 entries). Spreadsheet software may truncate these bodies on import or save. |
| `text` | Entire saved text field, including any bylines, captions or other material present in that field. |

## Topic selections

The six selections were matched to the combined export using all five original fields. They overlap and can include incidental mentions. The tests below use case-insensitive substring matches in the body alone.

| Flag | Entries | Terms or basis |
| --- | ---: | --- |
| `environment` | 289 | environmental, environmentalism, environmentalist, climate change, global warming |
| `ecology` | 202 | ecology, ecological, ecosystem, biodiversity, habitat |
| `environment_narrow` | 249 | environmental |
| `ecology_narrow` | 107 | ecology, ecological, ecosystem |
| `climate` | 58 | Saved selection only. The original search rule is unknown. |
| `land_soil` | 3,932 | land, soil |

The documented environment and ecology tests reproduce the saved selections. They share 44 entries, giving **447 distinct postings** in their union. The narrow and land/soil tests also reproduce the memberships exactly, though the original queries are unknown. The broad land search matches words such as “England” and “island”. The additional whole-word flag yields 1,592 matches.

## Summary tables and verification

- [Annual](year_summary.csv) and [editor](editor_summary.csv) tables give posting counts, date ranges, total and median words, six selection counts and the environment/ecology intersection.
- [Monthly counts](monthly_counts.csv) include every month in the covered period, including months with no observed postings.
- [Selection rules](selection_rules.csv) list the matching terms and evidence. [Selection overlap](selection_overlap.csv) gives pairwise intersection counts, with each selection’s size on the diagonal.

Run `python3 verify.py` in this folder with Python 3.9 or later. The script checks the files against `SHA256SUMS`, recalculates the summaries and compares the full texts to the index and keyword tests. Without articles.csv, it reports missing files and runs the index checks.

## Suggested citation

Bryant, Jesse Callahan. 2026. *National Vanguard Website Archive, 2010–2023*. Version 1.0. Research dataset. [GitHub](https://github.com/JesseCallahanBryant/research-data/tree/national-vanguard-v1.0/national-vanguard).

When citing an individual posting, include its article ID, title and date. Check the byline before crediting an author.
