# Stormfront social groups

**Jesse Callahan Bryant · Version 1.0**

Stormfront’s social groups were opt-in spaces organized around interests, places, politics, religion, and other affiliations. This collection describes the groups and measures how often the same account labels appeared on different membership lists. It is separate from the [forum post archive](../stormfront/).

**Content warning.** The directory preserves original group titles, including racist and antisemitic language. The public files omit individual rosters, usernames as membership data, account IDs, group descriptions, and conversations. They include small groups and overlaps of one member. Please avoid attempts to identify individuals or infer their beliefs from membership.

## Data access

**[Download public data (ZIP)](https://github.com/JesseCallahanBryant/research-data/releases/download/stormfront-groups-v1.0/stormfront-groups-v1.0.zip)**

This ZIP contains the group directory, shared membership network, membership distribution, documentation, and code. No GitHub account is needed. Open the ZIP and use Excel or Numbers to read the CSV tables.

**Request additional research data**

For questions about access to additional materials, methods, or potential collaborations, email Jesse Callahan Bryant at [jesse.callahan.bryant@gmail.com](mailto:jesse.callahan.bryant@gmail.com?subject=Stormfront%20social%20groups%20data%20request). Individual membership rosters remain private.

## Coverage

[Group directory](groups.csv) · [Download the overlap network](https://raw.githubusercontent.com/JesseCallahanBryant/research-data/main/stormfront-groups/overlap.csv) · [Membership distribution](membership_counts.csv) · [Rebuild the tables](build.py)

| Measure | Count |
| --- | ---: |
| Groups in the source directory | 398 |
| Groups with a reported size below 1,000 | 391 |
| Groups in the coded roster file | 390 |
| Recorded memberships in those groups | 47,236 |
| Distinct account labels | 14,925 |
| Labels appearing in at least two groups | 7,862 |
| Pairs of groups with at least one shared label | 34,796 |

The [published study](https://doi.org/10.1093/socpro/spag062) reports 391 groups and describes collection in 2023. The archived directory contains 398 entries. The original cleaning script retained groups with fewer than 1,000 reported members. Seven groups exceeded that limit and have partial rosters in the source. Of the 391 remaining entries, one titled “Storage” is absent from the coded file. Its omission is unexplained. All 398 groups appear in the directory. Only the 390 with coded-file rosters enter the network.

Some source files carry 2021 modification dates, and later coding files carry 2023 and 2024 dates. These timestamps cannot establish the date of each membership observation. Treat the rosters as a snapshot. They do not establish when someone joined or whether they belonged to a group when writing an earlier post.

## Data dictionary

All three tables are UTF-8 CSVs with headers. Read the group IDs as strings. Each ID identifies a group within this release and cannot be used to join to a forum ID or an avatar filename.

### [groups.csv](groups.csv)

One row per group. The same group can appear in many network edges.

| Field | Meaning |
| --- | --- |
| `group_id` | Release identifier assigned in sorted title order |
| `group_name` | Group title from the source directory |
| `reported_members` | Source directory’s reported group size |
| `network_status` | `included`, `size_limit`, or `absent_from_coded_file` |
| `roster_members` | Number of distinct account labels on the coded roster. Blank for the eight groups outside the network |
| `type1` | Original primary code. Blank for 137 included groups without a code and for the eight outside the network |
| `geographic_subtype` | Additional researcher coding for the 74 geographic groups. The coding splits them into 45 settler and 29 non-settler groups |

Nine included groups have a roster count that differs from the reported size. The network uses the observed roster count in every denominator. Category codes describe groups. They do not establish the beliefs or identities of individual members.

### [overlap.csv](overlap.csv)

One row per unordered pair of groups with at least one account label in common. There are no self-loops. Among the 390 included groups, the other 41,059 pairs have zero observed overlap. Pairs involving any of the eight excluded groups have unknown overlap.

| Field | Meaning |
| --- | --- |
| `source`, `target` | Group IDs in ascending order. The order has no substantive direction |
| `shared_members` | Number of distinct account labels on both rosters |
| `source_fraction` | Shared count divided by the source roster size |
| `target_fraction` | Shared count divided by the target roster size |
| `jaccard` | Shared count divided by the number of distinct labels across the two rosters |

Fractions range from 0 to 1 and are rounded to eight decimal places. For example, two groups of 20 and 30 with five shared labels would have fractions of 0.25 and 0.16666667 and a Jaccard similarity of 5/45. Use `shared_members` to study the volume of overlap and `jaccard` to compare overlap relative to combined size.

### [membership_counts.csv](membership_counts.csv)

Each row gives the number of distinct account labels (`account_labels`) that occur in exactly `groups_joined` included groups. Only observed values appear. For example, 7,063 labels occur on exactly one roster. A label can occur on multiple rosters, and one person may have multiple accounts.

## Construction and checks

The release uses the same primary coding file loaded by the analysis script for [*Christian, pagan, positivist*](https://doi.org/10.1093/socpro/spag062). The script selected 11 groups coded `christian`, six coded `pagan`, and two coded `secular`. The table preserves the source label `secular`. To study overlaps within these 19 groups, retain edges with both endpoints in this subset. This gives 138 positive pairs.

[build.py](build.py) treats empty cells and the literal marker `NA` as missing. It compares all other labels exactly as stored in the coded file. It counts intersections for all pairs, then computes three normalized measures. The file contains no historical sequence of membership changes.

All 34,796 positive counts match the earlier network export for pairs of recognized groups. An additional 576 rows in that export had an endpoint outside the coded group list and are excluded. The fractions in this release are calculated from the rosters. The tables do not attempt to reproduce every modeling choice in the article.

### Using the public tables

Run this example from the repository root with Python 3. It reconstructs the religious subset and verifies that the two ways of counting memberships agree.

```python
import csv
from pathlib import Path

folder = Path("stormfront-groups")

def rows(filename):
    with (folder / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

groups = rows("groups.csv")
selected = {g["group_id"] for g in groups if g["type1"] in {"christian", "pagan", "secular"}}
edges = [e for e in rows("overlap.csv") if e["source"] in selected and e["target"] in selected]
assert (len(selected), len(edges)) == (19, 138)
memberships = sum(int(g["roster_members"] or 0) for g in groups)
assert memberships == sum(int(r["groups_joined"]) * int(r["account_labels"])
                          for r in rows("membership_counts.csv")) == 47236
```

Researchers with access to the private inputs can reproduce the tables with Python 3.9 or later. Supply the original group directory, primary coding file, and geographic coding file in that order. The output directory must be new.

```sh
python3 stormfront-groups/build.py \
  --directory "stormfront_groups.csv" \
  --coded "religion stormfront_groups_sub1000_replaced 4 2.csv" \
  --geography "religion stormfront_groups_sub1000_replaced 4 2_settlers.csv" \
  --out rebuilt-groups
```

## Wording for papers

> We used Bryant’s *Stormfront social groups* dataset (version 1.0). The directory contains 398 groups, of which 390 have membership rosters in the coded source. We measured overlap between groups by counting distinct account labels appearing on both rosters. The resulting undirected network includes 34,796 pairs with positive overlap. The data describe shared affiliations and do not establish direct interaction between members.

## Suggested citation

Bryant, Jesse Callahan. *Stormfront social groups*. Version 1.0. [Research data on GitHub](https://github.com/JesseCallahanBryant/research-data/tree/stormfront-groups-v1.0/stormfront-groups).

For the analysis of religious repertoires, see Bryant, Jesse Callahan. 2026. “[Christian, pagan, positivist: the religious repertoires of white nationalism](https://doi.org/10.1093/socpro/spag062).” *Social Problems*, spag062.
