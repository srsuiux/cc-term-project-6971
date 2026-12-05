# Data

## Source

- File: `dblp.xml.gz` with `dblp.dtd`, from <https://dblp.uni-trier.de/xml/>
- Size: 1,127,967,677 bytes (compressed)
- MD5: `aea6c30271492f59b18a1e6b6ccdfc50`, matching DBLP's published checksum
- Loaded on December 4, 2026

## Records by type

| Type | Records | Share |
|---|---|---|
| article | 4,551,966 | 51.23% |
| inproceedings | 4,015,413 | 45.19% |
| phdthesis | 159,006 | 1.79% |
| incollection | 71,264 | 0.80% |
| proceedings | 66,010 | 0.74% |
| book | 21,675 | 0.24% |
| mastersthesis | 28 | <0.01% |
| **Total** | **8,885,362** | |

`www` records (person pages) are not publications and are not loaded.

## Records by decade

| Decade | Records |
|---|---|
| 1930s | 57 |
| 1940s | 192 |
| 1950s | 2,679 |
| 1960s | 13,720 |
| 1970s | 49,650 |
| 1980s | 145,334 |
| 1990s | 477,407 |
| 2000s | 1,482,752 |
| 2010s | 3,092,727 |
| 2020s | 3,620,841 |
| No year | 3 |

Years run from 1936 to 2027. The 2020s are not complete.

## Missing values in `publication`

| Column | Rows without a value | Share |
|---|---|---|
| title | 0 | 0% |
| year | 3 | <0.01% |
| venue_id | 181,646 | 2.04% |
| pages | 1,646,057 | 18.53% |
| volume | 4,298,475 | 48.38% |
| number | 6,187,630 | 69.64% |
| ee | 178,643 | 2.01% |

Some fields do not apply to every record type. For example, theses and books get no venue.

## Authors

- 4,363,300 distinct author names
- 164,001 names carry a DBLP number such as `Wei Wang 0001`
- 3.50 authors per publication on average (among publications with authors), at most 450
- 117,926 publications have no author. Editors are not stored as authors.

A name without a number (such as `Wei Wang`) may cover more than one person.

### Duplicate names

36,732 names have at least one numbered version. For 22,090 of them, the name also appears without a number.

| Name | Entries (with and without number) | Publications across entries | Publications without a number |
|---|---|---|---|
| Wei Wang | 523 | 10,916 | 2,565 |
| Yang Liu | 494 | 10,450 | 2,649 |
| Wei Zhang | 396 | 7,941 | 2,260 |

The database keeps each entry separate. Searching for a name without its number therefore gives only part of the publications under that name.

334 publications list the same author name twice.

---

[← Back to README](../README.md)
