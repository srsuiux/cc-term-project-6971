# Sample Report: DBLP XML to a Relational Database

## Summary

I parsed the DBLP XML file into a SQLite database with 8,885,362 publications, 4,363,300 author names and 20,569 venues. The parser streams the XML, and indexes are added after loading. See [data.md](data.md) for the data and [schema.md](schema.md) for the design.

## Method

1. Stream the XML with `lxml.iterparse`, loading `dblp.dtd` for special characters.
2. Insert rows into SQLite in batches of 10,000.
3. Create indexes, then check foreign keys.

## Validation

Publication counts per type match an independent count of record tags in the XML, and the foreign key check passed.

## Sample results

### Authors with the most publications

| Author | Publications |
|---|---|
| H. Vincent Poor | 3,328 |
| Dusit Niyato | 2,846 |
| Philip S. Yu | 2,765 |
| Zhu Han 0001 | 2,681 |
| Yang Liu | 2,653 |

Names without a DBLP number, such as `Yang Liu`, may combine several people.

### Largest venues

| Venue | Kind | Publications |
|---|---|---|
| CoRR | journal | 1,024,239 |
| IEEE Access | journal | 113,923 |
| Sensors | journal | 64,311 |
| ICASSP | conference | 47,722 |
| Remote. Sens. | journal | 36,114 |

### Publications per year

| Year | Publications |
|---|---|
| 2021 | 467,091 |
| 2022 | 485,814 |
| 2023 | 527,655 |
| 2024 | 587,421 |
| 2025 | 601,271 |
| 2026 | 504,517 |

The 2026 count is not final.

### Example records

| Title | Authors | Venue | Year |
|---|---|---|---|
| A Relational Model of Data for Large Shared Data Banks. | E. F. Codd | Commun. ACM | 1970 |
| MapReduce: Simplified Data Processing on Large Clusters. | Jeffrey Dean, Sanjay Ghemawat | OSDI | 2004 |

## Performance

| Query | Before indexes (s) | After indexes (s) |
|---|---|---|
| Top authors | 60.152 | 6.819 |
| Papers per year | 10.396 | 0.462 |
| Top venues | 11.570 | 0.562 |
| Co-authors of one author | 37.354 | 0.013 |
| Title keyword "cloud" | 8.501 | 1.160 |

Each query was timed once without clearing the file cache, so the figures are indicative. Indexes took about 92 s to build and grew the database from 2.87 GB to 3.85 GB. Full output is in [report/](../report/results.md).

## Limitations

- Person pages (`www` records) are not loaded, and editors are not stored as authors.
- Authors are matched by name only.
- Title keyword search cannot use an ordinary index for the match itself.

---

[← Back to README](../README.md)
