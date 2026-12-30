# Stormfront avatars

**Jesse Callahan Bryant · 2022 snapshot · Version 1.0**

This collection contains the 8,139 avatar images with cluster assignments used in [*Front-Stage Politics: Visual Identity and Discourse on the Far Right*](https://doi.org/10.1080/00380253.2025.2581317). It covers users of the **Ideology and Philosophy** section of Stormfront, a white nationalist forum. The snapshot records the avatar visible at collection in early 2022. It cannot establish which image a user displayed when writing an earlier post.

**Content warning.** The images may contain racist and antisemitic imagery, extremist symbols, offensive text, or recognizable people. An avatar may depict someone other than the account holder. A person’s appearance in an avatar provides no evidence of their membership or beliefs. Please do not attempt to identify individuals. The release grants no license to third-party artwork or photographs.

## Data access

**[Download public data (ZIP, 52.9 MB)](https://github.com/JesseCallahanBryant/research-data/releases/download/stormfront-avatars-v1.0/stormfront-avatars-v1.0.zip)**

This ZIP contains the 8,139 images, both CSV tables, documentation, and verification code. No GitHub account is needed. Open the ZIP and look in the `images` folder for the PNG files.

**Request additional research data**

For questions about access to additional materials, methods, or potential collaborations, email Jesse Callahan Bryant at [jesse.callahan.bryant@gmail.com](mailto:jesse.callahan.bryant@gmail.com?subject=Stormfront%20avatars%20data%20request). The mapping between images and account IDs remains private.

[SHA-256 checksum](SHA256SUMS) · [Release notes](https://github.com/JesseCallahanBryant/research-data/releases/tag/stormfront-avatars-v1.0) · [Stormfront forum activity](../stormfront/)

## How to use the files

Extract the ZIP into a new directory. Each row of [avatars.csv](avatars.csv) points to one file in the accompanying images directory. The [cluster totals](cluster_counts.csv) provide a quick check on the sample.

| Cluster | Interpretation | Assignments | Distinct PNGs |
| --- | --- | ---: | ---: |
| 0 | Mixed imagery | 3,645 | 3,636 |
| 1 | Portraits | 1,501 | 1,498 |
| 2 | Symbols | 2,993 | 2,927 |
| **Total** | | **8,139** | **8,061** |

The study used a pretrained Vision Transformer to represent the images numerically, principal components analysis to explore visual patterns, and K-means clustering with three groups. The labels summarize the dominant imagery in each cluster. Individual images can depart from those descriptions. No new classifier was fitted for this release.

## Data dictionary

| Column | Meaning |
| --- | --- |
| `image_path` | Path within the extracted archive. Numbers follow a randomized order and have no connection to forum IDs. |
| `cluster` | Original integer assignment, 0 through 2 |
| `label` | Short interpretation of the cluster, Mixed, Portraits, or Symbols |
| `width_px`, `height_px` | Image dimensions in pixels |
| `assignments` | Number of image records in the cluster |
| `distinct_pngs` | Number of distinct PNG byte sequences within the cluster |

## Coverage and limitations

The paper reports 8,301 retrieved avatars. The surviving image folder associated with the assignments contains 8,199 files. Sixty are empty. All 8,139 nonempty files match the assignment table, and the counts for all three clusters agree with the paper. The available files do not explain the difference of 102 between the reported retrieval count and this folder.

Files retain their original PNG bytes. The release corrects the original .jpeg suffix and replaces the account-based names. No account IDs, source URLs, usernames, or crosswalk are included. The image content itself may still be recognizable. The two images with a one-pixel dimension are retained because both have published cluster assignments.

The archive preserves repeated images so researchers can reproduce the assignment counts. For analyses of unique designs, consider collapsing byte-identical copies. For predictive models, keep identical copies in the same split to prevent train–test overlap.

## Verification

Run the following command from the extracted directory with Python 3.9 or later. It checks paths, image dimensions, file counts, exact duplicates, and agreement with the cluster totals. It does not retrain the model.

```sh
python3 verify.py
```

## Citation

Bryant, Jesse Callahan. *Stormfront avatars*. 2022 snapshot, version 1.0. [Research data on GitHub](https://github.com/JesseCallahanBryant/research-data/tree/main/stormfront-avatars).

For the analysis and interpretation, cite Bryant, Jesse Callahan. 2026. “[Front-Stage Politics: Visual Identity and Discourse on the Far Right](https://doi.org/10.1080/00380253.2025.2581317).” *The Sociological Quarterly* 67(2), 268–289.
