# DBLP XML to Relational Database

| | |
|---|---|
| **Course** | Cloud Computing and Big Data |
| **Instructor** | Prof. Feng "George" Yu |
| **Topic** | Big Data Pre-processing (DBLP) |
| **Student** | Sundar Raj Sharma |
| **Program** | MCIS, Youngstown State University (YSU) |
| **Deadline** | Friday, December 4, 2026, 11:59 PM |

## Overview

[DBLP](https://dblp.org/) lists computer science research papers, but publishes its data as one large XML file, which is hard to search or analyze. This project parses that file into relational tables that can be queried with plain SQL.

The project requirements are to:

1. **Download** the DBLP XML dataset.
2. **Design** a relational database that can hold DBLP data.
3. **Implement** a parser in Python that loads the XML data into a relational database such as MySQL, PostgreSQL, SQLite, or Hive.

## Approach

- **Python 3** with `lxml.iterparse` to stream the XML, so the whole file is never held in memory. The parser loads `dblp.dtd` to handle special characters.
- **SQLite** through the built-in `sqlite3` module, with batched inserts.
- Indexes are created after loading, then foreign keys are checked.
- **pytest** for tests.

### Schema ([sql/schema.sql](sql/schema.sql))

| Table | Columns |
|---|---|
| `publication` | id, dblp_key, type, title, year, venue_id, pages, volume, number, ee |
| `author` | id, name |
| `publication_author` | publication_id, author_id, author_order |
| `venue` | id, name, kind (journal, conference, book) |

DBLP's numeric suffixes on duplicate author names (such as `Wei Wang 0001`) are kept.

## How to run

Download `dblp.xml.gz` and `dblp.dtd` from <https://dblp.uni-trier.de/xml/> into `data/`, then:

```bash
pip install -r requirements.txt
python3 -m pytest tests
python3 src/load_db.py data/dblp.xml.gz
python3 src/run_queries.py
```

To try a sample, give it its own database file:

```bash
python3 src/load_db.py data/dblp.xml.gz --db data/sample.db --limit 100000
python3 src/run_queries.py --db data/sample.db
```

**Warning:** loading drops and rebuilds the tables. Without `--db`, it replaces the full database.

The full load writes `data/dblp.db` (about 4 GB). To export CSV files instead, run `python3 src/parse_dblp.py data/dblp.xml.gz --out data/csv`.

## Documents

| File | Description |
|---|---|
| [docs/data.md](docs/data.md) | Data source, record types, missing values, authors |
| [docs/schema.md](docs/schema.md) | ER diagram, tables, XML-to-database mapping |
| [docs/report.md](docs/report.md) | Sample report: method, results, query timings |
| [report/results.md](report/results.md) | Row counts, validation, full query timings |

## Tasks

I am doing all the remaining work, due **December 4, 11:59 PM**.

**Done**

- [x] Set up the repository and approach
- [x] Develop v1 (parser, schema, loader, indexes, example queries)
- [x] Test v1 (tests, row counts, foreign key check, query timings)

**To do, in order**

- [x] Commit the current changes and push to GitHub
- [x] Review the loader, indexes and queries (`src/load_db.py`, `sql/`)
- [ ] Spot-check some papers in the database against dblp.org (checked against the XML; website still to do)
- [x] Check duplicate author names (with and without DBLP numbers) and note the findings
- [x] Draw the ER diagram
- [ ] Write the report in the ACM template:
  - [ ] Introduction and data
  - [ ] Schema and parser
  - [ ] Loading and validation
  - [ ] Results and query timings
  - [ ] Contribution statement
- [ ] Proofread the report and review the code one last time
- [ ] Push the final version and **submit**
- [ ] December 7: go to campus, confirm the topic and working alone with Prof. Yu, and revise if needed

## Log

- **December 4, 2026:** Because of the tight deadline, I could not go to campus. Approval is automatic in this case, so the project (DBLP XML to relational database) went ahead.
- **December 4, 2026:** Sumaia Islam, my planned project partner, said she had an issue with GitHub and so could not collaborate or work on the same project with me. I am completing the project alone.
- **December 4, 2026:** I did not check the instructions closely. I understood the listed topics as sample projects and that I could start on any one of them based on my interest, so I picked this one. I had not read this line:
  > "The following are example project topics. Please contact the instructor to confirm the topic before starting a project. No two teams shall work on the same topic. You may also think of other topics with no lower difficulty than the following topics."
- **December 4, 2026:** I got this automatic reply to my email:
  > "I am out of the office and will be back on 12/07/2026. During this time, I will have limited access to email. Please contact the CSIET main office if you need immediate assistance. Thanks,"

  I am finishing the project and submitting it now. I will go to campus on December 7 and go over it with the professor, and revise it if needed.

## References

- [How can I download the whole dblp dataset?](https://dblp.org/faq/How+can+I+download+the+whole+dblp+dataset.html) (DBLP FAQ)
- [DBLP XML documentation](https://dblp.org/xml/docu/dblpxml.pdf) (structure of the XML file, PDF)
- [DBLP XML requirements](https://dblp.org/xml/docu/dblpxmlreq.pdf) (requirements and record types, PDF)
- [DBLP XML download](https://dblp.uni-trier.de/xml/) (`dblp.xml.gz` and `dblp.dtd`)
