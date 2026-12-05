# Results: Full DBLP Load into SQLite

Run on December 4, 2026, on a laptop. Source: `dblp.xml.gz` (1,127,967,677 bytes, MD5 `aea6c30271492f59b18a1e6b6ccdfc50`, matches DBLP's published checksum).

## Row counts

| Table | Rows |
|---|---|
| publication | 8,885,362 |
| author | 4,363,300 |
| publication_author | 30,718,928 |
| venue | 20,569 |

## Validation

- Publication rows match an independent count of record tags in the XML:

| Record type | Count |
|---|---|
| article | 4,551,966 |
| inproceedings | 4,015,413 |
| phdthesis | 159,006 |
| incollection | 71,264 |
| proceedings | 66,010 |
| book | 21,675 |
| mastersthesis | 28 |
| **Total** | **8,885,362** |

- The foreign key check passed.
- The unique indexes (publication key, author name, venue) were created without conflicts.

## Database size

- Without extra indexes: 2.87 GB
- With indexes: 3.98 GB
- Index creation took about 92 s (measured before the author index was widened to include `publication_id`).

## Query timings (seconds)

| Query | Before indexes | After indexes |
|---|---|---|
| Top authors | 70.497 | 8.886 |
| Papers per year | 13.710 | 0.811 |
| Top venues | 14.294 | 0.603 |
| Co-authors of "Wei Wang 0001" | 49.625 | 0.018 |
| Title keyword "cloud" | 12.281 | 1.276 |

Each query was timed once, without clearing the file cache, so treat the figures as indicative. Full output: [before](queries_before_indexes.txt), [after](queries_after_indexes.txt), [query plans](query_plans_after_indexes.txt).

## Observations and limits

- `LIKE '%keyword%'` cannot be searched through an ordinary index. The title query uses the year index to read newest papers first, and still checks each title it reads.
- DBLP includes records dated 2027.
- "www" records (person pages) are not loaded, and editors are not stored as authors.
- Author names without a DBLP number (e.g. `Wei Wang`) may cover more than one person.
- 334 publication and author pairs appear more than once (335 extra rows, 268 authors). The author queries count distinct publications, so these are counted once.

## Spot check

12 records (Codd 1970, MapReduce 2004 and 10 random articles and conference papers) were compared with the source XML by a separate script. Title, year, venue, pages and author order all matched. They have not yet been compared with the dblp.org website.

---

[← Back to README](../README.md)
